// UtilKey 100% Client-Side Browser Tools (Zero server uploads, pure HTML5 Canvas)

// 1. ID / Passport Photo Cropper (Korean Passport 3.5x4.5cm, Half-ID 3x4cm, US Visa 5x5cm)
window.initIdPhotoCropper = function () {
  var fileInput = document.getElementById("id-file");
  var dropzone = document.getElementById("id-dropzone");
  var presetSel = document.getElementById("id-preset");
  var zoomSlider = document.getElementById("id-zoom");
  var xSlider = document.getElementById("id-offset-x");
  var ySlider = document.getElementById("id-offset-y");
  var bgSel = document.getElementById("id-bg");
  var canvas = document.getElementById("id-canvas");
  var downloadBtn = document.getElementById("id-download");
  var infoEl = document.getElementById("id-info");
  if (!canvas || !fileInput) return;

  var PRESETS = {
    kr_passport: { label: "한국 여권 (3.5×4.5cm, 413×531px)", w: 413, h: 531 },
    kr_id:       { label: "반명함·이력서 (3×4cm, 354×472px)", w: 354, h: 472 },
    us_visa:     { label: "미국 비자·정사각 (5×5cm, 600×600px)", w: 600, h: 600 },
    kr_driver:   { label: "운전면허증 (3.5×4.5cm, 413×531px)", w: 413, h: 531 }
  };

  var img = null;

  function draw() {
    var p = PRESETS[presetSel.value] || PRESETS.kr_passport;
    canvas.width = p.w;
    canvas.height = p.h;
    var ctx = canvas.getContext("2d");
    ctx.fillStyle = bgSel.value || "#FFFFFF";
    ctx.fillRect(0, 0, p.w, p.h);

    if (!img) {
      ctx.fillStyle = "#94A3B8";
      ctx.font = "600 16px sans-serif";
      ctx.textAlign = "center";
      ctx.fillText("사진을 업로드하면 여기에 표시됩니다", p.w / 2, p.h / 2 - 8);
      ctx.font = "13px sans-serif";
      ctx.fillText(p.w + " × " + p.h + " px (300 DPI 기준)", p.w / 2, p.h / 2 + 18);
      infoEl.textContent = p.label;
      return;
    }

    var zoom = (+zoomSlider.value || 100) / 100;
    var ox = (+xSlider.value || 0) / 100;
    var oy = (+ySlider.value || 0) / 100;

    var baseScale = Math.max(p.w / img.width, p.h / img.height);
    var scale = baseScale * zoom;
    var dw = img.width * scale;
    var dh = img.height * scale;
    var dx = (p.w - dw) / 2 + ox * (p.w * 0.5);
    var dy = (p.h - dh) / 2 + oy * (p.h * 0.5);

    ctx.drawImage(img, dx, dy, dw, dh);

    // Subtle head/eye alignment guide overlay on preview only (removed on export)
    ctx.save();
    ctx.strokeStyle = "rgba(37, 99, 235, 0.45)";
    ctx.setLineDash([5, 5]);
    ctx.lineWidth = 1.5;
    ctx.beginPath();
    ctx.ellipse(p.w / 2, p.h * 0.44, p.w * 0.28, p.h * 0.27, 0, 0, Math.PI * 2);
    ctx.stroke();
    ctx.restore();

    infoEl.textContent = p.label + " · 확대 " + Math.round(zoom * 100) + "%";
  }

  function loadFile(file) {
    if (!file || !file.type.startsWith("image/")) return;
    var reader = new FileReader();
    reader.onload = function (e) {
      var loaded = new Image();
      loaded.onload = function () {
        img = loaded;
        zoomSlider.value = "100";
        xSlider.value = "0";
        ySlider.value = "0";
        draw();
      };
      loaded.src = e.target.result;
    };
    reader.readAsDataURL(file);
  }

  dropzone.addEventListener("click", function () { fileInput.click(); });
  dropzone.addEventListener("dragover", function (e) { e.preventDefault(); dropzone.classList.add("dragover"); });
  dropzone.addEventListener("dragleave", function () { dropzone.classList.remove("dragover"); });
  dropzone.addEventListener("drop", function (e) {
    e.preventDefault();
    dropzone.classList.remove("dragover");
    if (e.dataTransfer.files && e.dataTransfer.files[0]) loadFile(e.dataTransfer.files[0]);
  });
  fileInput.addEventListener("change", function () {
    if (fileInput.files && fileInput.files[0]) loadFile(fileInput.files[0]);
  });

  [presetSel, zoomSlider, xSlider, ySlider, bgSel].forEach(function (el) {
    el.addEventListener("input", draw);
    el.addEventListener("change", draw);
  });

  downloadBtn.addEventListener("click", function () {
    if (!img) { alert("먼저 사진을 업로드해 주세요."); return; }
    var p = PRESETS[presetSel.value] || PRESETS.kr_passport;
    var out = document.createElement("canvas");
    out.width = p.w;
    out.height = p.h;
    var ctx = out.getContext("2d");
    ctx.fillStyle = bgSel.value || "#FFFFFF";
    ctx.fillRect(0, 0, p.w, p.h);
    var zoom = (+zoomSlider.value || 100) / 100;
    var ox = (+xSlider.value || 0) / 100;
    var oy = (+ySlider.value || 0) / 100;
    var scale = Math.max(p.w / img.width, p.h / img.height) * zoom;
    var dw = img.width * scale;
    var dh = img.height * scale;
    ctx.drawImage(img, (p.w - dw) / 2 + ox * (p.w * 0.5), (p.h - dh) / 2 + oy * (p.h * 0.5), dw, dh);
    out.toBlob(function (blob) {
      if (!blob) return;
      var a = document.createElement("a");
      a.href = URL.createObjectURL(blob);
      a.download = "utilkey-" + presetSel.value + "-" + p.w + "x" + p.h + ".jpg";
      a.click();
    }, "image/jpeg", 0.94);
  });

  draw();
};

