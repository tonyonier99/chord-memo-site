(function () {
  var O = window.CMOne, S = window.CMAudio; if (!O || !S) return;
  var PAD = 0.25, FADE = 0.03, press = O.press, pressed = O.pressed;
  // 剛錄完的音量、按混音之後的音量（示意）
  var BASE = { guitar: 4, bass: 3, drums: 1.5, other: 1.8 }, RAW = { guitar: 1.3, bass: 0.35, drums: 0.5, other: 1.7 }, GLUE = { threshold: -26, ratio: 3, attack: 0.012, release: 0.16 }, LOUDER = 1.3;
  var TEXT = { loading: '載入中…', failed: '聲音沒載到，再按一次試試' };

  function paint(cv, color) {   // 波形：一條一條的直線，跟編曲頁一樣
    var w = cv.clientWidth, h = cv.clientHeight, d = Math.min(2, devicePixelRatio || 1); if (!w || !cv.dataset.peaks) return; cv.width = Math.round(w * d); cv.height = Math.round(h * d);
    var p = cv.peaks || (cv.peaks = JSON.parse(cv.dataset.peaks)), g = cv.getContext('2d'), n = Math.floor(w / 3), i, y; g.setTransform(d, 0, 0, d, 0, 0); g.clearRect(0, 0, w, h); g.fillStyle = color;
    for (i = 0; i < n; i++) { y = Math.max(1.5, p[Math.min(p.length - 1, Math.floor(i / n * p.length))] / 100 * (h - 6)); g.fillRect(i * 3, (h - y) / 2, 2, y); }
  }
  function beats(cv, hits) {   // 伴奏：鼓打在哪裡，小鼓長、大鼓短
    var w = cv.clientWidth, h = cv.clientHeight, d = Math.min(2, devicePixelRatio || 1); if (!w) return; cv.width = Math.round(w * d); cv.height = Math.round(h * d);
    var g = cv.getContext('2d'); g.setTransform(d, 0, 0, d, 0, 0); g.clearRect(0, 0, w, h); g.fillStyle = '#007AFF'; hits.forEach(function (x) { var t = h * (x[1] ? 0.24 : 0.42); g.fillRect(Math.min(w - 2, x[0] * w), h - 7 - t, 2, t); });
  }

  function deck(box) {
    var kind = box.dataset.ar, LOOP = +box.dataset.loop, $ = function (s) { return box.querySelector(s); }, $$ = function (s) { return [].slice.call(box.querySelectorAll(s)); };
    var go = $('[data-ar-go]'), note = $('.ar-note'), head = $('.ar-p'), lanes = $$('.ar-l[data-lane]'), nodes = null, bus = null, token = 0, waiting = false, began = 0, at = 0, raf = 0, hits = box.dataset.hits ? JSON.parse(box.dataset.hits) : null;
    var mixOn = $('[data-ar-mix]'), masterOn = $('[data-ar-master]'), meters = $$('.ar-v u'), vols = $$('[data-vol]'), styles = $$('[data-style]');
    function style() { return styles.filter(pressed)[0].dataset.style; }
    function file(key) { return kind === 'backing' ? 'assets/home/next/' + (key === 'band' ? style() : key) + '.m4a' : 'assets/home/one/' + key + '.m4a'; }
    function heard(l) { var any = lanes.some(function (x) { return !x.hidden && pressed(x.querySelector('[data-solo]')); }); return !l.hidden && (any ? pressed(l.querySelector('[data-solo]')) : !pressed(l.querySelector('[data-mute]'))); }
    function level(l) { var k = l.dataset.lane; return !heard(l) ? 0 : kind === 'backing' ? 1 : kind === 'mix' && !pressed(mixOn) ? RAW[k] : BASE[k]; }
    function apply() { lanes.forEach(function (l, i) { l.classList.toggle('off', !heard(l)); if (nodes) nodes[i].g.gain.setTargetAtTime(level(l), S.now(), 0.06); }); if (bus && bus.wet) { var on = pressed(masterOn); bus.wet.gain.setTargetAtTime(on ? LOUDER : 0, S.now(), 0.05); bus.dry.gain.setTargetAtTime(on ? 0 : 1, S.now(), 0.05); } vols.forEach(function (v) { v.style.setProperty('--v', v.value + '%'); if (nodes && nodes[1].parts) nodes[1].parts[+v.dataset.vol].gain.setTargetAtTime(Math.pow(v.value / 100, 2), S.now(), 0.03); }); }
    function now() { return nodes ? ((S.now() - began) % LOOP + LOOP) % LOOP : at; }
    function clock() { var p = now(); head.style.transform = 'translateX(' + p / LOOP * 100 + '%)'; $('.ar-t b').textContent = O.time(p); }
    function draw() { lanes.forEach(function (l) { var cv = l.querySelector('canvas'); if (l.hidden) return; if (cv.dataset.peaks) paint(cv, '#007AFF'); else beats(cv, hits[style()]); }); clock(); }
    function meter() { if (!bus || !meters.length) return; bus.taps.forEach(function (a, i) { a.getFloatTimeDomainData(bus.data); var m = 0, k; for (k = 0; k < bus.data.length; k++) m = Math.max(m, Math.abs(bus.data[k])); bus.now[i] = Math.max(m, bus.now[i] * 0.9); meters[i].style.transform = 'scaleX(' + Math.max(0, Math.min(1, 1 + (20 * Math.log10(bus.now[i] + 1e-6) - 5) / 36)).toFixed(3) + ')'; }); }
    function tick() { clock(); meter(); if (nodes) raf = requestAnimationFrame(tick); }
    function say(t) { note.textContent = t || ''; }
    function route() {   // 總軌：原樣一條、壓過再放大一條，母帶鍵在兩條之間切
      var c = S.context(), sum = c.createGain(), out = S.gain(1), split = c.createChannelSplitter(2), b = { sum: sum, out: out, data: new Float32Array(1024), now: [0, 0], taps: [0, 1].map(function (i) { var a = c.createAnalyser(); a.fftSize = 1024; split.connect(a, i); return a; }) };
      if (!masterOn) { sum.connect(out); return b; }
      var g = c.createDynamicsCompressor(); Object.keys(GLUE).forEach(function (k) { g[k].value = GLUE[k]; }); b.dry = c.createGain(); b.wet = c.createGain(); b.wet.gain.value = 0; sum.connect(b.dry); sum.connect(g); g.connect(b.wet); b.dry.connect(out); b.wet.connect(out); b.dry.connect(split); b.wet.connect(split); return b;
    }
    function voice(buf, l, from) {
      var c = S.context(), g = c.createGain(), s = c.createBufferSource(), v = { g: g, s: s }; g.gain.value = 0; g.connect(bus.sum); s.buffer = buf; s.loop = true; s.loopStart = PAD; s.loopEnd = PAD + LOOP;
      if (l.dataset.lane === 'band') { var sp = c.createChannelSplitter(2); s.connect(sp); v.parts = [0, 1].map(function (i) { var x = c.createGain(); x.gain.value = Math.pow(vols[i].value / 100, 2); sp.connect(x, i); x.connect(g); return x; }); } else s.connect(g);
      s.start(c.currentTime + 0.03, PAD + from); return v;
    }
    function end(v) { v.g.gain.setTargetAtTime(0, S.now(), FADE); try { v.s.stop(S.now() + 0.15); } catch (e) { v.s = null; } }
    function stop() { token++; at = now(); cancelAnimationFrame(raf); waiting = false; if (nodes) nodes.forEach(end); nodes = null; if (bus) { var b = bus; bus = null; setTimeout(function () { b.out.disconnect(); }, 300); } meters.forEach(function (u) { u.style.transform = 'scaleX(0)'; }); O.free(stop); O.goState(go, false); say(); clock(); }
    function start() {
      if (nodes) { apply(); return; } if (waiting) return; O.hushOthers(); O.take(stop); var mine = ++token; waiting = true; O.goState(go, true); say(TEXT.loading);
      Promise.all(lanes.map(function (l) { return S.load(file(l.dataset.lane)); })).then(function (bufs) {
        if (mine !== token) return; waiting = false; say(); if (!S.live()) { stop(); return; } bus = route(); nodes = bufs.map(function (b, i) { return voice(b, lanes[i], at); }); began = S.now() + 0.03 - at; apply(); tick();
      }).catch(function () { if (mine !== token) return; stop(); say(TEXT.failed); });
    }
    function seek(t) { at = Math.max(0, Math.min(LOOP - 0.01, t)); if (nodes) { cancelAnimationFrame(raf); var old = nodes; Promise.all(lanes.map(function (l) { return S.load(file(l.dataset.lane)); })).then(function (bufs) { if (nodes !== old) return; old.forEach(end); nodes = bufs.map(function (b, i) { return voice(b, lanes[i], at); }); began = S.now() + 0.03 - at; apply(); tick(); }); } else clock(); }
    go.addEventListener('click', function () { if (nodes || waiting) stop(); else start(); });
    $('[data-ar-zero]').addEventListener('click', function () { seek(0); });
    $$('.ar-r .ar-w, .ar-l[data-lane] .ar-w').forEach(function (w) { w.addEventListener('click', function (e) { var r = w.getBoundingClientRect(); seek((e.clientX - r.left) / r.width * LOOP); }); });
    $$('[data-mute], [data-solo]').forEach(function (b) { b.addEventListener('click', function () { press(b, !pressed(b)); apply(); }); });
    [mixOn, masterOn].forEach(function (b) { if (b) b.addEventListener('click', function () { press(b, !pressed(b)); start(); apply(); }); });
    function enter(l, show) { l.hidden = !show; l.classList.toggle('in', show && !O.calm); draw(); apply(); }

    // 疊錄：加一軌，復原、重做
    var add = $('[data-ar-add]'), undo = $('[data-ar-undo]'), redo = $('[data-ar-redo]'), count = $('.ar-add b'), top = 1;
    function shown() { return lanes.filter(function (l) { return !l.hidden; }).length; }
    function tracks() { var n = shown(); count.textContent = n; add.disabled = n >= lanes.length; undo.disabled = n <= 1; redo.disabled = n >= top; }
    if (add) {
      add.addEventListener('click', function () { var l = lanes[shown()]; if (!l) return; enter(l, true); top = shown(); tracks(); start(); });
      undo.addEventListener('click', function () { enter(lanes[shown() - 1], false); tracks(); }); redo.addEventListener('click', function () { enter(lanes[shown()], true); tracks(); });
    }
    // 伴奏：加入、換樣式、音量
    var band = $('[data-ar-band]');
    function join() { if (!lanes[1].hidden) return; band.hidden = true; enter(lanes[1], true); }
    if (band) {
      band.addEventListener('click', function () { join(); start(); });
      styles.forEach(function (b) { b.addEventListener('click', function () {
        var fresh = !pressed(b); styles.forEach(function (x) { press(x, x === b); }); join(); draw(); if (!nodes) { start(); return; } if (!fresh) return; var mine = token;
        S.load(file('band')).then(function (buf) { if (mine !== token || !nodes || !pressed(b)) return; end(nodes[1]); nodes = [nodes[0], voice(buf, lanes[1], (now() + 0.03) % LOOP)]; apply(); }).catch(function () { say(TEXT.failed); });
      }); });
      vols.forEach(function (v) { v.addEventListener('input', function () { join(); apply(); }); });
    }
    $('.ar-t span').textContent = O.time(LOOP); new ResizeObserver(draw).observe(box); draw(); apply();
  }
  [].slice.call(document.querySelectorAll('[data-ar]')).forEach(deck);
})();
