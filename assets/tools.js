// Free in-browser collage maker and seamless carousel splitter. Images are drawn on a canvas and never leave the device.
(function () {
  function data(root) { var s = root.querySelector('.tool-data'); return s ? JSON.parse(s.textContent) : {}; }
  function loadImages(files, max) {
    return Promise.all(Array.prototype.slice.call(files, 0, max).map(function (f) {
      return new Promise(function (res) {
        var img = new Image();
        img.onload = function () { res(img); };
        img.onerror = function () { res(null); };
        img.src = URL.createObjectURL(f);
      });
    })).then(function (a) { return a.filter(Boolean); });
  }
  function save(canvas, name, type, q) {
    canvas.toBlob(function (b) {
      var a = document.createElement('a');
      a.href = URL.createObjectURL(b); a.download = name; document.body.appendChild(a); a.click();
      setTimeout(function () { URL.revokeObjectURL(a.href); a.remove(); }, 1500);
    }, type, q);
  }
  function rrect(ctx, x, y, w, h, r) {
    r = Math.max(0, Math.min(r, w / 2, h / 2));
    ctx.beginPath(); ctx.moveTo(x + r, y); ctx.arcTo(x + w, y, x + w, y + h, r); ctx.arcTo(x + w, y + h, x, y + h, r);
    ctx.arcTo(x, y + h, x, y, r); ctx.arcTo(x, y, x + w, y, r); ctx.closePath();
  }
  function cover(ctx, img, x, y, w, h) {
    var s = Math.max(w / img.naturalWidth, h / img.naturalHeight), iw = img.naturalWidth * s, ih = img.naturalHeight * s;
    ctx.drawImage(img, x + (w - iw) / 2, y + (h - ih) / 2, iw, ih);
  }

  // ---------- collage maker ----------
  var cm = document.querySelector('[data-collage]');
  if (cm) {
    var T = data(cm);
    // Layout helpers: rows of equal height (R) or columns of equal width (C); cells are [x, y, w, h] in 0..1.
    var R = function (counts) { var out = [], h = 1 / counts.length; counts.forEach(function (n, i) { for (var j = 0; j < n; j++) out.push([j / n, i * h, 1 / n, h]); }); return out; };
    var C = function (counts) { return R(counts).map(function (c) { return [c[1], c[0], c[3], c[2]]; }); };
    var t = 1 / 3, tt = 2 / 3;
    var LAYOUTS = {
      1: [R([1])],
      2: [R([2]), R([1, 1]), [[0, 0, tt, 1], [tt, 0, t, 1]]],
      3: [C([1, 2]), R([1, 2]), R([3]), R([1, 1, 1]), R([2, 1])],
      4: [R([2, 2]), C([1, 3]), R([1, 3]), R([4]), [[0, 0, t, 0.5], [t, 0, tt, 0.5], [0, 0.5, tt, 0.5], [tt, 0.5, t, 0.5]]],
      5: [R([2, 3]), R([3, 2]), [[0, 0, 0.5, 1], [0.5, 0, 0.25, 0.5], [0.75, 0, 0.25, 0.5], [0.5, 0.5, 0.25, 0.5], [0.75, 0.5, 0.25, 0.5]], C([2, 3]), [[0, 0, tt, tt], [tt, 0, t, t], [tt, t, t, t], [0, tt, 0.5, t], [0.5, tt, 0.5, t]]],
      6: [R([3, 3]), R([2, 2, 2]), [[0, 0, tt, tt], [tt, 0, t, t], [tt, t, t, t], [0, tt, t, t], [t, tt, t, t], [tt, tt, t, t]], C([3, 3]), R([1, 2, 3])],
      7: [R([3, 4]), R([2, 3, 2]), C([1, 3, 3]), [[0, 0, tt, tt], [tt, 0, t, t], [tt, t, t, t], [0, tt, 0.25, t], [0.25, tt, 0.25, t], [0.5, tt, 0.25, t], [0.75, tt, 0.25, t]]],
      8: [R([4, 4]), R([2, 3, 3]), R([3, 2, 3]), C([4, 4]), [[0, 0, 0.5, 0.5], [0.5, 0, 0.25, 0.25], [0.75, 0, 0.25, 0.25], [0.5, 0.25, 0.25, 0.25], [0.75, 0.25, 0.25, 0.25], [0, 0.5, t, 0.5], [t, 0.5, t, 0.5], [tt, 0.5, t, 0.5]]],
      9: [R([3, 3, 3]), R([2, 3, 4]), R([4, 1, 4]), C([3, 3, 3]), [[0, 0, 0.5, 0.5], [0.5, 0, 0.5, 0.5]].concat(R([3, 4]).map(function (c) { return [c[0], 0.5 + c[1] * 0.5, c[2], c[3] * 0.5]; }))]
    };
    var SIZES = { '1:1': [1080, 1080], '4:5': [1080, 1350], '9:16': [1080, 1920], '16:9': [1920, 1080], '3:2': [1800, 1200] };
    var cv = cm.querySelector('[data-canvas]'), ctx = cv.getContext('2d');
    var box = cm.querySelector('[data-layouts]'), empty = cm.querySelector('[data-empty]');
    var ratio = cm.querySelector('[data-ratio]'), gap = cm.querySelector('[data-gap]'), rad = cm.querySelector('[data-radius]'), bg = cm.querySelector('[data-bg]');
    var dl = cm.querySelector('[data-dl]'), dlp = cm.querySelector('[data-dlpng]'), shuffle = cm.querySelector('[data-shuffle]');
    var imgs = [], layout = 0;
    function svg(cells) {
      return '<svg viewBox="0 0 40 40">' + cells.map(function (c) {
        return '<rect x="' + (c[0] * 40 + 1.5) + '" y="' + (c[1] * 40 + 1.5) + '" width="' + Math.max(1, c[2] * 40 - 3) + '" height="' + Math.max(1, c[3] * 40 - 3) + '" rx="2" fill="currentColor" opacity=".55"/>';
      }).join('') + '</svg>';
    }
    function buttons() {
      var list = LAYOUTS[Math.max(1, imgs.length)] || LAYOUTS[1];
      box.innerHTML = list.map(function (cells, i) { return '<button type="button" aria-pressed="' + (i === layout) + '" aria-label="' + (i + 1) + '">' + svg(cells) + '</button>'; }).join('');
      Array.prototype.forEach.call(box.children, function (b, i) { b.onclick = function () { layout = i; buttons(); draw(); }; });
    }
    function draw() {
      var sz = SIZES[ratio.value] || SIZES['1:1'], W = sz[0], H = sz[1], k = Math.min(W, H) / 1080;
      cv.width = W; cv.height = H;
      ctx.fillStyle = bg.value; ctx.fillRect(0, 0, W, H);
      if (!imgs.length) return;
      var g = +gap.value * k, r = +rad.value * k, cells = (LAYOUTS[imgs.length] || LAYOUTS[1])[layout] || LAYOUTS[imgs.length][0];
      var iw = W - g, ih = H - g; // outer margin = gap, gap between cells = gap
      cells.forEach(function (c, i) {
        var x = g / 2 + c[0] * iw + g / 2, y = g / 2 + c[1] * ih + g / 2, w = c[2] * iw - g, h = c[3] * ih - g;
        ctx.save(); rrect(ctx, x, y, w, h, r); ctx.clip(); cover(ctx, imgs[i % imgs.length], x, y, w, h); ctx.restore();
      });
    }
    cm.querySelector('[data-file]').addEventListener('change', function (e) {
      var files = e.target.files; if (!files.length) return;
      loadImages(files, 9).then(function (a) {
        imgs = a; layout = 0; empty.hidden = imgs.length > 0;
        dl.disabled = dlp.disabled = shuffle.disabled = !imgs.length;
        if (files.length > 9 && T.toomany) alert(T.toomany);
        buttons(); draw();
      });
    });
    shuffle.addEventListener('click', function () {
      for (var i = imgs.length - 1; i > 0; i--) { var j = Math.floor(Math.random() * (i + 1)), x = imgs[i]; imgs[i] = imgs[j]; imgs[j] = x; }
      draw();
    });
    [ratio, gap, rad, bg].forEach(function (el) { el.addEventListener('input', draw); });
    dl.addEventListener('click', function () { save(cv, 'collage.jpg', 'image/jpeg', 0.92); });
    dlp.addEventListener('click', function () { save(cv, 'collage.png', 'image/png'); });
    buttons(); draw();
  }

  // ---------- carousel splitter ----------
  var cs = document.querySelector('[data-carousel]');
  if (cs) {
    var S = data(cs);
    var RAT = { '4:5': 1350, '1:1': 1080, '3:4': 1440 };
    var pv = cs.querySelector('[data-canvas]'), pctx = pv.getContext('2d');
    var count = cs.querySelector('[data-count]'), cr = cs.querySelector('[data-ratio]'), pos = cs.querySelector('[data-pos]');
    var out = cs.querySelector('[data-slides]'), cempty = cs.querySelector('[data-empty]'), cdl = cs.querySelector('[data-dl]');
    var src = null, base = 'carousel', urls = [];
    function full() {
      var n = +count.value, sh = RAT[cr.value] || 1350, W = n * 1080, H = sh;
      var c = document.createElement('canvas'); c.width = W; c.height = H;
      var x = c.getContext('2d'), s = Math.max(W / src.naturalWidth, H / src.naturalHeight), iw = src.naturalWidth * s, ih = src.naturalHeight * s, p = +pos.value / 100;
      x.fillStyle = '#fff'; x.fillRect(0, 0, W, H);
      x.drawImage(src, (W - iw) * p, (H - ih) * p, iw, ih);
      return { c: c, n: n, W: W, H: H };
    }
    function render() {
      if (!src) return;
      var f = full(), scale = Math.min(1, 1600 / f.W);
      pv.width = Math.round(f.W * scale); pv.height = Math.round(f.H * scale);
      pctx.drawImage(f.c, 0, 0, pv.width, pv.height);
      pctx.strokeStyle = 'rgba(255,255,255,.9)'; pctx.lineWidth = 2; pctx.setLineDash([8, 6]);
      for (var i = 1; i < f.n; i++) { var x = Math.round(i * 1080 * scale) + 0.5; pctx.beginPath(); pctx.moveTo(x, 0); pctx.lineTo(x, pv.height); pctx.stroke(); }
      urls.forEach(URL.revokeObjectURL); urls = [];
      out.innerHTML = '';
      var done = 0;
      for (var j = 0; j < f.n; j++) (function (j) {
        var c = document.createElement('canvas'); c.width = 1080; c.height = f.H;
        c.getContext('2d').drawImage(f.c, j * 1080, 0, 1080, f.H, 0, 0, 1080, f.H);
        var a = document.createElement('a'); a.download = base + '-' + (j + 1) + '.jpg';
        out.appendChild(a);
        c.toBlob(function (b) {
          var u = URL.createObjectURL(b); urls.push(u); a.href = u;
          a.innerHTML = '<img src="' + u + '" alt="">' + (S.slide || 'Slide') + ' ' + (j + 1);
          if (++done === f.n) cdl.disabled = false;
        }, 'image/jpeg', 0.92);
      })(j);
    }
    cs.querySelector('[data-file]').addEventListener('change', function (e) {
      var f = e.target.files[0]; if (!f) return;
      base = (f.name || 'carousel').replace(/\.[^.]+$/, '');
      loadImages([f], 1).then(function (a) { if (!a.length) return; src = a[0]; cempty.hidden = true; cdl.disabled = true; render(); });
    });
    [count, cr].forEach(function (el) { el.addEventListener('change', function () { cdl.disabled = true; render(); }); });
    pos.addEventListener('change', function () { cdl.disabled = true; render(); });
    cdl.addEventListener('click', function () {
      Array.prototype.forEach.call(out.querySelectorAll('a'), function (a, i) { setTimeout(function () { a.click(); }, i * 400); });
    });
  }
})();
