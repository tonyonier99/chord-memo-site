(function () {
  var O = window.CMOne, S = window.CMAudio, A = window.CMApp; if (!O || !S || !A) return;
  var $ = O.$, $$ = O.$$, press = O.press, pressed = O.pressed, PAD = 0.25;

  // ---- 伴奏：同一段和弦，吉他一條、四種伴奏各一條，一起循環；按「伴奏」只是把那一條開大
  (function () {
    var box = $('[data-backing]'); if (!box) return;
    var LOOP = +box.dataset.loop, hits = JSON.parse(box.dataset.hits), go = $('[data-bk-go]', box), band = $('[data-bk-band]', box), bars = $$('.bk-bars li', box), styles = $$('[data-style]', box);
    var gtr = $('.bk-gtr canvas', box), cv = $('canvas', band), say = $('.oc-say', box), BAND = 1, FADE = 0.03, bufs = {}, nodes = null, began = 0, token = 0, waiting = false, raf = 0;
    function style() { return styles.filter(pressed)[0]; }
    function part() { return nodes ? ((S.now() - began) % LOOP) / LOOP : 0; }
    function ticks(p) {   // 鼓打在哪裡：大鼓短、小鼓長，跟 App 的伴奏那一列同樣畫法
      var w = cv.clientWidth, h = cv.clientHeight, d = Math.min(2, devicePixelRatio || 1), g = cv.getContext('2d'); if (!w) return;
      if (cv.width !== Math.round(w * d) || cv.height !== Math.round(h * d)) { cv.width = Math.round(w * d); cv.height = Math.round(h * d); }
      g.setTransform(d, 0, 0, d, 0, 0); g.clearRect(0, 0, w, h); g.fillStyle = '#E3F0FF'; g.beginPath(); if (g.roundRect) g.roundRect(0, 0, w, h, 9); else g.rect(0, 0, w, h); g.fill();
      hits[style().dataset.style].forEach(function (x) { var tall = x[1] ? 0.34 : 0.62, px = Math.min(w - 2, x[0] * w); g.fillStyle = p > 0 && x[0] <= p ? '#007AFF' : '#8CC2FF'; g.fillRect(px, h * 0.86 - h * tall, 2, h * tall); });
    }
    function draw() { var p = part(); O.wave(gtr, p, true); ticks(p); var at = nodes ? Math.floor(p * bars.length) : -1; bars.forEach(function (b, i) { b.classList.toggle('now', i === at); }); }
    function words() {
      var on = pressed(band); $('strong', say).textContent = waiting ? '載入中…' : on ? '吉他＋' + style().textContent + '伴奏' : '只有一把吉他';
      $('span', say).textContent = on ? '換一種打法聽聽看' : '按下面那一列，加入伴奏'; O.goState(go, !!nodes || waiting);
    }
    function level() { if (nodes) nodes.band.g.gain.setTargetAtTime(pressed(band) ? BAND : 0, S.now(), FADE); }
    function voice(buf, vol, at) { var g = S.gain(vol), s = S.play(buf, PAD + at, g); s.loop = true; s.loopStart = PAD; s.loopEnd = PAD + LOOP; return { g: g, s: s }; }
    function end(v) { v.g.gain.setTargetAtTime(0, S.now(), 0.02); try { v.s.stop(S.now() + 0.12); } catch (e) { v.s = null; } }
    function tick() { draw(); if (nodes) raf = requestAnimationFrame(tick); }
    function stop() { token++; waiting = false; cancelAnimationFrame(raf); if (nodes) { end(nodes.gtr); end(nodes.band); } nodes = null; O.free(stop); draw(); words(); }
    function load(k) { return S.load('assets/home/next/' + k + '.m4a').then(function (b) { bufs[k] = b; return b; }); }
    function fail(mine) { return function () { if (mine !== token) return; stop(); $('strong', say).textContent = '聲音沒載到，再按一次試試'; }; }
    function start() {
      if (nodes || waiting) { level(); return; } O.hushOthers(); O.take(stop); var mine = ++token, k = style().dataset.style; waiting = true; words();
      Promise.all([load('guitar'), load(k)]).then(function (b) {
        if (mine !== token) return; waiting = false; if (!S.live()) { stop(); return; }
        nodes = { gtr: voice(b[0], 1, 0), band: voice(b[1], pressed(band) ? BAND : 0, 0) }; began = S.now() + 0.02; words(); tick(); if (style().dataset.style !== k) swap();
      }).catch(fail(mine));
    }
    function swap() {   // 換打法：從同一個位置接下去，不從頭
      var mine = token, k = style().dataset.style; load(k).then(function (b) {
        if (mine !== token || !nodes || style().dataset.style !== k) return; var old = nodes.band, at = (S.now() + 0.02 - began) % LOOP; nodes = { gtr: nodes.gtr, band: voice(b, pressed(band) ? BAND : 0, Math.max(0, at)) }; end(old);
      }).catch(fail(mine));
    }
    go.addEventListener('click', function () { if (nodes || waiting) stop(); else start(); });
    band.addEventListener('click', function () { press(band, !pressed(band)); if (pressed(band)) start(); level(); draw(); words(); });
    styles.forEach(function (b) { b.addEventListener('click', function () { var fresh = b !== style(); styles.forEach(function (x) { press(x, x === b); }); press(band, true); if (nodes) { if (fresh) swap(); level(); } else start(); draw(); words(); }); });
    addEventListener('resize', draw); draw(); words();
  })();

  // ---- 彈唱：大字譜。和弦、按法、歌詞用上面和弦譜那一張的（在那邊改了，這裡跟著變）
  (function () {
    var box = $('[data-along]'); if (!box || !O.chart) return;
    var go = $('[data-pa-go]', box), sheet = $('.pa-sheet', box), cells = $$('[data-at]', box), rows = $$('.pa-row', box), speeds = $$('[data-speed]', box), now = $('.pa-now', box), next = $('.pa-next', box);
    var HALF = cells.length / 4, BARS = cells.length / 2, HITS = [[0, 84], [1.5, 58], [2, 72], [3, 60]], at = 0, timer = 0, on = false;
    function source(i) { return i < BARS ? i : (i - BARS + HALF) % BARS; }   // 副歌＝同一份和弦從第五小節開始
    function chord(i) { return O.chart()[source(i)]; }
    function speed() { return +speeds.filter(pressed)[0].dataset.speed / 100; }
    function shape(svg, f) {
      var up = f.filter(function (x) { return x > 0; }), hi = Math.max.apply(null, up.concat([1])), base = hi <= 4 ? 1 : Math.min.apply(null, up), X = 24, Y = 26, W = 16, H = 24, out = '';
      for (var s = 0; s < 6; s++) out += '<line x1="' + (X + s * W) + '" x2="' + (X + s * W) + '" y1="' + Y + '" y2="' + (Y + 4 * H) + '"/>';
      for (var n = 0; n < 5; n++) out += '<line' + (n === 0 && base === 1 ? ' class="nut"' : '') + ' x1="' + X + '" x2="' + (X + 5 * W) + '" y1="' + (Y + n * H) + '" y2="' + (Y + n * H) + '"/>';
      f.forEach(function (x, s) { var cx = X + s * W; if (x > 0) out += '<circle class="dot" cx="' + cx + '" cy="' + (Y + (x - base + 0.5) * H) + '" r="6.4"/>'; else if (x === 0) out += '<circle class="top" cx="' + cx + '" cy="14" r="5"/>'; else out += '<path class="top" d="M' + (cx - 4.5) + ' 9.5l9 9m0-9l-9 9"/>'; });
      if (base > 1) out += '<text x="17" y="' + (Y + 16) + '">' + base + '</text>'; svg.innerHTML = out;
    }
    function show() {
      cells.forEach(function (c, i) { c.textContent = chord(i).name; c.classList.toggle('now', on && i === at); }); $$('[data-lyric]', box).forEach(function (p) { p.textContent = O.lyric(+p.dataset.lyric); });
      var mine = chord(at), k = 1; while (k < cells.length && chord((at + k) % cells.length).name === mine.name) k++; var then = chord((at + k) % cells.length);
      $('b', now).textContent = mine.name; shape($('svg', now), mine.frets); $('b', next).textContent = then.name; shape($('svg', next), then.frets);
      var row = cells[at].closest('.pa-row'); rows.forEach(function (r) { r.classList.toggle('now', r === row); }); box.classList.toggle('on', on);
      if (on) sheet.scrollTo({ top: Math.max(0, row.offsetTop - sheet.clientHeight / 3), behavior: O.calm ? 'auto' : 'smooth' });
    }
    function stop() { clearTimeout(timer); on = false; O.goState(go, false); O.free(stop); show(); }
    function bar() {
      var beat = 60 / +box.dataset.bpm / speed(), f = chord(at).frets; show();
      (function hit(i) { if (!on) return; if (S.live()) S.frets(f, { stagger: 0.014, vel: HITS[i][1], dur: 1.1 }); var to = i + 1 < HITS.length ? HITS[i + 1][0] : 4; timer = setTimeout(function () { if (i + 1 < HITS.length) hit(i + 1); else { at = (at + 1) % cells.length; bar(); } }, (to - HITS[i][0]) * beat * 1000); })(0);
    }
    function play() { O.hushOthers(); O.take(stop); clearTimeout(timer); on = true; O.goState(go, true); bar(); }
    go.addEventListener('click', function () { if (on) stop(); else play(); });
    cells.forEach(function (c, i) { c.addEventListener('click', function () { at = i; if (on) { clearTimeout(timer); bar(); } else show(); }); });
    speeds.forEach(function (b) { b.addEventListener('click', function () { speeds.forEach(function (x) { press(x, x === b); }); }); });
    document.addEventListener('cmchart', show); show();
  })();
})();