// 2. Target-Size Image Compressor (Binary search JPEG/WebP quality to fit exact KB limit)
window.initImageCompressor = function () {
  var fileInput = document.getElementById("cmp-file");
  var dropzone = document.getElementById("cmp-dropzone");
  var targetKbInput = document.getElementById("cmp-target-kb");
  var formatSel = document.getElementById("cmp-format");
  var maxWidthInput = document.getElementById("cmp-max-w");
  var runBtn = document.getElementById("cmp-run");
  var statusEl = document.getElementById("cmp-status");
  var origEl = document.getElementById("cmp-orig-size");
  var outEl = document.getElementById("cmp-out-size");
  var ratioEl = document.getElementById("cmp-ratio");
  var previewImg = document.getElementById("cmp-preview");
  var downloadBtn = document.getElementById("cmp-download");
  if (!fileInput || !runBtn) return;

  var currentFile = null;
  var currentImg = null;
  var latestBlob = null;

  function fmtKB(bytes) {
    if (bytes >= 1024 * 1024) return (bytes / (1024 * 1024)).toFixed(2) + " MB";
    return Math.round(bytes / 1024) + " KB";
  }

  function toBlobAsync(canvas, mime, q) {
    return new Promise(function (resolve) { canvas.toBlob(resolve, mime, q); });
  }

  async function compress() {
    if (!currentImg || !currentFile) { statusEl.textContent = "먼저 이미지를 업로드해 주세요."; return; }
    var targetBytes = Math.max(30, +targetKbInput.value || 500) * 1024;
    var mime = formatSel.value || "image/jpeg";
    var maxW = Math.max(200, +maxWidthInput.value || 1920);

    var scale = currentImg.width > maxW ? (maxW / currentImg.width) : 1;
    var w = Math.round(currentImg.width * scale);
    var h = Math.round(currentImg.height * scale);

    var c = document.createElement("canvas");
    c.width = w;
    c.height = h;
    var ctx = c.getContext("2d");
    if (mime === "image/jpeg") {
      ctx.fillStyle = "#FFFFFF";
      ctx.fillRect(0, 0, w, h);
    }
    ctx.drawImage(currentImg, 0, 0, w, h);

    statusEl.textContent = "목표 용량에 맞춰 최적화 중...";
    var lo = 0.08, hi = 0.96, best = null;
    for (var i = 0; i < 8; i++) {
      var mid = (lo + hi) / 2;
      var blob = await toBlobAsync(c, mime, mid);
      if (!blob) break;
      if (blob.size <= targetBytes) {
        best = blob;
        lo = mid;
      } else {
        hi = mid;
      }
    }
    if (!best) best = await toBlobAsync(c, mime, 0.1);
    latestBlob = best;

    origEl.textContent = fmtKB(currentFile.size);
    outEl.textContent = fmtKB(best.size);
    var savedPct = Math.max(0, Math.round((1 - best.size / currentFile.size) * 100));
    ratioEl.textContent = "-" + savedPct + "% (" + w + "×" + h + ")";
    statusEl.textContent = best.size <= targetBytes
      ? "목표 용량(" + fmtKB(targetBytes) + ") 이하로 압축 완료!"
      : "최소 품질 적용 완료 (더 줄이려면 최대 가로 해상도를 낮춰주세요).";
    previewImg.src = URL.createObjectURL(best);
    previewImg.classList.remove("hidden");
  }

  function loadFile(file) {
    if (!file || !file.type.startsWith("image/")) return;
    currentFile = file;
    origEl.textContent = fmtKB(file.size);
    var reader = new FileReader();
    reader.onload = function (e) {
      var img = new Image();
      img.onload = function () { currentImg = img; compress(); };
      img.src = e.target.result;
    };
    reader.readAsDataURL(file);
  }

  dropzone.addEventListener("click", function () { fileInput.click(); });
  dropzone.addEventListener("dragover", function (e) { e.preventDefault(); dropzone.classList.add("dragover"); });
  dropzone.addEventListener("dragleave", function () { dropzone.classList.remove("dragover"); });
  dropzone.addEventListener("drop", function (e) {
    e.preventDefault();
    dropzone.classList.remove("dragover");
    if (e.dataTransfer.files && e.dataTransfer.files[0]) loadFile(e.dataTransfer.files[0]);
  });
  fileInput.addEventListener("change", function () {
    if (fileInput.files && fileInput.files[0]) loadFile(fileInput.files[0]);
  });
  runBtn.addEventListener("click", compress);
  downloadBtn.addEventListener("click", function () {
    if (!latestBlob) { alert("먼저 이미지를 압축해 주세요."); return; }
    var ext = formatSel.value === "image/webp" ? "webp" : "jpg";
    var a = document.createElement("a");
    a.href = URL.createObjectURL(latestBlob);
    a.download = "utilkey-compressed." + ext;
    a.click();
  });
};

