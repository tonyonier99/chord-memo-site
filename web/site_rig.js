(function () {
  var box = document.querySelector('[data-rp]'), R = window.CMRigArt, O = window.CMOne, S = window.CMAudio; if (!box || !R || !O || !S) return;
  var D = JSON.parse(box.querySelector('script').textContent), $ = function (s) { return box.querySelector(s); }, $$ = function (s) { return [].slice.call(box.querySelectorAll(s)); };
  var KNOB_TRAVEL = 190, GAP = 36, STAGE = 454, PAD = 0.25, VOLUME = 1.38, FLICK = 50;
  var tabs = $('.rp-ins'), tone = $('.rp-tone'), menu = $('.rp-menu'), chain = $('.rp-chain > div'), stage = $('.rp-stage'), track = $('.rp-track'), strip = $('.rp-strip > div'), go = $('[data-rp-go]'), bar = $('.rp-dock input'), raw = $('.rp-raw');

  // ---- 一整套器材（改的時候一律換一份新的）
  function instrument(st) { return D.instruments[st.ins]; }
  function slotOf(st, id) { return instrument(st).slots.filter(function (s) { return s.id === id; })[0]; }
  function indexOf(slot, model) { for (var i = 0; i < slot.models.length; i++) if (slot.models[i].id === model) return i; return 0; }
  function fresh(slot, model, on) { return { on: on, model: model, knobs: slot.models[model].k.map(function (k) { return k[1]; }) }; }
  function load(ins, at) {
    var I = D.instruments[ins], t = I.tones[at], units = {};
    I.slots.forEach(function (s) { var u = t.units[s.id]; units[s.id] = u ? { on: true, model: indexOf(s, u[0]), knobs: u[1].slice() } : fresh(s, 0, false); });
    var hero = slotOf({ ins: ins }, I.hero); return { ins: ins, tone: at, at: I.hero, units: units, cab: hero.models[units[I.hero].model].cab || 0, mic: I.mic[0], dist: I.mic[1], changed: false };
  }
  function change(extra) { st = Object.assign({}, st, { changed: true }, extra); }
  function unit(id, next) { var o = {}; o[id] = Object.assign({}, st.units[id], next); change({ units: Object.assign({}, st.units, o) }); }
  var st = load(0, 0), hot = null, scale = 1, drag = 0;
  function model(id) { return slotOf(st, id).models[st.units[id].model]; }
  // 每個音色彈自己的一段：速度、長度、大小聲都不同（rig_loops.json）
  function piece() { return D.loops[instrument(st).tones[st.tone].id]; }
  function length() { var p = piece(); return 60 / p.bpm * p.beats; }

  // ---- 轉的時候顯示的字（照 RigKnob）
  function steps(k) { return k[2] === 'note' ? D.notes.length : k[2] === 'heads' ? D.heads.length : 0; }
  function spell(k, v) {
    if (k[2] === 'note') return D.notes[Math.round(v * (D.notes.length - 1))][0]; if (k[2] === 'heads') return D.heads[Math.round(v * (D.heads.length - 1))];
    if (k[2] && k[2][0] === 'db') { var d = Math.round((2 * v - 1) * k[2][1]); return d === 0 ? '0 dB' : (d > 0 ? '+' : '−') + Math.abs(d) + ' dB'; }
    if (k[2] && k[2][0] === 'ms') return Math.round(v * k[2][1]) + ' ms'; return String(Math.round(v * 100));
  }

  // ---- 畫面
  function order() { return instrument(st).slots.map(function (s) { return s.id; }); }
  function big(id) { return id === 'amp' || id === 'body'; }
  function size(id) { return id === 'amp' ? R.AMP : id === 'body' ? R.GUITAR : R.PEDAL; }
  function centers() { var x = 0, last = 0, out = []; order().forEach(function (id, i) { var w = size(id)[0]; x = i ? x + last / 2 + w / 2 + GAP : 0; last = w; out.push(x); }); return out; }
  function gear(id) {
    var m = model(id), u = st.units[id], say = function (i) { return spell(m.k[i], u.knobs[i]); }, h = id === st.at ? hot : null, cabs = instrument(st).cabs;
    if (id === 'body') return R.acoustic(m, u, say, h, { mic: st.mic, dist: st.dist });
    return id === 'amp' ? R.amp(m, u, say, h, { name: cabs[st.cab], mic: st.mic, dist: st.dist }) : R.pedal(m, u, say, h);
  }
  function build() {   // 換樂器時整排重建
    track.innerHTML = order().map(function (id) { var s = size(id); return '<div class="rp-g" data-gear="' + id + '"><svg viewBox="-4 -4 ' + (s[0] + 8) + ' ' + (s[1] + 8) + '" width="' + (s[0] + 8) + '" height="' + (s[1] + 8) + '"></svg></div>'; }).join('');
    chain.innerHTML = instrument(st).slots.map(function (s) { return '<button type="button" data-slot="' + s.id + '"' + (big(s.id) ? ' class="big"' : '') + '></button>'; }).join(''); fit();
  }
  function paint(id) { $('[data-gear="' + id + '"] svg').innerHTML = gear(id); }
  function place() {
    var c = centers(), ids = order(), i = ids.indexOf(st.at); track.style.transform = 'translateX(' + (-c[i] * scale + drag) + 'px)';
    $$('.rp-g').forEach(function (g, n) { g.style.transform = 'translate(-50%,-50%) translateX(' + c[n] * scale + 'px) scale(' + scale + ')'; g.classList.toggle('now', n === i); g.classList.toggle('under', st.at === 'body' && n < i); g.inert = n !== i; });
  }
  function fit() { scale = Math.min(1, (stage.clientWidth - 24) / R.AMP[0], stage.clientHeight / STAGE); place(); }
  function chips() {
    $$('.rp-chain button').forEach(function (b) { var id = b.dataset.slot, u = st.units[id], on = u.on && !pressed(raw), s = slotOf(st, id); b.innerHTML = '<span>' + (id === 'body' ? R.miniGuitar(on, 46) : R.mini(model(id), on, 46)) + '</span><em>' + s.short + '</em>'; b.setAttribute('aria-pressed', String(id === st.at)); b.setAttribute('aria-label', model(id).name + (u.on ? '（開）' : '（關）')); });
  }
  function models() {
    var s = slotOf(st, st.at); strip.parentNode.classList.toggle('one', s.models.length < 2);
    strip.innerHTML = s.models.map(function (m, i) { return '<button type="button" data-model="' + i + '" aria-pressed="' + (i === st.units[st.at].model) + '" aria-label="' + m.name + '"><span>' + (s.id === 'body' ? R.miniMic(m, 42) : R.mini(m, true, 42)) + '</span><em>' + m.short + '</em></button>'; }).join('');
  }
  function center(list) { var b = list.querySelector('[aria-pressed="true"]'), p = list.parentNode; if (b) p.scrollTo({ left: b.offsetLeft + b.offsetWidth / 2 - p.clientWidth / 2, behavior: O.calm ? 'auto' : 'smooth' }); }
  function label() { tone.querySelector('b').textContent = instrument(st).tones[st.tone].name; tone.querySelector('i').hidden = !st.changed; [].forEach.call(tabs.children, function (b, i) { b.setAttribute('aria-pressed', String(i === st.ins)); }); $('.rp-d').textContent = '0:' + String(Math.round(length())).padStart(2, '0'); }
  function all() { order().forEach(paint); chips(); models(); label(); place(); center(chain); center(strip); send(); }
  function pressed(b) { return b.getAttribute('aria-pressed') === 'true'; }
  function look(id) { if (id === st.at) return; st = Object.assign({}, st, { at: id }); hot = null; chips(); models(); place(); center(chain); center(strip); }
  function edited(id) { paint(id); label(); send(); }

  // ---- 選單（音色、箱體共用一種）
  function close() { menu.hidden = true; tone.setAttribute('aria-expanded', 'false'); }
  tone.addEventListener('click', function () {
    if (!menu.hidden) { close(); return; } tone.setAttribute('aria-expanded', 'true'); menu.hidden = false;
    menu.innerHTML = instrument(st).tones.map(function (t, i) { return '<button type="button" role="option" data-tone="' + i + '" aria-selected="' + (i === st.tone) + '">' + t.name + '</button>'; }).join('');
  });
  // 換樂器或換音色＝換一段曲子；正在播就從頭接著播新的
  function choose(ins, at) { var swap = ins !== st.ins; st = load(ins, at); hot = null; seek = 0; close(); if (swap) build(); all(); if (on) play(); else clock(); }
  menu.addEventListener('click', function (e) { var b = e.target.closest('[data-tone]'); if (!b) return; choose(st.ins, +b.dataset.tone); tone.focus({ preventScroll: true }); });
  tabs.addEventListener('click', function (e) { var i = [].indexOf.call(tabs.children, e.target.closest('button')); if (i >= 0 && i !== st.ins) choose(i, 0); });
  document.addEventListener('pointerdown', function (e) { if (!menu.hidden && !e.target.closest('.rp-bar')) close(); });
  box.addEventListener('keydown', function (e) { if (e.key === 'Escape') close(); });

  chain.addEventListener('click', function (e) { var b = e.target.closest('[data-slot]'); if (b) look(b.dataset.slot); });
  strip.addEventListener('click', function (e) {
    var b = e.target.closest('[data-model]'); if (!b) return; var s = slotOf(st, st.at), n = +b.dataset.model; if (n === st.units[st.at].model) return;
    unit(st.at, fresh(s, n, st.units[st.at].on)); if (s.models[n].cab !== undefined) change({ cab: s.models[n].cab }); chips(); models(); center(strip); edited(st.at);
  });
  raw.addEventListener('click', function () { O.press(raw, !pressed(raw)); chips(); send(); });

  // ---- 旋鈕、麥克風、腳踏開關、左右滑
  function turn(i, v) { var k = model(st.at).k[i], n = steps(k), to = Math.min(1, Math.max(0, v)); if (n) to = Math.round(to * (n - 1)) / (n - 1); if (to === st.units[st.at].knobs[i]) return; unit(st.at, { knobs: st.units[st.at].knobs.map(function (x, j) { return j === i ? to : x; }) }); edited(st.at); }
  function mic(p, d) { change({ mic: Math.min(1, Math.max(0, p)), dist: Math.min(instrument(st).reach[1], Math.max(instrument(st).reach[0], d)) }); edited(instrument(st).hero); }
  function toggle() { unit(st.at, { on: !st.units[st.at].on }); chips(); edited(st.at); }
  function cabinet() { change({ cab: (st.cab + 1) % instrument(st).cabs.length }); edited('amp'); }
  var hold = null, tapped = { key: '', t: 0 }, TWICE = 320;
  // 手指壓在旋鈕或麥克風上時頁面不捲；這一步要在畫面重畫之前，所以 pointerdown 的重畫延到下一格
  stage.addEventListener('touchstart', function (e) { if (e.cancelable && e.target.closest && e.target.closest('.now [data-knob], .now [data-mic]')) e.preventDefault(); }, { passive: false });
  function reset(k) { if (k != null) turn(k, model(st.at).k[k][1]); else mic(instrument(st).mic[0], instrument(st).mic[1]); }
  stage.addEventListener('pointerdown', function (e) {
    if (e.button) return; var k = e.target.closest('[data-knob]'), m = e.target.closest('[data-mic]');
    hold = { x: e.clientX, y: e.clientY, id: e.pointerId, moved: false, kind: k ? 'knob' : m ? 'mic' : 'page', k: k ? +k.dataset.knob : 0, v: k ? st.units[st.at].knobs[+k.dataset.knob] : 0, mic: st.mic, dist: st.dist, target: e.target };
    if (hold.kind !== 'page') { hot = k ? hold.k : 'mic'; stage.setPointerCapture(e.pointerId); requestAnimationFrame(function () { paint(st.at); }); }
  });
  stage.addEventListener('pointermove', function (e) {
    if (!hold || e.pointerId !== hold.id) return; var dx = e.clientX - hold.x, dy = e.clientY - hold.y; if (Math.abs(dx) + Math.abs(dy) > 5 && !hold.moved) { hold.moved = true; if (hold.kind === 'page' && e.pointerType === 'mouse') stage.setPointerCapture(e.pointerId); }
    if (hold.kind === 'knob') turn(hold.k, hold.v - dy / KNOB_TRAVEL);
    else if (hold.kind === 'mic') { var t = st.at === 'body' ? R.ACOUSTIC_MIC : R.micTrack(instrument(st).cabs[st.cab][0] === '1'); mic(hold.mic + dx / scale / (t.to - t.from), hold.dist + dy / scale / (t.far - t.near) * (t.max - t.min)); }
    else if (hold.moved) { var i = order().indexOf(st.at), edge = (i === 0 && dx > 0) || (i === order().length - 1 && dx < 0); drag = dx * (edge ? 0.3 : 1); track.classList.add('live'); place(); }
  });
  function drop(e) {
    if (!hold || e.pointerId !== hold.id) return; var h = hold, dx = drag; hold = null; drag = 0; track.classList.remove('live');
    if (h.kind !== 'page') { var key = st.at + h.kind + h.k, twice = !h.moved && tapped.key === key && e.timeStamp - tapped.t < TWICE; tapped = h.moved ? { key: '', t: 0 } : { key: key, t: e.timeStamp }; hot = null; if (twice) reset(h.kind === 'knob' ? h.k : null); paint(st.at); return; }
    if (h.moved) { var ids = order(), i = ids.indexOf(st.at), to = Math.abs(dx) > FLICK ? Math.min(ids.length - 1, Math.max(0, i + (dx < 0 ? 1 : -1))) : i; look(ids[to]); place(); return; }
    if (e.type !== 'pointerup') { place(); return; }
    if (h.target.closest('.now [data-foot]')) toggle(); else if (h.target.closest('.now [data-cab]')) cabinet(); else tapSide(e);
  }
  function tapSide(e) { var r = stage.getBoundingClientRect(), ids = order(), i = ids.indexOf(st.at), half = size(st.at)[0] * scale / 2, off = e.clientX - r.left - r.width / 2; if (Math.abs(off) > half + 6) look(ids[Math.min(ids.length - 1, Math.max(0, i + (off > 0 ? 1 : -1)))]); }
  ['pointerup', 'pointercancel'].forEach(function (n) { stage.addEventListener(n, drop); });
  stage.addEventListener('keydown', function (e) {
    var k = e.target.closest('[data-knob]'), m = e.target.closest('[data-mic]'), up = { ArrowUp: 1, ArrowRight: 1, ArrowDown: -1, ArrowLeft: -1 }[e.key], i, n, pick = null;
    if (up && k) { i = +k.dataset.knob; n = steps(model(st.at).k[i]); turn(i, st.units[st.at].knobs[i] + up * (n ? 1 / (n - 1) : 0.05)); pick = '[data-knob="' + i + '"]'; }
    else if (up && m) { mic(st.mic + up * 0.05, st.dist); pick = '[data-mic]'; }
    else if (e.key === ' ' || e.key === 'Enter') { if (e.target.closest('[data-foot]')) { toggle(); pick = '[data-foot]'; } else if (e.target.closest('[data-cab]')) { cabinet(); pick = '[data-cab]'; } }
    if (pick) { e.preventDefault(); var el = $('.rp-g.now ' + pick); if (el) el.focus({ preventScroll: true }); }
  });

  // ---- 聲音：App 的效果器核心（assets/rig/），在瀏覽器裡當場算
  var on = false, want = 0, node = null, src = null, band = null, out = null, began = 0, raf = 0, ready = null, queued = 0, seek = 0, held = false;
  function seconds(k) { return 60 / piece().bpm * D.notes[Math.round(k * (D.notes.length - 1))][1]; }
  function params() {
    var d = st.units.delay, m = d && model('delay'), t = d ? seconds(d.knobs[0]) : 0, two = m ? m.k.map(function (k) { return k[2]; }).lastIndexOf('note') : 0;
    return { enabled: !pressed(raw), instrument: st.ins, cabinet: st.cab, mic: st.mic, distance: st.dist, delay: t, delay2: two > 0 ? seconds(d.knobs[two]) : t, slots: st.units };
  }
  function send() { if (!node || queued) return; queued = requestAnimationFrame(function () { queued = 0; if (node) node.port.postMessage(params()); }); }
  function engine() {
    if (ready) return ready; var c = S.context();
    if (!c || !c.audioWorklet || !window.WebAssembly) return Promise.reject(new Error('no worklet'));
    ready = Promise.all([c.audioWorklet.addModule('assets/rig/worklet.js'), fetch('assets/rig/engine.wasm').then(function (r) { if (!r.ok) throw new Error(r.status); return r.arrayBuffer(); })]).then(function (got) { return got[1]; });
    ready.catch(function () { ready = null; }); return ready;
  }
  // 旋鈕全開也不爆音：CLEAN 以下原樣通過，再大就慢慢收住、最多到 TOP
  function limiter(c) {
    var CLEAN = 0.5, TOP = 0.72, WIDE = 4, N = 2049, soft = TOP - CLEAN, curve = new Float32Array(N), i, x, a, pre = c.createGain(), s = c.createWaveShaper();
    for (i = 0; i < N; i++) { x = (i / (N - 1) * 2 - 1) * WIDE; a = Math.abs(x); curve[i] = a <= CLEAN ? x : Math.sign(x) * (CLEAN + soft * Math.tanh((a - CLEAN) / soft)); }
    pre.gain.value = 1 / WIDE; s.curve = curve; s.oversample = '2x'; pre.connect(s); return { in: pre, out: s };
  }
  function quiet() { cancelAnimationFrame(raf); if (!node) return; var n = node, s = src, o = out; node = null; o.gain.setTargetAtTime(0, S.now(), 0.02); setTimeout(function () { try { s.stop(); } catch (e) { s = null; } n.port.postMessage(null); n.disconnect(); o.disconnect(); }, 180); }
  function stop() { on = false; want++; quiet(); O.free(stop); O.goState(go, false); clock(); }
  function clock() { var all = length(), p = node ? ((S.now() - began) % all + all) % all : seek; if (!held) { bar.value = p / all * 1000; bar.style.setProperty('--v', p / all * 100 + '%'); } $('.rp-t').textContent = '0:' + String(Math.floor(held ? bar.value / 1000 * all : p)).padStart(2, '0'); if (node) raf = requestAnimationFrame(clock); }
  function play() {
    if (!on) { O.hushOthers(); O.take(stop); } on = true; O.goState(go, true); var mine = ++want, song = piece(), all = length();
    Promise.all([engine(), S.load('assets/rig/' + instrument(st).tones[st.tone].id + '.m4a')]).then(function (got) {
      if (mine !== want) return; if (!S.live()) { stop(); return; } quiet(); var c = S.context(), split = c.createChannelSplitter(2);
      node = new AudioWorkletNode(c, 'cm-rig', { numberOfInputs: 1, numberOfOutputs: 1, outputChannelCount: [2], processorOptions: { bytes: got[0].slice(0), heap: D.heap, params: params() } });
      src = c.createBufferSource(); src.buffer = got[1]; src.loop = true; src.loopStart = PAD; src.loopEnd = PAD + all; out = S.gain(0); band = S.gain(song.band * song.gain); var wet = S.gain(song.gain);
      src.connect(split); split.connect(node, 0); split.connect(band, 1); var safe = limiter(c); node.connect(wet); wet.connect(safe.in); band.connect(safe.in); safe.out.connect(out); src.start(c.currentTime + 0.03, PAD + seek); began = c.currentTime + 0.03 - seek; out.gain.setTargetAtTime(VOLUME, c.currentTime + 0.03, 0.02); clock();
    }).catch(function () { if (mine !== want) return; stop(); tone.querySelector('b').textContent = '這個瀏覽器還不能試聽'; });
  }
  go.addEventListener('click', function () { if (on) stop(); else play(); });
  bar.addEventListener('input', function () { held = true; bar.style.setProperty('--v', bar.value / 10 + '%'); clock(); });
  bar.addEventListener('change', function () { held = false; seek = bar.value / 1000 * length() * 0.999; if (on) play(); else clock(); });

  new ResizeObserver(fit).observe(stage); build(); all(); clock();
  window.CMRig = { state: function () { return st; } };
})();
