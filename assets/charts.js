// Zero-dependency Responsive SVG Chart Renderer (Instant load, Retina-crisp, Zero CDN failure)
window.UtilCharts = (function () {
  function esc(s) {
    return String(s).replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;");
  }

  function renderBar(containerId, items, opts) {
    var el = document.getElementById(containerId);
    if (!el || !items || !items.length) return;
    opts = opts || {};
    var unit = opts.unit || "";
    var W = 560, H = 220, padL = 16, padR = 16, padT = 28, padB = 38;
    var plotW = W - padL - padR;
    var plotH = H - padT - padB;
    var maxVal = Math.max.apply(null, items.map(function (d) { return Math.max(0, d.value); }).concat([1]));
    var slotW = plotW / items.length;
    var barW = Math.min(72, slotW * 0.56);

    var svg = '<svg viewBox="0 0 ' + W + ' ' + H + '" width="100%" height="220" role="img" aria-label="' + esc(opts.ariaLabel || "Chart") + '">';
    // Horizontal grid lines
    for (var g = 0; g <= 3; g++) {
      var gy = padT + (plotH * g) / 3;
      svg += '<line x1="' + padL + '" y1="' + gy + '" x2="' + (W - padR) + '" y2="' + gy + '" stroke="#E5E7EB" stroke-dasharray="3,3"/>';
    }
    items.forEach(function (d, i) {
      var val = Math.max(0, d.value);
      var h = Math.max(4, (val / maxVal) * plotH);
      var x = padL + i * slotW + (slotW - barW) / 2;
      var y = padT + plotH - h;
      var color = d.color || "#0052FF";
      var labelVal = d.display != null ? d.display : (Math.round(val).toLocaleString() + unit);
      svg += '<rect x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" width="' + barW.toFixed(1) + '" height="' + h.toFixed(1) + '" rx="6" fill="' + color + '"/>';
      svg += '<text x="' + (x + barW / 2).toFixed(1) + '" y="' + (y - 7).toFixed(1) + '" text-anchor="middle" font-size="12" font-weight="700" fill="#111315">' + esc(labelVal) + '</text>';
      svg += '<text x="' + (x + barW / 2).toFixed(1) + '" y="' + (H - 14) + '" text-anchor="middle" font-size="12" font-weight="600" fill="#6B7280">' + esc(d.label) + '</text>';
    });
    svg += "</svg>";
    el.innerHTML = svg;
  }

  function renderLine(containerId, labels, seriesList, opts) {
    var el = document.getElementById(containerId);
    if (!el || !labels || !labels.length || !seriesList || !seriesList.length) return;
    opts = opts || {};
    var W = 560, H = 230, padL = 48, padR = 18, padT = 26, padB = 38;
    var plotW = W - padL - padR;
    var plotH = H - padT - padB;
    var allVals = [];
    seriesList.forEach(function (s) { s.data.forEach(function (v) { allVals.push(v); }); });
    var minVal = Math.min.apply(null, allVals.concat([0]));
    var maxVal = Math.max.apply(null, allVals.concat([1]));
    if (maxVal === minVal) maxVal = minVal + 1;
    var range = maxVal - minVal;

    function xOf(idx) {
      return padL + (labels.length === 1 ? plotW / 2 : (plotW * idx) / (labels.length - 1));
    }
    function yOf(v) {
      return padT + plotH - ((v - minVal) / range) * plotH;
    }

    var svg = '<svg viewBox="0 0 ' + W + ' ' + H + '" width="100%" height="230" role="img" aria-label="' + esc(opts.ariaLabel || "Line Chart") + '">';
    // Grid & Y labels
    for (var g = 0; g <= 3; g++) {
      var val = maxVal - (range * g) / 3;
      var gy = padT + (plotH * g) / 3;
      svg += '<line x1="' + padL + '" y1="' + gy.toFixed(1) + '" x2="' + (W - padR) + '" y2="' + gy.toFixed(1) + '" stroke="#E5E7EB" stroke-dasharray="3,3"/>';
      svg += '<text x="' + (padL - 8) + '" y="' + (gy + 4).toFixed(1) + '" text-anchor="end" font-size="11" fill="#6B7280">' + esc(Math.round(val).toLocaleString()) + '</text>';
    }
    // Legend
    var lx = padL;
    seriesList.forEach(function (s) {
      svg += '<rect x="' + lx + '" y="6" width="10" height="10" rx="3" fill="' + (s.color || "#0052FF") + '"/>';
      svg += '<text x="' + (lx + 15) + '" y="15" font-size="11.5" font-weight="700" fill="#111315">' + esc(s.label) + '</text>';
      lx += Math.max(85, s.label.length * 8 + 32);
    });
    // Lines & dots
    seriesList.forEach(function (s) {
      var color = s.color || "#0052FF";
      var pts = s.data.map(function (v, idx) { return xOf(idx).toFixed(1) + "," + yOf(v).toFixed(1); }).join(" ");
      if (s.fill) {
        var area = pts + " " + xOf(labels.length - 1).toFixed(1) + "," + yOf(minVal).toFixed(1) + " " + xOf(0).toFixed(1) + "," + yOf(minVal).toFixed(1);
        svg += '<polygon points="' + area + '" fill="' + color + '" fill-opacity="0.10"/>';
      }
      svg += '<polyline fill="none" stroke="' + color + '" stroke-width="2.5" stroke-linejoin="round" stroke-linecap="round" points="' + pts + '"/>';
      s.data.forEach(function (v, idx) {
        svg += '<circle cx="' + xOf(idx).toFixed(1) + '" cy="' + yOf(v).toFixed(1) + '" r="4" fill="#fff" stroke="' + color + '" stroke-width="2.2"/>';
      });
    });
    // X labels
    labels.forEach(function (lb, idx) {
      svg += '<text x="' + xOf(idx).toFixed(1) + '" y="' + (H - 14) + '" text-anchor="middle" font-size="11" font-weight="600" fill="#6B7280">' + esc(lb) + '</text>';
    });
    svg += "</svg>";
    el.innerHTML = svg;
  }

  return { renderBar: renderBar, renderLine: renderLine };
})();
