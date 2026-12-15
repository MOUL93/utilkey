// UtilKey 100% Client-Side Invoice / Quote (거래명세서·견적서) Generator
window.initInvoiceGenerator = function () {
  var tbody = document.getElementById("inv-rows");
  var addBtn = document.getElementById("inv-add-row");
  var printBtn = document.getElementById("inv-print");
  var docType = document.getElementById("inv-type");
  var vatMode = document.getElementById("inv-vat-mode");
  if (!tbody || !addBtn) return;

  function fmt(n) { return Math.round(n || 0).toLocaleString("ko-KR") + "원"; }

  function recalc() {
    var supplyTotal = 0;
    var rows = tbody.querySelectorAll("tr");
    rows.forEach(function (tr) {
      var qty = +tr.querySelector(".r-qty").value || 0;
      var price = +tr.querySelector(".r-price").value || 0;
      var sub = qty * price;
      supplyTotal += sub;
      tr.querySelector(".r-sub").textContent = fmt(sub);
    });
    var vat = vatMode.value === "10" ? Math.round(supplyTotal * 0.1) : 0;
    var grand = supplyTotal + vat;
    document.getElementById("inv-supply").textContent = fmt(supplyTotal);
    document.getElementById("inv-vat").textContent = fmt(vat);
    document.getElementById("inv-grand").textContent = fmt(grand);
    document.getElementById("inv-preview-title").textContent = docType.value === "quote" ? "견 적 서" : "거 래 명 세 서";
  }

  function addRow(name, spec, qty, price) {
    var tr = document.createElement("tr");
    tr.innerHTML =
      '<td><input type="text" class="r-name" value="' + (name || "") + '" placeholder="품목명" /></td>' +
      '<td><input type="text" class="r-spec" value="' + (spec || "") + '" placeholder="규격/단위" /></td>' +
      '<td><input type="number" class="r-qty" min="1" value="' + (qty || 1) + '" /></td>' +
      '<td><input type="number" class="r-price" min="0" step="1000" value="' + (price || 0) + '" /></td>' +
      '<td class="r-sub tabular" style="font-weight:700;white-space:nowrap;">0원</td>' +
      '<td class="no-print"><button type="button" class="btn btn-secondary r-del" style="padding:5px 9px;font-size:12px;">삭제</button></td>';
    tr.querySelectorAll("input").forEach(function (inp) { inp.addEventListener("input", recalc); });
    tr.querySelector(".r-del").addEventListener("click", function () {
      if (tbody.querySelectorAll("tr").length > 1) { tr.remove(); recalc(); }
    });
    tbody.appendChild(tr);
    recalc();
  }

  addBtn.addEventListener("click", function () { addRow("", "식", 1, 0); });
  docType.addEventListener("change", recalc);
  vatMode.addEventListener("change", recalc);

  printBtn.addEventListener("click", function () {
    // Open clean printable A4 popup so user can save as PDF without site chrome
    var title = docType.value === "quote" ? "견 적 서" : "거 래 명 세 서";
    var dateVal = document.getElementById("inv-date").value || new Date().toISOString().slice(0, 10);
    var supplier = document.getElementById("inv-supplier").value || "-";
    var bizNo = document.getElementById("inv-bizno").value || "-";
    var client = document.getElementById("inv-client").value || "-";
    var note = document.getElementById("inv-note").value || "";
    var supply = document.getElementById("inv-supply").textContent;
    var vat = document.getElementById("inv-vat").textContent;
    var grand = document.getElementById("inv-grand").textContent;

    var rowsHtml = "";
    tbody.querySelectorAll("tr").forEach(function (tr, i) {
      var n = tr.querySelector(".r-name").value || "-";
      var sp = tr.querySelector(".r-spec").value || "-";
      var q = tr.querySelector(".r-qty").value || "0";
      var pr = (+tr.querySelector(".r-price").value || 0).toLocaleString("ko-KR");
      var sb = tr.querySelector(".r-sub").textContent;
      rowsHtml += "<tr><td style='text-align:center'>" + (i + 1) + "</td><td>" + n + "</td><td style='text-align:center'>" + sp + "</td><td style='text-align:right'>" + q + "</td><td style='text-align:right'>" + pr + "원</td><td style='text-align:right;font-weight:700'>" + sb + "</td></tr>";
    });

    var w = window.open("", "_blank", "width=840,height=960");
    if (!w) { window.print(); return; }
    w.document.write(
      "<!doctype html><html lang='ko'><head><meta charset='utf-8'><title>" + title + "</title>" +
      "<style>body{font-family:-apple-system,'Apple SD Gothic Neo','Malgun Gothic',sans-serif;padding:36px;color:#0F172A;}h1{text-align:center;letter-spacing:8px;margin:0 0 24px;font-size:26px;}table{width:100%;border-collapse:collapse;margin-top:16px;font-size:13px;}th,td{border:1px solid #CBD5E1;padding:9px 10px;}th{background:#F1F5F9;}.meta{display:flex;justify-content:space-between;gap:20px;margin-bottom:18px;font-size:13px;}.box{flex:1;border:1px solid #CBD5E1;padding:12px 14px;border-radius:6px;}.totals{margin-top:18px;text-align:right;font-size:14px;line-height:1.9;}.grand{font-size:18px;font-weight:800;color:#1D4ED8;}@media print{.np{display:none;}}</style></head><body>" +
      "<div class='np' style='text-align:right;margin-bottom:12px;'><button onclick='window.print()' style='padding:8px 16px;background:#0F172A;color:#fff;border:none;border-radius:6px;cursor:pointer;font-weight:700;'>PDF 저장 / 인쇄</button></div>" +
      "<h1>" + title + "</h1>" +
      "<div class='meta'><div class='box'><strong>발행일자:</strong> " + dateVal + "<br><strong>수신(공급받는자):</strong> " + client + " 귀하</div>" +
      "<div class='box'><strong>공급자:</strong> " + supplier + "<br><strong>사업자등록번호:</strong> " + bizNo + "</div></div>" +
      "<table><thead><tr><th style='width:42px'>No</th><th>품목</th><th style='width:80px'>규격</th><th style='width:65px'>수량</th><th style='width:110px'>단가</th><th style='width:120px'>공급가액</th></tr></thead><tbody>" + rowsHtml + "</tbody></table>" +
      "<div class='totals'>공급가액 합계: <strong>" + supply + "</strong><br>부가가치세: <strong>" + vat + "</strong><br><span class='grand'>총 합계금액: " + grand + "</span></div>" +
      (note ? "<div style='margin-top:20px;padding:12px;background:#F8FAFC;border:1px solid #E2E8F0;font-size:12.5px;'><strong>비고:</strong> " + note + "</div>" : "") +
      "</body></html>"
    );
    w.document.close();
  });

  // Default sample rows
  var dateInput = document.getElementById("inv-date");
  if (dateInput && !dateInput.value) dateInput.value = new Date().toISOString().slice(0, 10);
  addRow("웹사이트 UI/UX 디자인 및 퍼블리싱", "식", 1, 1500000);
  addRow("SEO 최적화 및 반응형 QA", "식", 1, 300000);
};
