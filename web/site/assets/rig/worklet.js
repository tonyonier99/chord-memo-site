// 載入 engine.wasm(AudioWorklet 與 check.js 共用)。參數是 RigParams 的平鋪:整數與 32 位元小數各四個位元組。
const SLOTS = ['gate', 'comp', 'octave', 'drive', 'amp', 'body', 'eq', 'mod', 'delay', 'reverb', 'filter'];
const PAGE = 65536, STACK = 262144, KNOBS = 6, HEAD = 8, UNIT = 2 + KNOBS;
function makeEngine(module, rate, heap) {
  const base = Math.ceil(heap / PAGE) * PAGE, memory = new WebAssembly.Memory({ initial: (base + STACK) / PAGE + 16 });
  const env = { __linear_memory: memory, __stack_pointer: new WebAssembly.Global({ value: 'i32', mutable: true }, base + STACK), __indirect_function_table: new WebAssembly.Table({ initial: 64, element: 'anyfunc' }) };
  for (const i of WebAssembly.Module.imports(module)) if (i.kind === 'function') {
    const n = i.name, f = Math[n] || Math[n.replace(/f$/, '')] || { exp2: (x) => Math.pow(2, x), exp2f: (x) => Math.pow(2, x) }[n];
    if (!f) throw new Error('engine: ' + n); env[n] = f;
  }
  const x = new WebAssembly.Instance(module, { env }).exports; x.cm_start(rate, base + STACK);
  const ints = () => new Int32Array(memory.buffer, x.cm_params(), x.cm_params_size() / 4), floats = () => new Float32Array(memory.buffer, x.cm_params(), x.cm_params_size() / 4);
  return {
    /** p:{instrument, cabinet, mic, distance, delay, delay2, slots:{drive:{on, model, knobs}}} */
    set(p) {
      const i = ints(), f = floats(); i.fill(0); i[0] = p.enabled === false ? 0 : 1; i[1] = p.instrument; i[2] = p.cabinet; f[3] = p.mic; f[4] = p.distance; f[5] = p.delay; f[6] = p.delay2;
      SLOTS.forEach((s, n) => { const u = p.slots[s], at = HEAD + n * UNIT; if (!u) return; i[at] = u.on ? 1 : 0; i[at + 1] = u.model; u.knobs.forEach((v, k) => { f[at + 2 + k] = v; }); });
      x.cm_publish();
    },
    run(l, r, n) {
      const a = new Float32Array(memory.buffer, x.cm_left(), n), b = new Float32Array(memory.buffer, x.cm_right(), n);
      a.set(l); b.set(r); x.cm_process(n); l.set(new Float32Array(memory.buffer, x.cm_left(), n)); r.set(new Float32Array(memory.buffer, x.cm_right(), n));
    },
    params: () => new Uint8Array(memory.buffer, x.cm_params(), x.cm_params_size()).slice(),
  };
}
// App 的效果器核心在網頁上即時跑:輸入一軌還沒進效果器的琴,輸出左右聲道。
class Rig extends AudioWorkletProcessor {
  constructor(o) {
    super(); const p = o.processorOptions; this.alive = true; this.engine = makeEngine(new WebAssembly.Module(p.bytes), sampleRate, p.heap); this.engine.set(p.params);
    this.port.onmessage = (e) => { if (e.data) this.engine.set(e.data); else this.alive = false; };
  }
  process(inputs, outputs) {
    const a = inputs[0], [l, r] = outputs[0]; if (a && a[0]) { l.set(a[0]); r.set(a[0]); } this.engine.run(l, r, l.length); return this.alive;
  }
}
registerProcessor('cm-rig', Rig);
