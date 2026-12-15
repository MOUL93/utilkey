// UtilKey 100% Client-Side PDF Merger/Splitter & QR Code Generator (Zero Server Uploads)

// 1. PDF Merger & Page Extractor (uses pdf-lib UMD loaded on-page, 100% local memory)
window.initPdfTools = function () {
  var mergeInput = document.getElementById("pdf-merge-files");
  var mergeZone = document.getElementById("pdf-merge-zone");
  var mergeList = document.getElementById("pdf-merge-list");
  var mergeBtn = document.getElementById("pdf-merge-run");
  var mergeClear = document.getElementById("pdf-merge-clear");
  var mergeStatus = document.getElementById("pdf-merge-status");

  var splitInput = document.getElementById("pdf-split-file");
  var splitZone = document.getElementById("pdf-split-zone");
  var splitRange = document.getElementById("pdf-split-range");
  var splitBtn = document.getElementById("pdf-split-run");
  var splitStatus = document.getElementById("pdf-split-status");
  if (!mergeInput || !splitInput) return;

  var queuedFiles = [];
  var splitFile = null;

  function renderQueue() {
    if (!queuedFiles.length) {
      mergeList.innerHTML = '<div style="font-size:12.5px;color:#64748B;">선택된 PDF 파일이 없습니다 (2개 이상 선택해 주세요).</div>';
      return;
    }
    mergeList.innerHTML = queuedFiles.map(function (f, i) {
      return '<div style="display:flex;justify-content:space-between;align-items:center;padding:8px 10px;background:#F8FAFC;border:1px solid #E2E8F0;border-radius:8px;margin-bottom:6px;font-size:13px;">' +
        '<span><strong>' + (i + 1) + '.</strong> ' + f.name + ' (' + Math.round(f.size / 1024) + ' KB)</span>' +
        '<button type="button" data-idx="' + i + '" class="btn btn-secondary pdf-rm" style="padding:3px 8px;font-size:11px;">제거</button></div>';
    }).join("");
    mergeList.querySelectorAll(".pdf-rm").forEach(function (b) {
      b.addEventListener("click", function () {
        queuedFiles.splice(+b.dataset.idx, 1);
        renderQueue();
      });
    });
  }

  function addMergeFiles(fileList) {
    Array.from(fileList || []).forEach(function (f) {
      if (f.type === "application/pdf" || f.name.toLowerCase().endsWith(".pdf")) queuedFiles.push(f);
    });
    renderQueue();
  }

  mergeZone.addEventListener("click", function () { mergeInput.click(); });
  mergeZone.addEventListener("dragover", function (e) { e.preventDefault(); mergeZone.classList.add("dragover"); });
  mergeZone.addEventListener("dragleave", function () { mergeZone.classList.remove("dragover"); });
  mergeZone.addEventListener("drop", function (e) { e.preventDefault(); mergeZone.classList.remove("dragover"); addMergeFiles(e.dataTransfer.files); });
  mergeInput.addEventListener("change", function () { addMergeFiles(mergeInput.files); mergeInput.value = ""; });
  mergeClear.addEventListener("click", function () { queuedFiles = []; renderQueue(); mergeStatus.textContent = ""; });

  mergeBtn.addEventListener("click", async function () {
    if (queuedFiles.length < 2) { mergeStatus.textContent = "합칠 PDF 파일을 2개 이상 추가해 주세요."; return; }
    if (!window.PDFLib) { mergeStatus.textContent = "PDF 엔진 로딩 중입니다. 잠시 후 다시 눌러주세요."; return; }
    try {
      mergeStatus.textContent = "브라우저에서 PDF 병합 중...";
      var merged = await window.PDFLib.PDFDocument.create();
      for (var i = 0; i < queuedFiles.length; i++) {
        var bytes = await queuedFiles[i].arrayBuffer();
        var src = await window.PDFLib.PDFDocument.load(bytes);
        var copied = await merged.copyPages(src, src.getPageIndices());
        copied.forEach(function (pg) { merged.addPage(pg); });
      }
      var outBytes = await merged.save();
      var blob = new Blob([outBytes], { type: "application/pdf" });
      var a = document.createElement("a");
      a.href = URL.createObjectURL(blob);
      a.download = "utilkey-merged.pdf";
      a.click();
      mergeStatus.textContent = "병합 완료! 총 " + merged.getPageCount() + "페이지 저장됨.";
    } catch (err) {
      mergeStatus.textContent = "오류: 암호화된 PDF이거나 손상된 파일입니다.";
    }
  });

  splitZone.addEventListener("click", function () { splitInput.click(); });
  splitInput.addEventListener("change", async function () {
    if (!splitInput.files || !splitInput.files[0]) return;
    splitFile = splitInput.files[0];
    if (window.PDFLib) {
      try {
        var src = await window.PDFLib.PDFDocument.load(await splitFile.arrayBuffer());
        splitStatus.textContent = splitFile.name + " (총 " + src.getPageCount() + "페이지 로드됨)";
      } catch (e) {
        splitStatus.textContent = splitFile.name + " (암호화 여부 확인 필요)";
      }
    }
  });

  function parseRanges(spec, maxPages) {
    var indices = [];
    String(spec || "").split(",").forEach(function (part) {
      part = part.trim();
      if (!part) return;
      if (part.indexOf("-") !== -1) {
        var ab = part.split("-");
        var a = Math.max(1, parseInt(ab[0], 10) || 1);
        var b = Math.min(maxPages, parseInt(ab[1], 10) || maxPages);
        for (var k = a; k <= b; k++) indices.push(k - 1);
      } else {
        var p = parseInt(part, 10);
        if (p >= 1 && p <= maxPages) indices.push(p - 1);
      }
    });
    return indices;
  }

  splitBtn.addEventListener("click", async function () {
    if (!splitFile) { splitStatus.textContent = "먼저 분할할 PDF 파일을 선택해 주세요."; return; }
    if (!window.PDFLib) { splitStatus.textContent = "PDF 엔진 로딩 중입니다."; return; }
    try {
      var src = await window.PDFLib.PDFDocument.load(await splitFile.arrayBuffer());
      var idxs = parseRanges(splitRange.value, src.getPageCount());
      if (!idxs.length) { splitStatus.textContent = "올바른 페이지 범위(예: 1-3, 5)를 입력해 주세요."; return; }
      var out = await window.PDFLib.PDFDocument.create();
      var pages = await out.copyPages(src, idxs);
      pages.forEach(function (pg) { out.addPage(pg); });
      var blob = new Blob([await out.save()], { type: "application/pdf" });
      var a = document.createElement("a");
      a.href = URL.createObjectURL(blob);
      a.download = "utilkey-extracted.pdf";
      a.click();
      splitStatus.textContent = idxs.length + "개 페이지 추출 완료!";
    } catch (e) {
      splitStatus.textContent = "오류: 암호화된 PDF는 분할할 수 없습니다.";
    }
  });

  renderQueue();
};

