(function () {
  var root = document.querySelector('.one'), S = window.CMAudio, A = window.CMApp; if (!root || !S) return;
  var PAD = 0.25, calm = matchMedia('(prefers-reduced-motion: reduce)').matches;
  var $ = function (s, r) { return (r || root).querySelector(s); }, $$ = function (s, r) { return [].slice.call((r || root).querySelectorAll(s)); };
  var press = function (b, on) { b.setAttribute('aria-pressed', String(on)); }, pressed = function (b) { return b.getAttribute('aria-pressed') === 'true'; };
  var goState = function (b, on) { press(b, on); b.setAttribute('aria-label', on ? '停止' : '播放'); };
  var time = function (s) { return Math.floor(s / 60) + ':' + ('0' + Math.floor(s % 60)).slice(-2); };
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

  function fit(el, name) { el.textContent = name; el.style.setProperty('--n', Math.max(2, name.length)); }   // 名字長的和弦字縮小，不擠到隔壁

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

  // ---- 靈感：聲音、塗鴉
  (function () {
    var card = $('.id-voice'), b = $('[data-idea-go]', card), cv = $('canvas', card), clock = $('[data-idea-t]', card), LEN = 8.4, src = null, g = null, t0 = 0, token = 0, raf = 0;
    function stop() { token++; cancelAnimationFrame(raf); if (src) { g.gain.setTargetAtTime(0, S.now(), 0.03); try { src.stop(S.now() + 0.2); } catch (e) { src = null; } } src = null; free(stop); goState(b, false); clock.textContent = time(LEN); wave(cv, 0, true); }
    function tick() { var p = (S.now() - t0) / LEN; if (p >= 1) { stop(); return; } clock.textContent = time(Math.max(0, p) * LEN); wave(cv, p, true); raf = requestAnimationFrame(tick); }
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

  // ---- 按法（首屏與和弦譜共用）：一條弦一列 ✕ ○ 1–5，左右換把位，名字用 App 的和弦引擎認
  var LABEL = ['E', 'A', 'D', 'G', 'B', 'e'], WINDOW = 5, TOP_BASE = 15, MUTE = -1, HITS = [[0, 84], [1.5, 58], [2, 72], [3, 60]], BAR = 4;
  function chordNames(f) { return (A.engine('detectChordFromFrets', [f, 'standard', 0]) || []).slice(0, 3); }
  function also(f, got) { return got.length > 1 ? '也像 ' + got.slice(1).join('、') : got.length ? '' : f.every(function (x) { return x < 0; }) ? '六條弦都悶住了，點一格試試' : '認不出名字，照樣能存進這首歌'; }
  function letGo() { if (holder) { var h = holder; holder = null; h(); } hushOthers(); }
  function makeBoard(el, onChange) {
    var grid = $('.bd-g', el), title = $('.bd-h b', el), range = $('.bd-h small', el), low = $('[data-shift="-1"]', el), high = $('[data-shift="1"]', el), name = $('.bd-o p b', el), sub = $('.bd-o p span', el), frets = [0, 0, 0, 0, 0, 0], base = 1;
    function cell(s, f) { var on = frets[s] === f; return '<button type="button" data-s="' + s + '" data-f="' + f + '" class="' + (on ? 'on' : '') + '" aria-pressed="' + on + '" aria-label="' + A.fretLabel(LABEL[s], f) + '">' + (f === MUTE ? '✕' : f === 0 ? '○' : f) + '</button>'; }
    function render() {
      var h = '', s, n; for (s = 5; s >= 0; s--) { h += '<div class="bd-r"><b aria-hidden="true">' + LABEL[s] + '</b>' + cell(s, MUTE) + cell(s, 0) + '<i></i>'; for (n = base; n < base + WINDOW; n++) h += cell(s, n); h += '</div>'; } grid.innerHTML = h;
      title.textContent = '第 ' + base + ' 品'; range.textContent = base + '–' + (base + WINDOW - 1) + ' 品'; low.disabled = base <= 1; high.disabled = base >= TOP_BASE; var got = chordNames(frets); name.textContent = got[0] || '—'; sub.textContent = also(frets, got);
    }
    function flash(s, late) { setTimeout(function () { var b = $('[data-s="' + s + '"].on', grid); if (!b || calm) return; b.classList.remove('hit'); void b.offsetWidth; b.classList.add('hit'); }, late * 1000); }
    function strum(o) { var gap = o && o.stagger != null ? o.stagger : 0, k = 0; frets.forEach(function (f, s) { if (f >= 0) flash(s, gap * k++); }); if (S.live()) S.frets(frets, Object.assign({ stagger: gap }, o)); }
    function set(f) { frets = f.slice(); var up = frets.filter(function (x) { return x > 0; }), hi = Math.max.apply(null, up.concat([1])), lo = Math.min.apply(null, up.concat([hi])); if (hi > base + WINDOW - 1 || (up.length && lo < base)) base = hi <= WINDOW ? 1 : Math.min(TOP_BASE, lo); render(); }
    grid.addEventListener('click', function (e) {
      var b = e.target.closest('[data-s]'); if (!b) return; letGo(); var s = +b.dataset.s, f = +b.dataset.f; frets = frets.map(function (x, i) { return i === s ? f : x; }); render();
      var again = $('[data-s="' + s + '"][data-f="' + f + '"]', grid); if (again) again.focus({ preventScroll: true }); if (f >= 0) { flash(s, 0); if (S.live()) S.strum([S.open(s) + f]); } onChange(frets.slice());
    });
    $$('[data-shift]', el).forEach(function (b) { b.addEventListener('click', function () { base = Math.min(TOP_BASE, Math.max(1, base + +b.dataset.shift)); render(); }); });
    $$('[data-hit]', el).forEach(function (b) { b.addEventListener('click', function () { letGo(); strum(b.dataset.hit === 'each' ? { stagger: 0.24 } : { stagger: 0.014 }); }); });
    return { set: set, strum: strum };
  }

  // ---- 一小節一小節照刷法彈（和弦譜、彈唱共用）；o＝{ bars, beat(), frets(i), show(i, on), say(字), count, loop }
  function strummer(el, o) {
    function say(a, b) { words.innerHTML = '<span>' + a + '</span>' + (b ? '<i>・</i><span>' + b + '</span>' : ''); }
    var go = $('[data-go]', el), words = $('p', el), timer = 0, at = 0, on = false, ready = true;
    function later(beats, fn) { timer = setTimeout(fn, beats * o.beat() * 1000); }
    function hit(i) { if (S.live()) S.frets(o.frets(at), { stagger: 0.014, vel: HITS[i][1], dur: 1.1 }); var next = HITS[i + 1]; later((next ? next[0] : BAR) - HITS[i][0], function () { if (next) { hit(i + 1); return; } at++; if (at >= o.bars) { at = 0; if (!o.loop) { stop(); return; } } bar(); }); }
    function bar() { ready = true; say('播放中', o.bpm() + ' BPM'); o.show(at, true); hit(0); }
    function count(n) { if (!n) { bar(); return; } say('預備拍 ' + n); S.click(n === BAR ? 'strong' : 'medium'); later(1, function () { count(n - 1); }); }
    function stop() { clearTimeout(timer); on = false; ready = true; goState(go, false); rest(); free(stop); o.show(at, false); }
    function rest() { say(at ? '從第 ' + (at + 1) + ' 小節播' : '從頭播', o.bpm() + ' BPM'); }
    function play() { hushOthers(); take(stop); on = true; goState(go, true); if (o.count) { ready = false; o.show(at, true); count(BAR); } else bar(); }
    function seek(i) { at = i; if (!on) { rest(); o.show(at, false); } else if (ready) { clearTimeout(timer); bar(); } else o.show(at, true); }
    go.addEventListener('click', function () { if (on) stop(); else play(); }); $('[data-zero]', el).addEventListener('click', function () { seek(0); }); rest();
    return { seek: seek, on: function () { return on; }, at: function () { return at; }, refresh: function () { if (!on) rest(); o.show(at, on); } };
  }
  var chart = null;   // 和弦譜現在的和弦與按法，彈唱也用同一份

  // ---- 首屏：試按法
  (function () {
    var box = $('[data-try]'); if (!box || !A) return; var odd = $$('[data-odd]', box), board = makeBoard($('[data-board]', box), mark);
    function mark(f) { odd.forEach(function (b) { press(b, b.dataset.odd === JSON.stringify(f).replace(/,/g, ', ')); }); }
    function load(b) { var f = JSON.parse(b.dataset.odd); board.set(f); mark(f); }
    odd.forEach(function (b) { b.addEventListener('click', function () { letGo(); load(b); board.strum({ stagger: 0.014 }); }); }); load(odd[0]);
  })();

  // ---- 和弦譜：換按法，那一格的名字跟著換；自己改過的有 ◆
  (function () {
    var box = $('[data-chart]'); if (!box || !A) return; var meta = JSON.parse(box.dataset.song), bars = $$('[data-bar]', box), title = $('.cd-r h3', box);
    var shape = bars.map(function (b) { return A.frets(b.textContent, meta).slice(); }), at = 0, board = makeBoard($('[data-board]', box), function (f) {
      shape = shape.map(function (x, i) { return i === at ? f : x; }); fit(bars[at], chordNames(f)[0] || '自訂'); bars[at].classList.add('own'); head(); changed();
    });
    function head() { title.textContent = '自訂「' + bars[at].textContent + '」的按法'; bars.forEach(function (b, i) { press(b, i === at); }); }
    function pick(i) { at = i; board.set(shape[i]); head(); }
    var player = strummer($('[data-chart-bar]', box), { bars: bars.length, beat: function () { return 60 / meta.bpm; }, bpm: function () { return meta.bpm; }, frets: function (i) { return shape[i]; }, show: function (i, on) { bars.forEach(function (b, k) { b.classList.toggle('now', on && k === i); }); if (on) pick(i); } });
    bars.forEach(function (b, i) { b.addEventListener('click', function () { if (player.on()) { player.seek(i); return; } letGo(); player.seek(i); pick(i); board.strum({ stagger: 0.014 }); }); });
    function changed() { document.dispatchEvent(new CustomEvent('cmchart')); }
    chart = function () { return bars.map(function (b, i) { return { name: b.textContent.trim(), frets: shape[i].slice() }; }); };
    $$('input', box).forEach(function (i) { i.addEventListener('input', changed); }); pick(0);
  })();
  function lyric(n) { var i = $$('[data-chart] input')[n]; return i ? i.value.trim() : ''; }
  window.CMOne = { fit: fit, time: time, strummer: strummer, $: $, $$: $$, press: press, pressed: pressed, goState: goState, wave: wave, take: take, free: free, hushOthers: hushOthers, calm: calm, chart: chart, lyric: lyric };
})();