// 3. Privacy Blur, Mosaic Redaction & Diagonal Submission Watermark (100% local Canvas)
window.initPrivacyBlur = function () {
  var fileInput = document.getElementById("pb-file");
  var dropzone = document.getElementById("pb-dropzone");
  var canvas = document.getElementById("pb-canvas");
  var modeSel = document.getElementById("pb-mode");
  var strengthSlider = document.getElementById("pb-strength");
  var wmInput = document.getElementById("pb-wm-text");
  var wmOpacity = document.getElementById("pb-wm-opacity");
  var wmColor = document.getElementById("pb-wm-color");
  var wmDate = document.getElementById("pb-wm-date");
  var undoBtn = document.getElementById("pb-undo");
  var clearBtn = document.getElementById("pb-clear");
  var downloadBtn = document.getElementById("pb-download");
  var countEl = document.getElementById("pb-count");
  if (!canvas || !fileInput) return;

  var ctx = canvas.getContext("2d");
  var img = null;
  var boxes = [];
  var dragging = false, startX = 0, startY = 0, curX = 0, curY = 0;

  function applyMosaic(x, y, w, h, blockSize) {
    if (w <= 0 || h <= 0) return;
    var tmp = document.createElement("canvas");
    var sw = Math.max(1, Math.floor(w / blockSize));
    var sh = Math.max(1, Math.floor(h / blockSize));
    tmp.width = sw;
    tmp.height = sh;
    var tctx = tmp.getContext("2d");
    tctx.imageSmoothingEnabled = false;
    tctx.drawImage(canvas, x, y, w, h, 0, 0, sw, sh);
    ctx.save();
    ctx.imageSmoothingEnabled = false;
    ctx.drawImage(tmp, 0, 0, sw, sh, x, y, w, h);
    ctx.restore();
  }

  function drawWatermark() {
    if (!wmInput) return;
    var raw = (wmInput.value || "").trim();
    if (!raw) return;
    var label = raw;
    if (wmDate && wmDate.checked) {
      var d = new Date();
      var stamp = d.getFullYear() + "-" + String(d.getMonth() + 1).padStart(2, "0") + "-" + String(d.getDate()).padStart(2, "0");
      label = raw + " (" + stamp + ")";
    }
    var alpha = Math.min(0.65, Math.max(0.06, (+(wmOpacity && wmOpacity.value) || 26) / 100));
    var color = (wmColor && wmColor.value) || "#111315";
    var fontSize = Math.max(16, Math.round(Math.min(canvas.width, canvas.height) * 0.042));

    ctx.save();
    ctx.globalAlpha = alpha;
    ctx.fillStyle = color;
    ctx.font = "700 " + fontSize + "px Pretendard, -apple-system, sans-serif";
    ctx.textAlign = "center";
    ctx.textBaseline = "middle";

    var diag = Math.hypot(canvas.width, canvas.height);
    var textW = ctx.measureText(label).width;
    var stepX = Math.max(textW + fontSize * 2.4, canvas.width * 0.42);
    var stepY = Math.max(fontSize * 3.8, canvas.height * 0.22);

    ctx.translate(canvas.width / 2, canvas.height / 2);
    ctx.rotate(-26 * Math.PI / 180);
    for (var y = -diag; y <= diag; y += stepY) {
      var offset = (Math.round(y / stepY) % 2 === 0) ? 0 : stepX * 0.5;
      for (var x = -diag; x <= diag; x += stepX) {
        ctx.fillText(label, x + offset, y);
      }
    }
    ctx.restore();
  }

  function render() {
    if (!img) {
      canvas.width = 640;
      canvas.height = 360;
      ctx.fillStyle = "#F6F7F9";
      ctx.fillRect(0, 0, 640, 360);
      ctx.fillStyle = "#6B7280";
      ctx.font = "600 15px Pretendard, -apple-system, sans-serif";
      ctx.textAlign = "center";
      ctx.fillText("신분증·서류 이미지를 올린 뒤 가릴 영역을 드래그하세요", 320, 170);
      ctx.font = "500 12.5px Pretendard, -apple-system, sans-serif";
      ctx.fillStyle = "#9CA3AF";
      ctx.fillText("하단 제출용 워터마크를 입력하면 대각선 도용 방지 문구도 함께 입혀집니다", 320, 198);
      if (countEl) countEl.textContent = "0개 영역";
      return;
    }
    canvas.width = img.width;
    canvas.height = img.height;
    ctx.drawImage(img, 0, 0);

    boxes.forEach(function (b) {
      if (b.mode === "black") {
        ctx.fillStyle = "#111315";
        ctx.fillRect(b.x, b.y, b.w, b.h);
      } else {
        applyMosaic(b.x, b.y, b.w, b.h, b.strength);
      }
    });

    drawWatermark();

    if (dragging) {
      var rx = Math.min(startX, curX), ry = Math.min(startY, curY);
      var rw = Math.abs(curX - startX), rh = Math.abs(curY - startY);
      ctx.save();
      ctx.strokeStyle = "#0052FF";
      ctx.lineWidth = Math.max(2, canvas.width / 300);
      ctx.setLineDash([6, 4]);
      ctx.strokeRect(rx, ry, rw, rh);
      ctx.restore();
    }
    var wmActive = wmInput && wmInput.value.trim().length > 0;
    if (countEl) countEl.textContent = boxes.length + "개 가림 영역" + (wmActive ? " · 워터마크 적용" : "");
  }

  function getPos(evt) {
    var rect = canvas.getBoundingClientRect();
    var clientX = evt.touches ? evt.touches[0].clientX : evt.clientX;
    var clientY = evt.touches ? evt.touches[0].clientY : evt.clientY;
    return {
      x: ((clientX - rect.left) / rect.width) * canvas.width,
      y: ((clientY - rect.top) / rect.height) * canvas.height
    };
  }

  function onDown(e) {
    if (!img) return;
    e.preventDefault();
    var p = getPos(e);
    dragging = true;
    startX = curX = p.x;
    startY = curY = p.y;
    render();
  }
  function onMove(e) {
    if (!dragging) return;
    e.preventDefault();
    var p = getPos(e);
    curX = p.x; curY = p.y;
    render();
  }
  function onUp() {
    if (!dragging) return;
    dragging = false;
    var rx = Math.round(Math.min(startX, curX));
    var ry = Math.round(Math.min(startY, curY));
    var rw = Math.round(Math.abs(curX - startX));
    var rh = Math.round(Math.abs(curY - startY));
    if (rw > 6 && rh > 6) {
      boxes.push({ x: rx, y: ry, w: rw, h: rh, mode: modeSel.value, strength: +strengthSlider.value || 14 });
    }
    render();
  }

  canvas.addEventListener("mousedown", onDown);
  window.addEventListener("mousemove", onMove);
  window.addEventListener("mouseup", onUp);
  canvas.addEventListener("touchstart", onDown, { passive: false });
  canvas.addEventListener("touchmove", onMove, { passive: false });
  canvas.addEventListener("touchend", onUp);

  [wmInput, wmOpacity, wmColor, wmDate].forEach(function (el) {
    if (!el) return;
    el.addEventListener("input", render);
    el.addEventListener("change", render);
  });
  document.querySelectorAll(".pb-wm-preset").forEach(function (btn) {
    btn.addEventListener("click", function () {
      if (!wmInput) return;
      wmInput.value = btn.getAttribute("data-wm") || "";
      render();
    });
  });

  function loadFile(file) {
    if (!file || !file.type.startsWith("image/")) return;
    var reader = new FileReader();
    reader.onload = function (e) {
      var loaded = new Image();
      loaded.onload = function () { img = loaded; boxes = []; render(); };
      loaded.src = e.target.result;
    };
    reader.readAsDataURL(file);
  }

  dropzone.addEventListener("click", function () { fileInput.click(); });
  dropzone.addEventListener("dragover", function (e) { e.preventDefault(); dropzone.classList.add("dragover"); });
  dropzone.addEventListener("dragleave", function () { dropzone.classList.remove("dragover"); });
  dropzone.addEventListener("drop", function (e) {
    e.preventDefault();
    dropzone.classList.remove("dragover");
    if (e.dataTransfer.files && e.dataTransfer.files[0]) loadFile(e.dataTransfer.files[0]);
  });
  fileInput.addEventListener("change", function () {
    if (fileInput.files && fileInput.files[0]) loadFile(fileInput.files[0]);
  });
  undoBtn.addEventListener("click", function () { boxes.pop(); render(); });
  clearBtn.addEventListener("click", function () { boxes = []; if (wmInput) wmInput.value = ""; render(); });
  downloadBtn.addEventListener("click", function () {
    if (!img) { alert("먼저 이미지를 업로드해 주세요."); return; }
    render();
    canvas.toBlob(function (blob) {
      if (!blob) return;
      var a = document.createElement("a");
      a.href = URL.createObjectURL(blob);
      a.download = "utilkey-safe-submit.png";
      a.click();
    }, "image/png");
  });

  render();
};