// 2. Eternal QR Code Generator (100% local, zero redirect tracking, PNG + SVG download)
window.initQrGenerator = function () {
  var textIn = document.getElementById("qr-text");
  var sizeSel = document.getElementById("qr-size");
  var fgIn = document.getElementById("qr-fg");
  var bgIn = document.getElementById("qr-bg");
  var canvas = document.getElementById("qr-canvas");
  var dlPng = document.getElementById("qr-dl-png");
  var dlSvg = document.getElementById("qr-dl-svg");
  if (!textIn || !canvas) return;

  var latestSvg = "";

  function render() {
    if (typeof window.qrcode !== "function") return;
    var val = (textIn.value || "https://utilkey.com").trim();
    var size = +sizeSel.value || 400;
    var fg = fgIn.value || "#0F172A";
    var bg = bgIn.value || "#FFFFFF";

    var qr = window.qrcode(0, "M");
    qr.addData(val);
    qr.make();

    var count = qr.getModuleCount();
    var margin = 4;
    var totalMods = count + margin * 2;
    var cell = size / totalMods;

    canvas.width = size;
    canvas.height = size;
    var ctx = canvas.getContext("2d");
    ctx.fillStyle = bg;
    ctx.fillRect(0, 0, size, size);
    ctx.fillStyle = fg;

    var rects = [];
    for (var r = 0; r < count; r++) {
      for (var c = 0; c < count; c++) {
        if (qr.isDark(r, c)) {
          var x = (c + margin) * cell;
          var y = (r + margin) * cell;
          ctx.fillRect(Math.floor(x), Math.floor(y), Math.ceil(cell), Math.ceil(cell));
          rects.push('<rect x="' + (c + margin) + '" y="' + (r + margin) + '" width="1" height="1"/>');
        }
      }
    }
    latestSvg = '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 ' + totalMods + ' ' + totalMods + '" width="' + size + '" height="' + size + '" shape-rendering="crispEdges"><rect width="100%" height="100%" fill="' + bg + '"/><g fill="' + fg + '">' + rects.join("") + "</g></svg>";
  }

  [textIn, sizeSel, fgIn, bgIn].forEach(function (el) {
    el.addEventListener("input", render);
    el.addEventListener("change", render);
  });

  dlPng.addEventListener("click", function () {
    render();
    canvas.toBlob(function (blob) {
      if (!blob) return;
      var a = document.createElement("a");
      a.href = URL.createObjectURL(blob);
      a.download = "utilkey-qr.png";
      a.click();
    }, "image/png");
  });

  dlSvg.addEventListener("click", function () {
    render();
    var blob = new Blob([latestSvg], { type: "image/svg+xml" });
    var a = document.createElement("a");
    a.href = URL.createObjectURL(blob);
    a.download = "utilkey-qr.svg";
    a.click();
  });

  render();
};
