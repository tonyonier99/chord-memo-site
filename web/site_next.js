(function () {
  var O = window.CMOne, S = window.CMAudio, A = window.CMApp; if (!O || !S || !A) return;
  var $ = O.$, $$ = O.$$, press = O.press, pressed = O.pressed;

  // ---- 彈唱：大字譜。和弦、按法、歌詞用上面和弦譜那一張的（在那邊改了，這裡跟著變）
  (function () {
    var box = $('[data-along]'); if (!box || !O.chart) return;
    var sheet = $('.pa-sheet', box), cells = $$('[data-at]', box), rows = $$('.pa-row', box), speeds = $$('[data-speed]', box), now = $('.pa-now', box), next = $('.pa-next', box);
    var HALF = cells.length / 4, BARS = cells.length / 2, player;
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
    function show(at, on) {
      cells.forEach(function (c, i) { O.fit(c, chord(i).name); c.classList.toggle('now', on && i === at); }); $$('[data-lyric]', box).forEach(function (p) { p.textContent = O.lyric(+p.dataset.lyric); });
      var mine = chord(at), k = 1; while (k < cells.length && chord((at + k) % cells.length).name === mine.name) k++; var then = chord((at + k) % cells.length);
      $('b', now).textContent = mine.name; shape($('svg', now), mine.frets); $('b', next).textContent = then.name; shape($('svg', next), then.frets);
      var row = cells[at].closest('.pa-row'); rows.forEach(function (r) { r.classList.toggle('now', r === row); }); box.classList.toggle('on', on);
      if (on) sheet.scrollTo({ top: Math.max(0, row.offsetTop - sheet.clientHeight / 4), behavior: O.calm ? 'auto' : 'smooth' });
    }
    function bpm() { return Math.round(+box.dataset.bpm * speed()); }
    player = O.strummer($('[data-along-bar]', box), { bars: cells.length, loop: true, count: true, beat: function () { return 60 / bpm(); }, bpm: bpm, frets: function (i) { return chord(i).frets; }, show: show });
    cells.forEach(function (c, i) { c.addEventListener('click', function () { player.seek(i); }); });
    speeds.forEach(function (b) { b.addEventListener('click', function () { speeds.forEach(function (x) { press(x, x === b); }); player.refresh(); }); });
    document.addEventListener('cmchart', player.refresh); player.refresh();
  })();
})();
