(function () {
  var root = document.querySelector('.one'), S = window.CMAudio, A = window.CMApp; if (!root || !S) return;
  var LOOP = 24, FADE = 0.06, BASE = [4, 3, 1.5, 1.8], PAD = 0.25, RIFF = 60 / 110 * 16, BEAT = 60 / 80, calm = matchMedia('(prefers-reduced-motion: reduce)').matches;
  var $ = function (s, r) { return (r || root).querySelector(s); }, $$ = function (s, r) { return [].slice.call((r || root).querySelectorAll(s)); };
  var press = function (b, on) { b.setAttribute('aria-pressed', String(on)); }, pressed = function (b) { return b.getAttribute('aria-pressed') === 'true'; };
  var goState = function (b, on) { press(b, on); b.setAttribute('aria-label', on ? '停止' : '播放'); };
  var esc = function (t) { var d = document.createElement('i'); d.textContent = t; return d.innerHTML; };
  addEventListener('pointerdown', function () { if (navigator.audioSession) { try { navigator.audioSession.type = 'playback'; } catch (e) { return; } } }, { once: true, capture: true });

  // ---- 一次只有一個東西在響
  var holder = null;
  function take(stop) { if (holder && holder !== stop) { var h = holder; holder = null; h(); } holder = stop; }
  function free(stop) { if (holder === stop) holder = null; }
  function hushOthers() { S.stopAll(); var m = $('[data-tc-play]'); if (m && m.textContent.trim() === '停止') m.click(); }
  root.addEventListener('click', function (e) { if (e.isTrusted && holder && e.target.closest('[data-demo] button, .tc button')) { var h = holder; holder = null; h(); } }, true);
  document.addEventListener('cmsound', function (e) { if (!e.detail.on && holder) { var h = holder; holder = null; h(); } });
  document.addEventListener('visibilitychange', function () { if (document.hidden && holder) { var h = holder; holder = null; h(); } });

  // 錄音那支手機不自己示範，等人來按
  addEventListener('load', function () { $$('[data-demo]').forEach(function (p) { p.dispatchEvent(new Event('pointerdown')); }); });

  // ---- 波形
  function wave(cv, part, on) {
    var w = cv.clientWidth, h = cv.clientHeight, d = Math.min(2, devicePixelRatio || 1); if (!w) return;
    if (cv.width !== Math.round(w * d) || cv.height !== Math.round(h * d)) { cv.width = Math.round(w * d); cv.height = Math.round(h * d); }
    var p = cv.peaks || (cv.peaks = JSON.parse(cv.dataset.peaks)), g = cv.getContext('2d'), step = w < 320 ? 4 : 6, bar = step * 0.58, n = Math.floor(w / step);
    g.setTransform(d, 0, 0, d, 0, 0); g.clearRect(0, 0, w, h);
    for (var i = 0; i < n; i++) {
      var v = p[Math.min(p.length - 1, Math.floor(i / n * p.length))] / 100, y = Math.max(bar, v * h);
      g.fillStyle = !on ? '#D3D3D8' : (part > 0 && i / n <= part ? '#007AFF' : (part > 0 ? '#9CCBFF' : '#4DA2FF')); g.beginPath();
      if (g.roundRect) g.roundRect(i * step, (h - y) / 2, bar, y, bar / 2); else g.rect(i * step, (h - y) / 2, bar, y); g.fill();
    }
  }

  // ---- 示範歌：最上面疊軌、混音卡，用的是同一首、同一個播放
  (function () {
    var files = ['guitar', 'bass', 'drums', 'other'].map(function (n) { return 'assets/home/one/' + n + '.m4a'; });
    var cards = $$('[data-view]'), hero = cards[0], desk = cards[1], lanes = $$('.ln', hero), rows = $$('[data-mix]', desk), list = $('.mx', desk), one = $('[data-mix-one]', desk);
    var raw = JSON.parse(list.dataset.raw), mixed = JSON.parse(list.dataset.mixed), view = 'hero', nodes = null, began = 0, token = 0, waiting = false, raf = 0, sliding = 0;
    var fader = function (r) { return $('input', r); };
    function heroLevels() { return lanes.map(function (b, i) { return pressed(b) ? BASE[i] : 0; }); }
    function deskLevels() {
      var any = rows.some(function (r) { return pressed($('.hs-solo', r)); });
      return rows.map(function (r, i) { var on = any ? pressed($('.hs-solo', r)) : !pressed($('.hs-mute', r)), v = +fader(r).value / mixed[i]; r.classList.toggle('off', !on); return on ? v * v * BASE[i] : 0; });
    }
    function apply() { var l = view === 'hero' ? heroLevels() : deskLevels(); if (nodes) nodes.forEach(function (n, i) { n.gain.gain.setTargetAtTime(l[i], S.now(), 0.05); }); }
    function part() { return nodes ? ((S.now() - began) % LOOP) / LOOP : 0; }
    function draw() { var p = part(); lanes.forEach(function (b) { wave($('canvas', b), p, pressed(b)); }); }
    function words() {
      var names = lanes.filter(pressed).map(function (b) { return b.dataset.name; }), say = $('.oc-say', hero), left = 4 - names.length;
      $('strong', say).textContent = waiting ? '載入中…' : !names.length ? '四軌都關掉了' : names.length === 4 ? '四軌疊在一起了' : names.join('＋');
      $('span', say).textContent = left === 4 ? '按一軌打開' : left ? '還有 ' + left + ' 軌可以疊上去' : '再按一次可以關掉那一軌';
      $$('[data-song-go]').forEach(function (b) { goState(b, !!nodes || waiting); });
    }
    function tick() { draw(); if (nodes) raf = requestAnimationFrame(tick); }
    function stop() { token++; waiting = false; cancelAnimationFrame(raf); if (nodes) nodes.forEach(function (n) { n.gain.gain.setTargetAtTime(0, S.now(), 0.02); try { n.src.stop(S.now() + 0.12); } catch (e) { n.src = null; } }); nodes = null; free(stop); draw(); words(); }
    function start() {
      if (nodes || waiting) { apply(); return; } hushOthers(); take(stop); var mine = ++token; waiting = true; words();
      Promise.all(files.map(S.load)).then(function (bufs) {
        if (mine !== token) return; waiting = false; if (!S.live()) { stop(); return; }
        nodes = bufs.map(function (b) { var g = S.gain(0), s = S.play(b, PAD, g); s.loop = true; s.loopStart = PAD; s.loopEnd = PAD + LOOP; return { gain: g, src: s }; }); began = S.now() + 0.02; apply(); words(); tick();
      }).catch(function () { if (mine !== token) return; stop(); $('.oc-say strong', hero).textContent = '聲音沒載到，再按一次試試'; });
    }
    var touched = false;
    lanes.forEach(function (b, i) { b.addEventListener('click', function () { view = 'hero'; var first = !touched && !nodes; touched = true; if (!(first && i === 0)) press(b, !pressed(b)); if (lanes.some(pressed)) start(); apply(); draw(); words(); }); });
    cards.forEach(function (c) { $('[data-song-go]', c).addEventListener('click', function () { touched = true; if (nodes || waiting) { stop(); return; } view = c.dataset.view; if (view === 'hero' && !lanes.some(pressed)) press(lanes[0], true); start(); words(); }); });
    function paint(r) { fader(r).style.setProperty('--v', fader(r).value + '%'); }
    function touchDesk() { view = 'mix'; apply(); }
    function label(done) { one.textContent = done ? '復原' : '一鍵混音'; one.dataset.done = done ? '1' : ''; var s = $('.oc-say', desk); $('strong', s).textContent = done ? '四軌都調好了' : '剛錄完的音量'; $('span', s).textContent = done ? '推桿還是可以自己拉' : '按右邊那顆，一次調好'; }
    function slide(to) {
      cancelAnimationFrame(sliding); var from = rows.map(function (r) { return +fader(r).value; }), t0 = performance.now(), T = calm ? 1 : 700;
      (function f(t) { var k = Math.min(1, Math.max(0, (t - t0) / T)), e = 1 - Math.pow(1 - k, 3); rows.forEach(function (r, i) { fader(r).value = from[i] + (to[i] - from[i]) * e; paint(r); }); touchDesk(); if (k < 1) sliding = requestAnimationFrame(f); })(t0);
    }
    rows.forEach(function (r) {
      paint(r); fader(r).addEventListener('input', function () { cancelAnimationFrame(sliding); paint(r); touchDesk(); });
      $$('.hs-mute, .hs-solo', r).forEach(function (b) { b.addEventListener('click', function () { press(b, !pressed(b)); touchDesk(); }); });
    });
    one.addEventListener('click', function () { var done = !one.dataset.done; label(done); slide(done ? mixed : raw); start(); });
    addEventListener('resize', draw); draw(); words();
  })();

  // ---- 靈感：聲音、塗鴉
  (function () {
    var card = $('.id-voice'), b = $('[data-idea-go]', card), cv = $('canvas', card), LEN = 8.4, src = null, g = null, t0 = 0, token = 0, raf = 0;
    function stop() { token++; cancelAnimationFrame(raf); if (src) { g.gain.setTargetAtTime(0, S.now(), 0.03); try { src.stop(S.now() + 0.2); } catch (e) { src = null; } } src = null; free(stop); goState(b, false); wave(cv, 0, true); }
    function tick() { var p = (S.now() - t0) / LEN; if (p >= 1) { stop(); return; } wave(cv, p, true); raf = requestAnimationFrame(tick); }
    b.addEventListener('click', function () {
      if (pressed(b)) { stop(); return; } hushOthers(); take(stop); goState(b, true); var mine = ++token;
      S.load('assets/home/one/guitar.m4a').then(function (buf) { if (mine !== token) return; if (!S.live()) { stop(); return; } g = S.gain(4.5); src = S.play(buf, PAD, g); t0 = S.now(); tick(); }).catch(stop);
    });
    wave(cv, 0, true); addEventListener('resize', function () { if (!src) wave(cv, 0, true); });
    var box = $('.id-draw'), dv = $('canvas', box), clear = $('[data-draw-clear]', box), c = dv.getContext('2d'), last = null;
    function size() { var d = Math.min(2, devicePixelRatio || 1), w = dv.clientWidth, h = dv.clientHeight; if (dv.width === Math.round(w * d) && dv.height === Math.round(h * d)) return; dv.width = Math.round(w * d); dv.height = Math.round(h * d); c.setTransform(d, 0, 0, d, 0, 0); c.lineCap = c.lineJoin = 'round'; c.strokeStyle = '#007AFF'; c.lineWidth = 4; box.classList.remove('has'); clear.hidden = true; }
    var at = function (e) { var r = dv.getBoundingClientRect(); return [e.clientX - r.left, e.clientY - r.top]; };
    dv.addEventListener('pointerdown', function (e) { dv.setPointerCapture(e.pointerId); last = at(e); c.beginPath(); c.moveTo(last[0], last[1]); c.lineTo(last[0] + 0.1, last[1]); c.stroke(); box.classList.add('has'); clear.hidden = false; });
    dv.addEventListener('pointermove', function (e) { if (!last) return; (e.getCoalescedEvents ? e.getCoalescedEvents() : [e]).concat([]).forEach(function (x) { var p = at(x); c.beginPath(); c.moveTo(last[0], last[1]); c.lineTo(p[0], p[1]); c.stroke(); last = p; }); });
    ['pointerup', 'pointercancel'].forEach(function (t) { dv.addEventListener(t, function () { last = null; }); });
    clear.addEventListener('click', function () { c.clearRect(0, 0, dv.clientWidth, dv.clientHeight); box.classList.remove('has'); clear.hidden = true; });
    size(); addEventListener('resize', size);
  })();

  // ---- 音箱和踏板
  (function () {
    var rig = $('[data-rig]'), card = rig.closest('.oc-card'), go = $('[data-rig-go]', card), say = $('.oc-say', card), slot = $('.rg-pedal', rig), pimg = $('img', slot), box = $('.rg-amp', rig), aimg = $('img', box), wire = $('.rg-wire', rig), G = 'assets/home/gear/';
    var amps = JSON.parse(rig.dataset.amps), first = rig.dataset.first.split(','), pedals = $$('[data-pedal]', card), tabs = $$('[data-group]', card), amp = amps.findIndex(function (a) { return a[0] === first[0]; }), pedal = pedals.find(function (p) { return p.dataset.pedal === first[1]; });
    var voice = null, want = 0, began = 0, on = false, note = '', level = 0, raf = 0;
    function lines() {
      var o = wire.getBoundingClientRect(), p = slot.getBoundingClientRect(), a = box.getBoundingClientRect(), k = $$('path', wire), y1 = p.top - o.top + p.height * 0.5, y2 = a.top - o.top + a.height * 0.72, x1 = p.left - o.left + 6, x2 = p.right - o.left - 6, x3 = a.left - o.left + 10, mid = (x3 - x2) / 2;
      var A1 = 'M0 ' + (y1 + 60) + 'C' + x1 * 0.6 + ' ' + (y1 + 60) + ' ' + x1 * 0.8 + ' ' + y1 + ' ' + x1 + ' ' + y1, A2 = 'M' + x2 + ' ' + y1 + 'C' + (x2 + mid) + ' ' + y1 + ' ' + (x3 - mid) + ' ' + y2 + ' ' + x3 + ' ' + y2;
      [A1, A2, A1, A2].forEach(function (d, i) { k[i].setAttribute('d', d); });
    }
    function draw() {
      var name = amps[amp][1], src = G + 'amp-' + amps[amp][0] + '.webp'; if (aimg.getAttribute('src') !== src) { aimg.src = src; aimg.alt = name + ' 音箱'; box.classList.remove('go'); void box.offsetWidth; box.classList.add('go'); }
      slot.classList.toggle('none', !pedal); if (pedal) { var s = G + pedal.dataset.pedal + '.webp'; if (pimg.getAttribute('src') !== s) { pimg.src = s; pimg.alt = pedal.dataset.name; slot.classList.remove('drop'); void slot.offsetWidth; slot.classList.add('drop'); } }
      pedals.forEach(function (p) { press(p, p === pedal); }); wire.style.setProperty('--wire', pedal ? getComputedStyle(pedal).getPropertyValue('--c') : '#C7C7CC');
      $('strong', say).textContent = name + (pedal ? ' ＋ ' + pedal.dataset.name : ''); $('span', say).textContent = note || (on ? '換一顆踏板，或左右換音箱' : '按播放，或直接踩一顆'); goState(go, on); lines();
    }
    function quiet() { if (!voice) return; var v = voice; voice = null; v.gain.gain.setTargetAtTime(0, S.now(), FADE / 3); try { v.src.stop(S.now() + FADE * 4); } catch (e) { v.src = null; } }
    function stop() { on = false; want++; quiet(); free(stop); draw(); }
    function meter() { cancelAnimationFrame(raf); var t = (S.now() - began) / (60 / 110 / 2); level = voice ? 0.55 + 0.45 * Math.abs(Math.cos(t * Math.PI / 2)) : level * 0.88; wire.style.setProperty('--lv', level.toFixed(3)); if (voice || level > 0.02) raf = requestAnimationFrame(meter); }
    function play() {
      if (!on) { hushOthers(); take(stop); } on = true; note = ''; draw(); var mine = ++want;
      S.load('assets/home/riff/' + amps[amp][0] + '_' + (pedal ? pedal.dataset.pedal : 'none') + '.m4a').then(function (buf) {
        if (mine !== want) return; if (!S.live()) { stop(); return; }
        if (!voice) began = S.now(); quiet(); var g = S.gain(0), s = S.play(buf, PAD + (S.now() + 0.02 - began) % RIFF, g); s.loop = true; s.loopStart = PAD; s.loopEnd = PAD + RIFF; g.gain.setTargetAtTime(1.1, S.now() + 0.02, FADE / 3); voice = { src: s, gain: g }; meter();
      }).catch(function () { if (mine !== want) return; note = '聲音沒載到，再按一次試試'; stop(); note = ''; });
    }
    function turn(way) { amp = (amp + way + amps.length) % amps.length; box.style.setProperty('--way', way); if (on) play(); else draw(); }
    go.addEventListener('click', function () { if (on) stop(); else play(); });
    pedals.forEach(function (p) { p.addEventListener('click', function () { pedal = on && p === pedal ? null : p; play(); }); });
    $$('[data-turn]', rig).forEach(function (b) { b.addEventListener('click', function () { turn(+b.dataset.turn); }); });
    var sx = null; box.addEventListener('pointerdown', function (e) { sx = e.clientX; }); addEventListener('pointerup', function (e) { if (sx === null) return; var by = e.clientX - sx; sx = null; if (Math.abs(by) > 40) turn(by < 0 ? 1 : -1); }); addEventListener('pointercancel', function () { sx = null; });
    function group(k) { tabs.forEach(function (t) { t.setAttribute('aria-selected', String(t.dataset.group === k)); }); $$('.rg-row', card).forEach(function (r) { r.hidden = r.dataset.row !== k; }); }
    tabs.forEach(function (t) { t.addEventListener('click', function () { group(t.dataset.group); }); });
    addEventListener('resize', lines); [aimg, pimg].forEach(function (i) { i.addEventListener('load', lines); }); draw();
  })();

  // ---- 指板（首屏與和弦譜共用）：五格視窗、左右換把位，名字用 App 的和弦引擎認
  var LABEL = ['E', 'A', 'D', 'G', 'B', 'e'], GAUGE = [3.4, 2.9, 2.4, 1.9, 1.6, 1.3], WINDOW = 5, TOP_BASE = 15, RING = 1.5;
  function chordNames(f) { return (A.engine('detectChordFromFrets', [f, 'standard', 0]) || []).slice(0, 3); }
  function also(f, got) { return got.length > 1 ? '也像 ' + got.slice(1).join('、') : got.length ? '' : f.every(function (x) { return x < 0; }) ? '六條弦都悶住了，點一格試試' : '認不出名字，照樣能存進這首歌'; }
  function makeNeck(el, onChange) {
    var board = $('.nk-b', el), span = $('.nk-f span', el), low = $('[data-shift="-1"]', el), high = $('[data-shift="1"]', el), frets = [0, 0, 0, 0, 0, 0], base = 1, rings = {}, raf = 0;
    function row(s) {
      var f = frets[s], h = '<span class="nk-l" aria-hidden="true">' + LABEL[s] + '</span><button type="button" class="nk-o' + (f === 0 ? ' open' : '') + '" data-s="' + s + '" data-f="o" aria-label="' + LABEL[s] + ' 弦：' + (f < 0 ? '悶弦' : f === 0 ? '空弦' : '按第 ' + f + ' 格') + '">' + (f < 0 ? '✕' : f === 0 ? '○' : '') + '</button>';
      for (var n = base; n < base + WINDOW; n++) h += '<button type="button" class="' + (f === n ? 'on' : '') + '" data-s="' + s + '" data-f="' + n + '" aria-pressed="' + (f === n) + '" aria-label="' + A.fretLabel(LABEL[s], n) + '"><i>' + n + '</i></button>';
      return h;
    }
    function render() {
      var h = ''; for (var s = 5; s >= 0; s--) h += row(s); board.innerHTML = h + '<svg aria-hidden="true"></svg>'; span.textContent = base + '–' + (base + WINDOW - 1) + ' 格'; low.disabled = base <= 1; high.disabled = base >= TOP_BASE; lines();
    }
    function lines() {
      var svg = $('svg', board), first = $('[data-f="' + base + '"]', board); if (!first || !first.offsetWidth) return; var x0 = first.offsetLeft, w = first.offsetWidth, y0 = first.offsetTop, h = first.offsetHeight, end = w * WINDOW, out = '';
      svg.style.cssText = 'left:' + x0 + 'px;top:' + y0 + 'px;width:' + end + 'px;height:' + h * 6 + 'px'; for (var n = 0; n <= WINDOW; n++) out += '<line' + (n === 0 && base === 1 ? ' class="nut"' : '') + ' x1="' + n * w + '" x2="' + n * w + '" y1="' + h * 0.28 + '" y2="' + h * 5.72 + '"/>';
      for (var s = 5; s >= 0; s--) { var y = (5 - s + 0.5) * h; out += '<path data-line="' + s + '" data-y="' + y + '" class="' + (frets[s] < 0 ? 'mute' : '') + '" stroke-width="' + GAUGE[s] + '" d="M0 ' + y + 'H' + end + '"/>'; } svg.innerHTML = out; svg.dataset.w = w;
    }
    function wobble() {
      var now = performance.now() / 1000, alive = false, svg = $('svg', board), w = +svg.dataset.w, end = w * WINDOW;
      Object.keys(rings).forEach(function (s) {
        var p = $('[data-line="' + s + '"]', svg), t = now - rings[s], y = +p.dataset.y, from = Math.min(end * 0.8, Math.max(0, frets[s] - base + 0.5) * w * (frets[s] > 0 ? 1 : 0)); if (t < 0) { alive = true; return; }
        if (t > RING || frets[s] < 0) { delete rings[s]; p.classList.remove('ring'); p.setAttribute('d', 'M0 ' + y + 'H' + end); return; }
        alive = true; p.classList.add('ring'); var a = 11 * Math.exp(-t * 2.6) * Math.sin(t * 2 * Math.PI * (9 + +s)); p.setAttribute('d', 'M0 ' + y + 'H' + from.toFixed(1) + 'Q' + ((from + end) / 2).toFixed(1) + ' ' + (y + a).toFixed(2) + ' ' + end + ' ' + y);
      });
      raf = alive ? requestAnimationFrame(wobble) : 0;
    }
    function ring(s, late) { if (calm) return; rings[s] = performance.now() / 1000 + (late || 0); if (!raf) raf = requestAnimationFrame(wobble); }
    function strum(o) { var k = 0; frets.forEach(function (f, s) { if (f >= 0) ring(s, 0.04 * k++); }); if (S.live()) S.frets(frets, o || {}); }
    function set(f) { frets = f.slice(); var up = frets.filter(function (x) { return x > 0; }), hi = Math.max.apply(null, up.concat([1])), lo = Math.min.apply(null, up.concat([hi])); if (hi > base + WINDOW - 1 || (up.length && lo < base)) base = hi <= WINDOW ? 1 : Math.min(TOP_BASE, lo); render(); }
    board.addEventListener('click', function (e) {
      var b = e.target.closest('[data-s]'); if (!b) return; letGo(); hushOthers(); var s = +b.dataset.s, f = b.dataset.f === 'o' ? (frets[s] === 0 ? -1 : 0) : +b.dataset.f; frets = frets.map(function (x, i) { return i === s ? f : x; }); render();
      var again = $('[data-s="' + s + '"][data-f="' + b.dataset.f + '"]', board); if (again) again.focus({ preventScroll: true }); if (f >= 0) { ring(s); if (S.live()) S.strum([S.open(s) + f]); } onChange(frets.slice());
    });
    $$('[data-shift]', el).forEach(function (b) { b.addEventListener('click', function () { base = Math.min(TOP_BASE, Math.max(1, base + +b.dataset.shift)); render(); }); });
    addEventListener('resize', lines); return { set: set, strum: strum };
  }
  var chart = null;   // 和弦譜現在的和弦與按法（下一版的彈唱也用同一份）
  function letGo() { if (holder) { var h = holder; holder = null; h(); } }

  // ---- 首屏：試按法
  (function () {
    var box = $('[data-try]'); if (!box || !A) return; var odd = $$('[data-odd]', box), name = $('.tr-name strong', box), sub = $('.tr-name span', box), neck = makeNeck($('[data-neck]', box), show);
    function show(f) { var got = chordNames(f); name.textContent = got[0] || '—'; sub.textContent = also(f, got); odd.forEach(function (b) { press(b, b.dataset.odd === JSON.stringify(f).replace(/,/g, ', ')); }); }
    function load(b) { var f = JSON.parse(b.dataset.odd); neck.set(f); show(f); }
    odd.forEach(function (b) { b.addEventListener('click', function () { letGo(); hushOthers(); load(b); neck.strum(); }); });
    $('[data-try-go]', box).addEventListener('click', function () { letGo(); hushOthers(); neck.strum(); }); load(odd[0]);
  })();

  // ---- 和弦譜：換按法，那一格的名字跟著換
  (function () {
    var box = $('[data-chart]'); if (!box || !A) return; var meta = JSON.parse(box.dataset.song), bars = $$('[data-bar]', box), out = $('.cd-out', box), go = $('[data-chart-go]', box);
    var shape = bars.map(function (b) { return A.frets(b.textContent, meta).slice(); }), at = 0, timer = null, neck = makeNeck($('[data-neck]', box), function (f) {
      shape = shape.map(function (x, i) { return i === at ? f : x; }); bars[at].innerHTML = '<b>' + esc(chordNames(f)[0] || '自訂') + '</b>'; words(); changed();
    });
    function words() { var got = chordNames(shape[at]); $('b', out).textContent = got[0] || '—'; $('span', out).textContent = also(shape[at], got); bars.forEach(function (b, i) { press(b, i === at); }); }
    function show(i) { at = i; neck.set(shape[i]); words(); }
    function hit() { neck.strum({ stagger: 0.018, vel: 78, dur: 1.7 }); }
    function stop() { clearInterval(timer); timer = null; bars.forEach(function (b) { b.classList.remove('now'); }); goState(go, false); free(stop); }
    bars.forEach(function (b, i) { b.addEventListener('click', function () { letGo(); hushOthers(); show(i); hit(); }); });
    $('[data-chart-hit]', box).addEventListener('click', function () { letGo(); hushOthers(); hit(); });
    go.addEventListener('click', function () {
      if (timer) { stop(); return; } hushOthers(); take(stop); goState(go, true); var i = 0;
      var step = function () { if (i >= bars.length) { stop(); return; } bars.forEach(function (b, k) { b.classList.toggle('now', k === i); }); show(i); hit(); i++; }; step(); timer = setInterval(step, BEAT * 3000);
    });
    function changed() { document.dispatchEvent(new CustomEvent('cmchart')); }
    chart = function () { return bars.map(function (b, i) { return { name: b.textContent.trim(), frets: shape[i].slice() }; }); };
    $$('input', box).forEach(function (i) { i.addEventListener('input', changed); }); show(0);
  })();
  function lyric(n) { var i = $$('[data-chart] input')[n]; return i ? i.value.trim() : ''; }
  window.CMOne = { $: $, $$: $$, press: press, pressed: pressed, goState: goState, wave: wave, take: take, free: free, hushOthers: hushOthers, calm: calm, chart: chart, lyric: lyric };
})();
