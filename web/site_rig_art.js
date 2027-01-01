// 器材長相：座標、顏色照 App 的 RigGearViews／RigAcousticView／RigGlyphs／RigKnob／RigMini（全部向量）。只產生 SVG 字串，不碰畫面與聲音。
window.CMRigArt = (function () {
  var T = 2 * Math.PI, INK = '#1B1D22', WHITE = '#FFFFFF';
  function rgb(h) { return [1, 3, 5].map(function (i) { return parseInt(h.slice(i, i + 2), 16); }); }
  function mix(h, to, a) { var A = rgb(h), B = rgb(to); return '#' + A.map(function (v, i) { return Math.round(v + (B[i] - v) * a).toString(16).padStart(2, '0'); }).join(''); }
  function dark(h, a) { return mix(h, '#000000', a); }
  function inkOf(c) { var p = rgb(c); return p[0] * 0.299 + p[1] * 0.587 + p[2] * 0.114 > 150 ? INK : WHITE; }
  function pol(cx, cy, r, deg) { var a = (deg - 90) * Math.PI / 180; return [cx + r * Math.cos(a), cy + r * Math.sin(a)]; }
  function arc(cx, cy, r, a0, a1) { if (a1 - a0 < 0.5) return ''; var p = pol(cx, cy, r, a0), q = pol(cx, cy, r, a1); return 'M' + p[0].toFixed(1) + ' ' + p[1].toFixed(1) + 'A' + r + ' ' + r + ' 0 ' + (a1 - a0 > 180 ? 1 : 0) + ' 1 ' + q[0].toFixed(1) + ' ' + q[1].toFixed(1); }

  // 旋鈕：id＝第幾顆；text＝轉的時候顯示的數字
  function knob(i, x, y, r, v, name, text, ink, fs, gap, hot) {
    var deg = -135 + 270 * v, light = ink === WHITE, cap = light ? '#F2F2F0' : '#1D1F25', ring = r + 7, a = pol(x, y, r * 0.38, deg), b = pol(x, y, r - 5, deg);
    return '<g class="kn" data-knob="' + i + '" tabindex="0" role="slider" aria-label="' + name + '" aria-valuemin="0" aria-valuemax="100" aria-valuenow="' + Math.round(v * 100) + '" aria-valuetext="' + text + '">' +
      '<circle cx="' + x + '" cy="' + y + '" r="' + (ring + 9) + '" fill="transparent"/><path d="' + arc(x, y, ring, -135, 135) + '" fill="none" stroke="' + ink + '" stroke-opacity=".2" stroke-width="3" stroke-linecap="round"/>' +
      '<path d="' + arc(x, y, ring, -135, deg) + '" fill="none" stroke="' + ink + '" stroke-width="3" stroke-linecap="round"/><circle cx="' + x + '" cy="' + (y + 2.5) + '" r="' + r + '" fill="#000" opacity=".22"/>' +
      '<circle cx="' + x + '" cy="' + y + '" r="' + r + '" fill="' + (light ? dark(cap, 0.14) : cap) + '"/><circle cx="' + x + '" cy="' + y + '" r="' + (r - 3.2) + '" fill="' + cap + '"/>' +
      '<path d="M' + a[0].toFixed(1) + ' ' + a[1].toFixed(1) + 'L' + b[0].toFixed(1) + ' ' + b[1].toFixed(1) + '" stroke="' + (light ? '#1D1F25' : WHITE) + '" stroke-width="3.2" stroke-linecap="round"/>' +
      '<text x="' + x + '" y="' + (y + ring + gap) + '" text-anchor="middle" font-size="' + fs + '" font-weight="600" fill="' + ink + '">' + (hot ? text : name) + '</text></g>';
  }
  function glyph(g, x, y, w, h, ink, sw) {
    var out = '';
    function P(d, o, s) { out += '<path d="' + d + '" fill="none" stroke="' + ink + '" stroke-opacity="' + (o || 1) + '" stroke-width="' + sw * (s || 1) + '" stroke-linecap="round" stroke-linejoin="round"/>'; }
    function pt(a, b) { return (x + w * a).toFixed(1) + ' ' + (y + h * b).toFixed(1); }
    function wave(f, o, s, n, from, to) { var d = ''; n = n || 120; from = from || 0; to = to === undefined ? 1 : to; for (var k = 0; k <= n; k++) { var t = k / n; d += (k ? 'L' : 'M') + pt(from + (to - from) * t, 0.5 - f(t) / 2); } P(d, o, s); }
    function line(o, a, b, s) { P('M' + pt(a[0], a[1]) + 'L' + pt(b[0], b[1]), o, s); }
    function clip(v) { return Math.max(-1, Math.min(1, v)); }
    function taps(list, span) { list.forEach(function (o, k) { var t = (k + 0.5) / list.length, r = span(k); line(o, [t, r[0]], [t, r[1]], 1.4); }); }
    function peaks(at, strong) { at.forEach(function (c, k) { wave(function (t) { return 1.9 / (1 + Math.pow((t - c) * 13, 2)) - 0.95; }, k === strong ? 1 : 0.32, 1, 160); }); }
    var sin = Math.sin, all = {
      overdrive: function () { wave(function (t) { return sin(t * T * 2.5); }, 0.28); wave(function (t) { return Math.tanh(sin(t * T * 2.5) * 1.9) * 0.72; }); },
      distortion: function () { wave(function (t) { return sin(t * T * 2.5); }, 0.28); wave(function (t) { return clip(sin(t * T * 2.5) * 4) * 0.68; }, 1, 1, 240); },
      fuzz: function () { wave(function (t) { return (clip(sin(t * T * 2.5) * 7) * 0.62 + sin(t * T * 27) * 0.2) * 1.1; }, 1, 0.85, 300); },
      chorus: function () { [-0.7, 0, 0.7].forEach(function (p) { wave(function (t) { return sin(t * T * 2 + p) * 0.9; }, p ? 0.32 : 1); }); },
      phaser: function () { wave(function (t) { return sin(t * T * (1 + 2.6 * t)); }, 1, 1, 200); },
      tremolo: function () { wave(function (t) { return sin(t * T * 14) * (0.18 + 0.82 * Math.pow(sin(t * T * 1.5 - Math.PI / 2), 2)); }, 1, 0.75, 420); },
      octave: function () { wave(function (t) { return sin(t * T * 4) * 0.5; }, 0.32); wave(function (t) { return sin(t * T * 2); }); },
      gate: function () { line(0.32, [0, 0.5], [0.3, 0.5]); wave(function (t) { return sin(t * T * 4); }, 1, 1, 120, 0.3, 0.7); line(0.32, [0.7, 0.5], [1, 0.5]); },
      comp: function () { [0.5, 0.95, 0.35, 1, 0.6, 0.42, 0.9, 0.5].forEach(function (v, k) { var t = (k + 0.5) / 8, s = (0.42 + v * 0.16) / 2; line(0.28, [t, 0.5 - v / 2], [t, 0.5 + v / 2], 1.5); line(1, [t, 0.5 - s], [t, 0.5 + s], 1.5); }); },
      delay: function () { for (var k = 0; k < 6; k++) { var t = (k + 0.5) / 6, v = (1 - k * 0.155) / 2; line(1 - k * 0.15, [t, 0.5 - v], [t, 0.5 + v], 1.7); } },
      reverb: function () { for (var k = 0; k < 5; k++) P(arc(x + w / 2, y + h, (h * 0.1 + k * h * 0.17) * 1.28, -80, 80), 1 - k * 0.17); },
      eq: function () { [0.3, 0.62, 0.45, 0.8].forEach(function (v, k) { var t = (k + 0.5) / 4; line(0.28, [t, 0], [t, 1]); out += '<circle cx="' + (x + w * t) + '" cy="' + (y + h * (1 - v)) + '" r="' + sw * 1.7 + '" fill="' + ink + '"/>'; }); },
      boost: function () { wave(function (t) { return sin(t * T * 5) * (0.15 + 0.85 * t); }, 1, 1, 200); }, wah: function () { peaks([0.28, 0.5, 0.72], 1); }, envelope: function () { peaks([0.2, 0.45, 0.75], 2); },
      vibrato: function () { wave(function (t) { return sin(t * T * 5 + 1.6 * sin(t * T * 1.5)) * 0.8; }, 1, 1, 240); }, flanger: function () { wave(function (t) { return Math.abs(sin(Math.pow(t, 0.7) * T * 3)) * 1.7 - 0.85; }, 1, 1, 260); },
      vibe: function () { wave(function (t) { return sin(t * T * 1.5) * 0.7 + sin(t * T * 6) * 0.25; }, 1, 1, 200); },
      rotary: function () { [-60, 120].forEach(function (a) { P(arc(x + w / 2, y + h / 2, h * 0.46, a, a + 120)); }); line(0.45, [0.39, 0.5], [0.61, 0.5], 1.4); },
      pingPong: function () { taps([0.9, 0.75, 0.6, 0.48, 0.38, 0.3], function (k) { return k % 2 ? [0.55, 1] : [0, 0.45]; }); },
      dual: function () { taps([1, 0.75, 0.5, 0.3], function () { return [0.02, 0.44]; }); taps([1, 0.8, 0.62, 0.46, 0.34, 0.24], function () { return [0.56, 0.98]; }); },
      multiHead: function () { taps([1, 1, 1, 1, 0.45, 0.45, 0.45, 0.45], function (k) { return k < 4 ? [0.06, 0.94] : [0.22, 0.78]; }); },
      reverse: function () { taps([0.25, 0.4, 0.55, 0.7, 0.85, 1], function (k) { return [0.5 - (k + 1) / 12, 0.5 + (k + 1) / 12]; }); },
      lofi: function () { wave(function (t) { return Math.round(sin((Math.floor(t * 18) + 0.5) / 18 * T * 2) * 4) / 4.4; }, 1, 1, 400); },
      gated: function () { taps([1, 1, 1, 1, 0.14, 0.14], function (k) { return k < 4 ? [0.08, 0.92] : [0.46, 0.54]; }); }, bloom: function () { wave(function (t) { return sin(t * T * 12) * sin(Math.pow(t, 1.4) * Math.PI); }, 1, 0.8, 300); },
      shimmer: function () { for (var k = 0; k < 4; k++) { var low = 0.95 - k * 0.26, a = 0.08 + k * 0.21; line(1 - k * 0.16, [a, low], [a + 0.2, low - 0.2]); } }
    };
    if (all[g]) all[g](); return out;
  }
  function shell(c, w, h, r, depth, shade) { return '<rect y="' + depth + '" width="' + w + '" height="' + h + '" rx="' + r + '" fill="' + dark(c, shade) + '"/><rect width="' + w + '" height="' + h + '" rx="' + r + '" fill="' + c + '"/><rect x="1" y="1" width="' + (w - 2) + '" height="' + (h - 2) + '" rx="' + (r - 1) + '" fill="none" stroke="#fff" stroke-opacity=".18" stroke-width="2"/>'; }
  function title(t, x, y, size, ink) { return '<text class="wide" x="' + x + '" y="' + (y + size * 0.36) + '" text-anchor="middle" font-size="' + size + '" font-weight="800" fill="' + ink + '">' + t + '</text>'; }
  var ROWS = { 1: [[[[0], 71]], 42], 2: [[[[-62, 62], 76]], 36], 3: [[[[-85, 0, 85], 74]], 29], 4: [[[[-62, 62], 58], [[-62, 62], 156]], 28], 5: [[[[-85, 0, 85], 56], [[-44, 44], 152]], 25], 6: [[[[-85, 0, 85], 56], [[-85, 0, 85], 152]], 25] };
  // 踏板 269×436
  function pedal(m, u, text, hot) {
    var c = m.c, ink = inkOf(c), rows = ROWS[m.k.length], two = m.k.length > 3, i = 0, ks = '', CX = 134.5, n = m.name.length;
    rows[0].forEach(function (r) { r[0].forEach(function (x) { ks += knob(i, CX + x, r[1], rows[1], u.knobs[i], m.k[i][0], text(i), ink, 13.5, 18, hot === i); i++; }); });
    return shell(c, 269, 428, 30, 8, 0.34) + '<g opacity="' + (u.on ? 1 : 0.55) + '">' + ks + '</g>' + title(m.name, CX, two ? 238 : 172, n > 13 ? 19 : n > 11 ? 22 : 25, ink) +
      '<g opacity="' + (u.on ? 1 : 0.4) + '">' + glyph(m.g, CX - 84, (two ? 278 : 236) - (two ? 15 : 30), 168, two ? 30 : 60, ink, 4) + '</g>' +
      (u.on ? '<circle cx="134.5" cy="312" r="11" fill="#3BE873" opacity=".25"/>' : '') + '<circle cx="134.5" cy="312" r="5" fill="' + (u.on ? '#3BE873' : '#000') + '" opacity="' + (u.on ? 1 : 0.35) + '"/>' +
      '<g class="ft" data-foot tabindex="0" role="switch" aria-checked="' + u.on + '" aria-label="' + m.name + '"><circle cx="134.5" cy="372" r="46" fill="transparent"/><circle cx="134.5" cy="375" r="35" fill="#000" opacity=".25"/><circle cx="134.5" cy="372" r="35" fill="#B9BDC5"/><circle cx="134.5" cy="372" r="29" fill="#DFE2E7"/><circle cx="134.5" cy="372" r="20" fill="#F4F5F7"/></g>';
  }
  function speaker(x, y, r) { return '<circle cx="' + x + '" cy="' + y + '" r="' + r + '" fill="#000" opacity=".22"/><circle cx="' + x + '" cy="' + y + '" r="' + r + '" fill="none" stroke="#fff" stroke-opacity=".16" stroke-width="2.5"/><circle cx="' + x + '" cy="' + y + '" r="' + r * 0.74 + '" fill="none" stroke="#fff" stroke-opacity=".08" stroke-width="2"/><circle cx="' + x + '" cy="' + y + '" r="' + r * 0.3 + '" fill="#fff" fill-opacity=".13"/>'; }
  function micTrack(single) { var from = single ? 180.5 : 266.5; return { from: from, to: from - (single ? 80 : 76), near: 62, far: 136, min: 2, max: 30 }; }
  function micPlace(p) { return p < 0.28 ? 'Center' : p < 0.68 ? 'Cap Edge' : 'Cone'; }
  // 木吉他 361×437：琴身（琴頸往左多畫 300）、可以拖的麥克風、下面一塊面板（照 RigAcousticView）
  var WOOD = '#D8A05C', EDGE = '#7A4A22', BOARD = '#3B2619', BODY = 'M78 124C72 72 92 32 136 34C166 36 176 54 200 50C232 44 246 12 294 14C340 18 356 68 356 124C356 180 340 230 294 234C246 236 232 204 200 198C176 194 166 212 136 214C92 216 72 176 78 124Z', MIC = { from: 262, to: 62, near: 76, far: 164, min: 5, max: 60 };
  function guitar(lead) {
    var out = '<path d="' + BODY + '" transform="translate(0 7)" fill="' + dark(WOOD, 0.4) + '"/><path d="' + BODY + '" fill="' + WOOD + '" stroke="' + EDGE + '" stroke-width="5"/><path d="' + BODY + '" fill="none" stroke="#F3DDB4" stroke-opacity=".8" stroke-width="1.6"/><rect x="' + -lead + '" y="97" width="' + (lead + 130) + '" height="54" fill="' + BOARD + '"/>', i;
    [-298, -247, -197, -150, -106, -65, -27, 8, 40, 68, 94, 118].forEach(function (x) { if (x > -lead) out += '<path d="M' + x + ' 97V151" stroke="#C9CDD4" stroke-width="2.4"/>'; });
    [[-222, 124], [-173.5, 124], [-85.5, 124], [-9.5, 124], [81, 112], [81, 136]].forEach(function (d) { if (d[0] > -lead) out += '<circle cx="' + d[0] + '" cy="' + d[1] + '" r="4.5" fill="#EFE8DA"/>'; });
    out += '<circle cx="172" cy="124" r="46" fill="' + EDGE + '"/><circle cx="172" cy="124" r="42" fill="#E9CB93"/><circle cx="172" cy="124" r="37" fill="#2A1A10"/><rect x="250" y="78" width="30" height="92" rx="4" fill="' + BOARD + '"/><path d="M262 98V150" stroke="#F3EEE2" stroke-width="4" stroke-linecap="round"/>';
    for (i = 0; i < 6; i++) out += '<path d="M' + -lead + ' ' + (104 + i * 8) + 'H262" stroke="#F6EBD6" stroke-width="' + (2.4 - i * 0.25) + '"/>'; return out;
  }
  function micHead(x, y, hot, stick) { return '<circle cx="' + x + '" cy="' + y + '" r="42" fill="transparent"/><circle cx="' + x + '" cy="' + y + '" r="34" fill="' + (hot ? '#007AFF' : '#fff') + '" fill-opacity="' + (hot ? 0.28 : 0.12) + '"/><g transform="translate(' + x + ' ' + y + ') rotate(-42)"><rect x="-10" y="16" width="20" height="62" rx="7" fill="' + stick + '"/><rect x="-3" y="30" width="6" height="14" rx="3" fill="#fff" fill-opacity=".25"/><rect x="-15" y="-15" width="30" height="33" rx="13" fill="#DDE1E7"/><path d="M-11 -5H11M-11 3H11M-11 11H11" stroke="#8E95A1" stroke-width="2.4" stroke-linecap="round"/></g>'; }
  function toggle(x, y, m, on) { return '<g class="ft" data-foot tabindex="0" role="switch" aria-checked="' + on + '" aria-label="' + m.name + '"><rect x="' + (x - 35) + '" y="' + (y - 22) + '" width="70" height="44" fill="transparent"/><rect x="' + (x - 22.5) + '" y="' + (y - 12) + '" width="45" height="24" rx="12" fill="' + (on ? '#34C759' : '#8A8F98') + '"/><circle cx="' + (x + (on ? 10.5 : -10.5)) + '" cy="' + y + '" r="10" fill="#fff"/></g>'; }
  function acoustic(m, u, text, hot, cab) {
    var said = (cab.mic < 0.2 ? 'Bridge' : cab.mic < 0.67 ? 'Sound Hole' : '12th Fret') + '　' + Math.round(cab.dist) + ' cm', x = MIC.from + (MIC.to - MIC.from) * cab.mic, y = MIC.near + (MIC.far - MIC.near) * (cab.dist - MIC.min) / (MIC.max - MIC.min);
    return '<g opacity="' + (u.on ? 1 : 0.5) + '">' + guitar(300) + '<g class="mc" data-mic tabindex="0" role="slider" aria-label="麥克風" aria-valuenow="' + Math.round(cab.mic * 100) + '" aria-valuetext="' + said + '">' + micHead(x.toFixed(1), y.toFixed(1), hot === 'mic', m.id === 'ribbon' ? '#C9CDD4' : '#2B2D33') + '</g>' +
      '<rect x="0" y="6" width="' + (said.length * 7.2 + 26) + '" height="28" rx="14" fill="#000" fill-opacity=".5"/><text x="12" y="24.6" font-size="13" font-weight="600" fill="#fff">' + said + '</text></g>' +
      '<g transform="translate(0 262)">' + shell('#3A2C24', 361, 168, 20, 7, 0.4) + '<rect x="12" y="12" width="337" height="144" rx="11" fill="#EFE3CC"/><text class="wide" x="28" y="43" font-size="19" font-weight="800" fill="' + INK + '">' + m.name + '</text>' + toggle(314.5, 36, m, u.on) +
      '<g opacity="' + (u.on ? 1 : 0.55) + '">' + [0, 1, 2, 3].map(function (k) { return knob(k, 57 + k * 82.4, 94, 23, u.knobs[k], m.k[k][0], text(k), INK, 12.5, 16, hot === k); }).join('') + '</g></g>';
  }
  // 音箱頭 361×237，箱體接在 241 底下（205 高）
  function amp(m, u, text, hot, cab) {
    var ink = inkOf(m.p), cloth = mix(m.c, '#14161B', 0.62), one = cab.name[0] === '1', t = micTrack(one), i, lines = '', H = 172, mx = t.from + (t.to - t.from) * cab.mic, my = t.near + (t.far - t.near) * (cab.dist - t.min) / (t.max - t.min), id = 'rg-' + m.id;
    function K(k, x, y, r, fs) { return knob(k, x, y, r, u.knobs[k], m.k[k][0], text(k), ink, fs, 16, hot === k); }
    for (i = -22; i < 34; i++) lines += '<path d="M' + (13 + i * 17 - H) + ' 185L' + (13 + i * 17) + ' 13" stroke="#fff" stroke-opacity=".07" stroke-width="2"/>';
    for (i = 0; i < 6; i++) { var x = 180.5 + H / 2 + (i - 2.5) * 17; lines += '<path d="M' + (x - H) + ' 185L' + x + ' 13" stroke="#BFD9FF" stroke-opacity=".34" stroke-width="3"/>'; }
    var said = micPlace(cab.mic) + '　' + Math.round(cab.dist) + ' cm';
    return shell(m.c, 361, 230, 20, 7, 0.4) + '<rect x="13" y="13" width="335" height="204" rx="11" fill="' + m.p + '"/><g opacity="' + (u.on ? 1 : 0.55) + '">' + K(0, 71, 63, 31, 13) + K(1, 290, 63, 31, 13) + [0, 1, 2, 3].map(function (k) { return K(k + 2, 57 + k * 82.4, 158, 22, 12.5); }).join('') + '</g>' +
      title(m.name, 180.5, 53, m.name.length > 8 ? 18 : 22, ink) + '<g class="ft" data-foot tabindex="0" role="switch" aria-checked="' + u.on + '" aria-label="' + m.name + '"><rect x="145" y="70" width="70" height="44" fill="transparent"/><rect x="158" y="80" width="45" height="24" rx="12" fill="' + (u.on ? '#34C759' : '#8A8F98') + '"/><circle cx="' + (u.on ? 191 : 170) + '" cy="92" r="10" fill="#fff"/></g>' +
      '<g transform="translate(0 241)">' + shell(m.c, 361, 198, 20, 7, 0.4) + '<clipPath id="' + id + '"><rect x="13" y="13" width="335" height="172" rx="10"/></clipPath><g clip-path="url(#' + id + ')"><rect x="13" y="13" width="335" height="172" fill="' + cloth + '"/>' + (one ? speaker(180.5, 99, 80) : speaker(94.5, 99, 76) + speaker(266.5, 99, 76)) + lines +
      '<g class="mc" data-mic tabindex="0" role="slider" aria-label="麥克風" aria-valuenow="' + Math.round(cab.mic * 100) + '" aria-valuetext="' + said + '"><circle cx="' + mx + '" cy="' + my + '" r="42" fill="transparent"/><circle cx="' + mx + '" cy="' + my + '" r="34" fill="' + (hot === 'mic' ? '#007AFF' : '#fff') + '" fill-opacity="' + (hot === 'mic' ? 0.28 : 0.12) + '"/><g transform="translate(' + mx + ' ' + my + ') rotate(-42)"><rect x="-10" y="16" width="20" height="62" rx="7" fill="#2B2D33"/><rect x="-3" y="30" width="6" height="14" rx="3" fill="#fff" fill-opacity=".25"/><rect x="-15" y="-15" width="30" height="33" rx="13" fill="#DDE1E7"/><path d="M-11 -5H11M-11 3H11M-11 11H11" stroke="#8E95A1" stroke-width="2.4" stroke-linecap="round"/></g></g></g>' +
      '<rect x="23" y="23" width="' + (said.length * 7.2 + 26) + '" height="28" rx="14" fill="#000" fill-opacity=".5"/><text x="35" y="41.6" font-size="13" font-weight="600" fill="#fff">' + said + '</text>' +
      '<g class="ft" data-cab tabindex="0" role="button" aria-label="箱體 ' + cab.name + '"><rect x="17" y="139" width="86" height="44" fill="transparent"/><rect x="23" y="147" width="74" height="28" rx="14" fill="#000" fill-opacity=".45"/><text x="36" y="165.8" font-size="13.5" font-weight="600" fill="#fff">' + cab.name + '</text><path d="M79 158l4-4 4 4M79 164l4 4 4-4" fill="none" stroke="#fff" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"/></g></g>';
  }
  var DOTS = { 1: [[16, 10.5, 4.6]], 2: [[10, 10, 3.1], [22, 10, 3.1]], 3: [[8, 9.5, 3.1], [16, 9.5, 3.1], [24, 9.5, 3.1]], 4: [[10, 7.5, 3.1], [22, 7.5, 3.1], [10, 16, 3.1], [22, 16, 3.1]], 5: [[8, 7.5, 2.6], [16, 7.5, 2.6], [24, 7.5, 2.6], [11.5, 15.5, 2.6], [20.5, 15.5, 2.6]], 6: [[8, 7.5, 2.6], [16, 7.5, 2.6], [24, 7.5, 2.6], [8, 15.5, 2.6], [16, 15.5, 2.6], [24, 15.5, 2.6]] };
  // 小圖：音箱 54×48、踏板 32×48
  var MICS = { dynamic: '<rect x="10" y="16" width="10" height="26" rx="4" fill="#3A3D45"/><rect x="6" y="1" width="18" height="18" rx="9" fill="#A9AFBA"/><path d="M10 7H20M10 12H20" stroke="#5B606B" stroke-width="1.6"/>',
    ribbon: '<rect x="11" y="31" width="8" height="11" rx="3" fill="#4B505B"/><rect x="6" y="1" width="18" height="30" rx="8" fill="#8D94A1"/><path d="M10 8H20M10 13H20M10 18H20M10 23H20" stroke="#4B505B" stroke-width="1.6"/>',
    condenser: '<rect x="7" y="21" width="16" height="21" rx="4" fill="#33363E"/><rect x="7" y="1" width="16" height="20" rx="7" fill="#C9CDD4"/><path d="M10 7H20M10 12H20" stroke="#7D8490" stroke-width="1.6"/>' };
  function miniMic(m, h) { return '<svg width="' + (h * 30 / 44).toFixed(1) + '" height="' + h + '" viewBox="0 0 30 44" aria-hidden="true">' + MICS[m.id] + '</svg>'; }
  function miniGuitar(on, h) { return '<svg width="' + h * 1.125 + '" height="' + h + '" viewBox="0 0 54 48" aria-hidden="true"><g transform="translate(-6 0) scale(.166 .193)">' + (on ? guitar(0) : '<path d="' + BODY + '" fill="#D3D4DA"/><rect x="30" y="97" width="100" height="54" fill="#D3D4DA"/><circle cx="172" cy="124" r="40" fill="#A3A5AE" opacity=".5"/>') + '</g></svg>'; }
  function mini(m, on, h) {
    var off = '#D3D4DA', gray = '#A3A5AE', c = on ? m.c : off, box = ' stroke="#fff" stroke-opacity=".2"';
    if (m.p) return '<svg width="' + h * 1.125 + '" height="' + h + '" viewBox="0 0 54 48" aria-hidden="true"><rect x=".5" y=".5" width="53" height="16.5" rx="4" fill="' + c + '"' + box + '/><rect x="4" y="3.5" width="46" height="10" rx="2" fill="' + (on ? m.p : gray) + '" opacity="' + (on ? 1 : 0.35) + '"/>' + (on ? [10, 18.5, 27, 35.5, 44].map(function (x) { return '<circle cx="' + x + '" cy="8.5" r="2.4" fill="' + inkOf(m.p) + '"/>'; }).join('') : '') +
      '<rect x=".5" y="18.5" width="53" height="29" rx="4" fill="' + c + '"' + box + '/><rect x="4" y="22" width="46" height="22.5" rx="2.5" fill="' + (on ? mix(m.c, '#14161B', 0.62) : gray) + '" opacity="' + (on ? 1 : 0.35) + '"/>' + (on ? '<g stroke="#BFD9FF" stroke-opacity=".5" stroke-width="1.5">' + [0, 1, 2, 3, 4, 5].map(function (i) { return '<path d="M' + (11 + i * 5) + ' 44L' + (27 + i * 4.6) + ' 22.5"/>'; }).join('') + '</g>' : '') + '</svg>';
    var ink = on ? inkOf(m.c) : gray, two = m.k.length > 3, gh = two ? 7 : 10;
    return '<svg width="' + h / 1.5 + '" height="' + h + '" viewBox="0 0 32 48" aria-hidden="true"><rect x=".5" y=".5" width="31" height="47" rx="6" fill="' + c + '"' + box + '/><g fill="' + ink + '">' + DOTS[m.k.length].map(function (p) { return '<circle cx="' + p[0] + '" cy="' + p[1] + '" r="' + p[2] + '"/>'; }).join('') + '</g>' +
      glyph(m.g, 5.5, (two ? 27 : 25) - gh / 2, 21, gh, ink, 2) + '<circle cx="16" cy="39" r="5" fill="' + (on ? '#F1F2F4' : gray) + '" opacity="' + (on ? 1 : 0.5) + '"/></svg>';
  }
  return { pedal: pedal, amp: amp, acoustic: acoustic, mini: mini, miniMic: miniMic, miniGuitar: miniGuitar, micTrack: micTrack, ACOUSTIC_MIC: MIC, PEDAL: [269, 436], AMP: [361, 446], GUITAR: [361, 437] };
})();
