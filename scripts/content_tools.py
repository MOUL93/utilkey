"""100% Client-Side Privacy Browser Image & File Utilities (Zero Server Uploads)."""

TOOL_PAGES = [
    {
        "path": "tools/id-photo-cropper.html",
        "tag": "서버 전송 0% · 로컬",
        "tag_cls": "tag-emerald",
        "card_title": "여권·반명함 증명사진 규격 자동 맞춤기",
        "card_desc": "한국 여권(3.5×4.5cm), 반명함·이력서(3×4cm), 미국 비자(5×5cm) 규격을 브라우저에서 서버 업로드 없이 즉시 크롭·저장합니다.",
        "title": "한국 여권·증명사진 규격 자동 맞춤기 (서버 전송 0%) | UtilKey",
        "desc": "외교부 한국 여권사진(3.5×4.5cm, 413×531px), 반명함(3×4cm), 미국 비자(5×5cm) 규격에 맞춰 브라우저에서 안전하게 자르고 JPG로 저장하세요.",
        "body": """    <nav class="breadcrumb"><a href="/">홈</a> / <a href="/tools/">로컬 파일 도구</a> / <span>여권·증명사진 규격 맞춤기</span></nav>
    <h1 class="page-title">여권·반명함 증명사진 규격 자동 맞춤기</h1>
    <p class="page-desc">내 얼굴 사진을 외부 서버에 올릴 필요가 없습니다. 모든 크롭·리사이즈는 브라우저 HTML5 Canvas로 기기 내부에서만 실행됩니다.</p>
    <div class="tool-grid">
      <div class="panel">
        <div id="id-dropzone" class="dropzone" style="margin-bottom:16px;">
          <div style="font-weight:800;font-size:14px;color:#0F172A;">사진을 클릭하거나 여기로 드래그하세요</div>
          <div style="font-size:12px;color:#64748B;margin-top:4px;">JPG · PNG · WebP 지원 · 100% 내 기기에서만 처리</div>
          <input id="id-file" type="file" accept="image/*" class="hidden" />
        </div>
        <div class="field">
          <label for="id-preset" style="display:block;font-size:13px;font-weight:700;margin-bottom:6px;">규격 프리셋 (300 DPI 기준)</label>
          <select id="id-preset">
            <option value="kr_passport" selected>한국 여권사진 (3.5×4.5cm · 413×531px)</option>
            <option value="kr_id">반명함·이력서 (3×4cm · 354×472px)</option>
            <option value="us_visa">미국 비자·정사각 (5×5cm · 600×600px)</option>
            <option value="kr_driver">운전면허증 (3.5×4.5cm · 413×531px)</option>
          </select>
        </div>
        <div class="field">
          <div class="field-head"><label for="id-zoom">확대 / 축소</label></div>
          <input id="id-zoom" type="range" min="60" max="240" step="2" value="100" />
        </div>
        <div class="field-row" style="margin-bottom:16px;">
          <div><div class="field-head"><label for="id-offset-x">좌우 위치</label></div><input id="id-offset-x" type="range" min="-100" max="100" step="2" value="0" /></div>
          <div><div class="field-head"><label for="id-offset-y">상하 위치</label></div><input id="id-offset-y" type="range" min="-100" max="100" step="2" value="0" /></div>
        </div>
        <div class="field-row">
          <div>
            <label for="id-bg" style="display:block;font-size:12px;font-weight:700;margin-bottom:6px;">여백 배경색</label>
            <select id="id-bg"><option value="#FFFFFF" selected>순백색 (#FFFFFF · 여권)</option><option value="#F1F5F9">연한 회색</option><option value="#DBEAFE">연한 하늘색</option></select>
          </div>
          <div style="display:flex;align-items:flex-end;">
            <button type="button" id="id-download" class="btn btn-primary" style="width:100%;">규격 JPG 다운로드</button>
          </div>
        </div>
      </div>
      <div class="panel">
        <div style="display:flex;justify-content:space-between;align-items:center;margin-bottom:12px;">
          <span style="font-size:13px;font-weight:700;color:#475569;">실시간 규격 미리보기 (파란 점선은 머리 위치 참고용 · 저장 시 미포함)</span>
        </div>
        <div class="canvas-stage" style="padding:18px;">
          <canvas id="id-canvas" style="max-height:420px;box-shadow:0 4px 16px rgba(15,23,42,0.12);border-radius:4px;"></canvas>
        </div>
        <div id="id-info" style="margin-top:10px;font-size:12.5px;color:#475569;text-align:center;font-weight:600;"></div>
      </div>
    </div>""",
        "article": """      <h2>외교부 온라인 여권 재발급 &amp; 채용 사이트 제출 규격 체크리스트</h2>
      <div class="table-wrap">
        <table>
          <thead><tr><th>용도</th><th>실물 크기</th><th>권장 픽셀 (300 DPI)</th><th>핵심 주의사항</th></tr></thead>
          <tbody>
            <tr><td>한국 여권 / 운전면허</td><td>3.5 × 4.5 cm</td><td>413 × 531 px</td><td>흰색 배경, 정수리~턱 3.2~3.6cm, 파일 500KB 이하</td></tr>
            <tr><td>이력서 / 반명함</td><td>3.0 × 4.0 cm</td><td>354 × 472 px</td><td>채용 포털에 따라 JPG 200~500KB 제한</td></tr>
            <tr><td>미국 비자 (DS-160)</td><td>5.0 × 5.0 cm</td><td>600 × 600 px</td><td>정사각형 1:1 비율, 안경 착용 불가</td></tr>
          </tbody>
        </table>
      </div>
      <p>저장한 JPG 파일 용량을 500KB 이하 등 특정 수치로 정확히 맞추고 싶다면 <a href="/tools/image-compressor" style="color:#1D4ED8;text-decoration:underline;">목표 용량 이미지 압축기</a>를 함께 사용해 보세요.</p>""",
        "faqs": [
            ("파란색 타원 가이드선도 다운로드된 사진에 같이 찍히나요?", "아니요. 파란 점선은 얼굴 비율을 맞추기 위한 미리보기 전용 가이드이며, 다운로드 버튼 클릭 시 가이드선이 완전히 제거된 깨끗한 원본 규격 JPG가 저장됩니다."),
            ("업로드한 내 얼굴 사진이 서버에 남지 않나요?", "네. UtilKey의 모든 이미지 도구는 백엔드 서버 업로드를 전혀 사용하지 않으며 브라우저 메모리 안에서만 처리됩니다."),
            ("온라인 여권 신청용 500KB 용량 제한에도 맞나요?", "413×531px JPEG(품질 94%) 출력 시 통상 80~180KB 내외로 생성되어 정부24 온라인 여권 재발급 500KB 제한을 여유 있게 통과합니다."),
            ("모바일 스마트폰에서도 바로 사용할 수 있나요?", "네. 아이폰·안드로이드 사파리/크롬에서 앨범 사진을 선택해 바로 규격에 맞춰 저장할 수 있습니다."),
        ],
        "script": "  <script>document.addEventListener('DOMContentLoaded', function(){ initIdPhotoCropper(); });</script>",
    },
    {
        "path": "tools/image-compressor.html",
        "tag": "채용·관공서 제출용",
        "tag_cls": "tag-blue",
        "card_title": "목표 용량(KB/MB) 이미지 자동 압축·변환기",
        "card_desc": "관공서·이력서·블로그 제출용으로 500KB, 1MB, 2MB 등 원하는 목표 용량 이하에 딱 맞춰 이진탐색으로 로컬 압축합니다.",
        "title": "목표 용량(KB/MB) 이미지 압축·WebP/JPG 변환기 (로컬) | UtilKey",
        "desc": "이력서·정부24·채용사이트 용량 제한(200KB, 500KB, 2MB)에 맞춰 화질 손실을 최소화하며 브라우저에서 즉시 압축합니다.",
        "body": """    <nav class="breadcrumb"><a href="/">홈</a> / <a href="/tools/">로컬 파일 도구</a> / <span>목표 용량 이미지 압축기</span></nav>
    <h1 class="page-title">목표 용량(KB/MB) 이미지 자동 압축·변환기</h1>
    <p class="page-desc">"파일 크기가 2MB를 초과했습니다" 오류를 3초 만에 해결하세요. 원하는 목표 KB를 입력하면 브라우저가 최적 화질을 자동 탐색해 압축합니다.</p>
    <div class="tool-grid">
      <div class="panel">
        <div id="cmp-dropzone" class="dropzone" style="margin-bottom:16px;">
          <div style="font-weight:800;font-size:14px;color:#0F172A;">압축할 이미지를 클릭하거나 드래그하세요</div>
          <div style="font-size:12px;color:#64748B;margin-top:4px;">JPG · PNG · WebP · 100% 브라우저 로컬 처리</div>
          <input id="cmp-file" type="file" accept="image/*" class="hidden" />
        </div>
        <div class="field-row" style="margin-bottom:16px;">
          <div>
            <label for="cmp-target-kb" style="display:block;font-size:12px;font-weight:700;margin-bottom:6px;">목표 최대 용량 (KB)</label>
            <input id="cmp-target-kb" type="number" min="30" max="10240" step="50" value="500" />
          </div>
          <div>
            <label for="cmp-max-w" style="display:block;font-size:12px;font-weight:700;margin-bottom:6px;">최대 가로 해상도 (px)</label>
            <input id="cmp-max-w" type="number" min="300" max="4096" step="100" value="1920" />
          </div>
        </div>
        <div class="field">
          <label for="cmp-format" style="display:block;font-size:12px;font-weight:700;margin-bottom:6px;">출력 포맷</label>
          <select id="cmp-format">
            <option value="image/jpeg" selected>JPG (관공서·이력서 호환성 최상)</option>
            <option value="image/webp">WebP (웹·블로그 최적화 초경량)</option>
          </select>
        </div>
        <div style="display:flex;gap:10px;margin-top:14px;">
          <button type="button" id="cmp-run" class="btn btn-dark" style="flex:1;">목표 용량 재압축</button>
          <button type="button" id="cmp-download" class="btn btn-primary" style="flex:1;">압축 파일 저장</button>
        </div>
      </div>
      <div>
        <div class="kpi-grid">
          <div class="kpi"><div class="kpi-label">원본 용량</div><div id="cmp-orig-size" class="kpi-num">-</div></div>
          <div class="kpi"><div class="kpi-label">압축 후 용량</div><div id="cmp-out-size" class="kpi-num c-emerald">-</div></div>
          <div class="kpi"><div class="kpi-label">절감률 / 해상도</div><div id="cmp-ratio" class="kpi-num c-blue" style="font-size:16px;">-</div></div>
        </div>
        <div class="panel">
          <div id="cmp-status" style="font-size:13px;font-weight:700;color:#1D4ED8;margin-bottom:12px;">이미지를 불러오면 자동으로 목표 용량에 맞춰 압축됩니다.</div>
          <div class="canvas-stage" style="padding:12px;">
            <img id="cmp-preview" alt="압축 결과 미리보기" class="hidden" style="max-height:340px;border-radius:6px;" />
          </div>
        </div>
      </div>
    </div>""",
        "article": """      <h2>일반 압축기 대신 '목표 용량 이진탐색 압축'이 유리한 이유</h2>
      <p>대부분의 무료 이미지 압축 사이트는 고정된 품질(예: 70%)로만 압축하기 때문에 500KB 제한 사이트에 올릴 때 몇 번씩 수동으로 다시 시도해야 합니다. UtilKey 압축기는 브라우저 내부에서 8단계 이진탐색(Binary Search)을 수행해 <strong>지정한 KB 한도를 넘지 않는 선에서 가장 높은 화질 계수</strong>를 자동으로 찾아냅니다.</p>""",
        "faqs": [
            ("목표 용량을 200KB로 했는데 결과 파일이 250KB로 나왔습니다.", "원본 해상도가 4000px 이상으로 매우 큰 경우 최소 품질로도 200KB 이하로 떨어지지 않을 수 있습니다. '최대 가로 해상도'를 1200px 또는 800px로 낮춘 뒤 재압축하면 즉시 목표 용량 아래로 내려갑니다."),
            ("투명 배경 PNG를 JPG로 변환하면 배경이 어떻게 되나요?", "JPG는 투명도를 지원하지 않으므로 투명 영역을 검은색이 아닌 깨끗한 흰색(#FFFFFF)으로 자동 채워 변환합니다."),
            ("블로그·웹사이트 속도 최적화에는 어떤 포맷이 좋나요?", "WebP 포맷을 선택하면 동일 화질 대비 JPG보다 25~35% 더 가벼워 Google Core Web Vitals(LCP) 점수 개선에 유리합니다."),
            ("계약서 스캔본이나 민감한 영수증 사진을 올려도 안전한가요?", "네. 파일이 인터넷으로 전송되지 않고 내 컴퓨터/스마트폰 브라우저 안에서만 압축됩니다."),
        ],
        "script": "  <script>document.addEventListener('DOMContentLoaded', function(){ initImageCompressor(); });</script>",
    },
    {
        "path": "tools/privacy-blur.html",
        "tag": "개인정보 보호 · 로컬",
        "tag_cls": "tag-rose",
        "card_title": "개인정보 이미지 모자이크·블랙마스킹 도구",
        "card_desc": "신분증·통장사본·계약서·카톡 캡처에서 마우스/터치로 드래그해 주민번호·계좌·얼굴을 100% 로컬에서 영구 가림 처리합니다.",
        "title": "개인정보 이미지 모자이크·가리기 무료 도구 (서버 전송 0%) | UtilKey",
        "desc": "신분증 뒷자리, 계좌번호, 전화번호, 얼굴을 외부 서버 전송 없이 브라우저에서 드래그로 즉시 모자이크 또는 블랙박스 마스킹하세요.",
        "body": """    <nav class="breadcrumb"><a href="/">홈</a> / <a href="/tools/">로컬 파일 도구</a> / <span>개인정보 모자이크 도구</span></nav>
    <h1 class="page-title">개인정보 이미지 모자이크·블랙마스킹 도구</h1>
    <p class="page-desc">신분증 사본이나 카톡·계약서 캡처를 절대로 모르는 온라인 편집 서버에 업로드하지 마세요. 브라우저 로컬에서 드래그로 즉시 마스킹하고 PNG로 저장합니다.</p>
    <div class="tool-grid">
      <div class="panel">
        <div id="pb-dropzone" class="dropzone" style="margin-bottom:16px;">
          <div style="font-weight:800;font-size:14px;color:#0F172A;">마스킹할 이미지를 클릭하거나 드래그하세요</div>
          <div style="font-size:12px;color:#64748B;margin-top:4px;">100% 오프라인 로컬 처리 · 외부 전송 0%</div>
          <input id="pb-file" type="file" accept="image/*" class="hidden" />
        </div>
        <div class="field">
          <label for="pb-mode" style="display:block;font-size:13px;font-weight:700;margin-bottom:6px;">가림 방식</label>
          <select id="pb-mode">
            <option value="mosaic" selected>픽셀 모자이크 (자연스러운 블러)</option>
            <option value="black">완전 블랙박스 마스킹 (복원 불가 최고 보안)</option>
          </select>
        </div>
        <div class="field">
          <div class="field-head"><label for="pb-strength">모자이크 블록 강도</label></div>
          <input id="pb-strength" type="range" min="6" max="36" step="2" value="16" />
        </div>
        <div style="display:flex;gap:8px;margin-bottom:10px;">
          <button type="button" id="pb-undo" class="btn btn-secondary" style="flex:1;">실행 취소</button>
          <button type="button" id="pb-clear" class="btn btn-secondary" style="flex:1;">전체 초기화</button>
        </div>
        <button type="button" id="pb-download" class="btn btn-primary" style="width:100%;">마스킹 완료 PNG 저장</button>
        <div id="pb-count" style="margin-top:10px;font-size:12.5px;color:#475569;text-align:center;font-weight:600;">0개 영역</div>
      </div>
      <div class="panel">
        <div style="font-size:13px;font-weight:700;color:#475569;margin-bottom:10px;">작업 영역 (가릴 부분을 마우스나 손가락으로 드래그하세요)</div>
        <div class="canvas-stage" style="padding:10px;">
          <canvas id="pb-canvas" style="cursor:crosshair;max-height:480px;border-radius:6px;"></canvas>
        </div>
      </div>
    </div>""",
        "article": """      <h2>주민등록번호·신분증 사본 가릴 때 모자이크 vs 블랙박스 선택법</h2>
      <p>최근 AI 초해상도 복원 기술 때문에 약한 모자이크나 가우시안 블러로 가린 숫자는 복원 위험이 존재합니다. 주민등록번호 뒷자리, 신용카드 번호, 계좌번호처럼 <strong>절대 노출되면 안 되는 민감 텍스트는 '완전 블랙박스 마스킹'</strong>을 선택해 원본 픽셀 데이터를 완전히 덮어쓰는 것이 보안상 가장 안전합니다. 얼굴이나 배경 차량번호 등 시각적 부드러움이 필요할 때는 블록 강도 16 이상의 픽셀 모자이크를 권장합니다.</p>""",
        "faqs": [
            ("블랙박스로 가린 뒤 PNG로 저장하면 원본 글자가 파일에 남아있나요?", "아니요. HTML5 Canvas에 불투명 단색 픽셀로 완전히 덮어쓴 뒤 새 PNG 비트맵으로 렌더링하므로 레이어나 원본 문자가 전혀 남지 않습니다."),
            ("여러 군데를 한 번에 가릴 수 있나요?", "네. 필요한 만큼 계속 드래그해서 여러 영역을 추가할 수 있으며, 잘못 그렸다면 '실행 취소' 버튼으로 마지막 영역만 지울 수 있습니다."),
            ("스마트폰 터치 화면에서도 드래그가 되나요?", "네. 터치 이벤트를 지원해 모바일에서도 손가락으로 영역을 지정해 바로 가릴 수 있습니다."),
            ("네트워크를 끊고 오프라인에서도 작동하나요?", "페이지가 로드된 이후에는 인터넷 연결을 꺼도 100% 동일하게 마스킹과 저장이 작동합니다."),
        ],
        "script": "  <script>document.addEventListener('DOMContentLoaded', function(){ initPrivacyBlur(); });</script>",
    },
    {
        "path": "tools/invoice-generator.html",
        "tag": "프리랜서·소상공인 필수",
        "tag_cls": "tag-amber",
        "card_title": "무료 견적서·거래명세서 즉시 PDF 발급기",
        "card_desc": "엑셀 서식 없이 브라우저에서 품목·수량·부가세 10%를 자동 합산해 깔끔한 A4 견적서·거래명세서를 10초 만에 PDF로 저장합니다.",
        "title": "무료 견적서·거래명세서 PDF 즉시 발급기 (로그인 없음) | UtilKey",
        "desc": "프리랜서·1인 사업자를 위한 무료 온라인 견적서 및 거래명세서 작성기. 공급가액·부가가치세 자동 계산 후 A4 PDF 저장 및 인쇄 지원.",
        "body": """    <nav class="breadcrumb"><a href="/">홈</a> / <a href="/tools/">로컬 파일 도구</a> / <span>견적서·거래명세서 발급기</span></nav>
    <h1 class="page-title">무료 견적서·거래명세서 즉시 PDF 발급기</h1>
    <p class="page-desc">회원가입도, 엑셀 파일도 필요 없습니다. 거래처 정보와 품목만 입력하면 공급가액·부가세(10%)를 자동 계산해 인쇄/PDF용 깔끔한 A4 문서로 출력합니다.</p>
    <div class="panel" style="margin-bottom:20px;">
      <div style="display:flex;flex-wrap:wrap;justify-content:space-between;align-items:center;gap:12px;margin-bottom:18px;">
        <h2 id="inv-preview-title" style="margin:0;font-size:20px;font-weight:800;letter-spacing:4px;">견 적 서</h2>
        <div style="display:flex;flex-wrap:wrap;gap:8px;">
          <select id="inv-type" style="width:auto;"><option value="quote" selected>견적서 양식</option><option value="statement">거래명세서 양식</option></select>
          <select id="inv-vat-mode" style="width:auto;"><option value="10" selected>부가세 10% 별도</option><option value="0">부가세 없음 (면세/프리랜서)</option></select>
          <button type="button" id="inv-print" class="btn btn-primary">A4 PDF 저장 / 인쇄</button>
        </div>
      </div>
      <div class="grid-2" style="margin-bottom:16px;">
        <div>
          <label for="inv-client" style="display:block;font-size:12px;font-weight:700;margin-bottom:4px;">수신 (거래처 / 고객명)</label>
          <input id="inv-client" type="text" value="(주)샘플클라이언트" />
        </div>
        <div>
          <label for="inv-date" style="display:block;font-size:12px;font-weight:700;margin-bottom:4px;">발행일자</label>
          <input id="inv-date" type="text" placeholder="2026-12-15" />
        </div>
        <div>
          <label for="inv-supplier" style="display:block;font-size:12px;font-weight:700;margin-bottom:4px;">공급자 상호 / 성명</label>
          <input id="inv-supplier" type="text" value="홍길동 스튜디오" />
        </div>
        <div>
          <label for="inv-bizno" style="display:block;font-size:12px;font-weight:700;margin-bottom:4px;">사업자등록번호 (또는 연락처)</label>
          <input id="inv-bizno" type="text" value="123-45-67890" />
        </div>
      </div>
      <div class="table-wrap">
        <table>
          <thead><tr><th>품목명</th><th style="width:95px;">규격/단위</th><th style="width:80px;">수량</th><th style="width:130px;">단가(원)</th><th style="width:120px;">공급가액</th><th style="width:70px;">관리</th></tr></thead>
          <tbody id="inv-rows"></tbody>
        </table>
      </div>
      <div style="display:flex;flex-wrap:wrap;justify-content:space-between;align-items:center;gap:14px;margin-top:14px;">
        <button type="button" id="inv-add-row" class="btn btn-secondary">+ 품목 행 추가</button>
        <div style="text-align:right;font-size:14px;line-height:1.8;">
          공급가액 합계: <strong id="inv-supply" class="tabular">0원</strong> · 부가세: <strong id="inv-vat" class="tabular">0원</strong><br/>
          <span style="font-size:18px;font-weight:800;color:#1D4ED8;">총 합계금액: <span id="inv-grand" class="tabular">0원</span></span>
        </div>
      </div>
      <div style="margin-top:14px;">
        <label for="inv-note" style="display:block;font-size:12px;font-weight:700;margin-bottom:4px;">비고 / 입금 계좌 안내 (선택)</label>
        <input id="inv-note" type="text" placeholder="예: 견적 유효기간 발행일로부터 14일 / 입금계좌: 국민은행 000-00-0000" />
      </div>
    </div>""",
        "article": """      <h2>견적서와 거래명세서, 세금계산서의 실무 차이</h2>
      <p><strong>견적서</strong>는 계약 체결 전 예상 금액을 제안하는 문서이며, <strong>거래명세서</strong>는 실제 납품·용역 완료 내역을 확인하는 문서입니다. 두 문서 모두 법적 적격증빙(세금계산서) 자체를 대체하지는 않지만, 거래 조건 분쟁을 예방하고 정산 내역을 명확히 남기는 필수 실무 서류입니다. 모든 입력 내용은 브라우저에서만 처리되며 서버에 저장되지 않습니다.</p>""",
        "faqs": [
            ("PDF 파일로 저장하려면 어떻게 하나요?", "상단 'A4 PDF 저장 / 인쇄' 버튼을 누른 뒤 새 창의 인쇄 다이얼로그에서 대상을 'PDF로 저장'으로 선택하면 깔끔한 A4 PDF가 즉시 저장됩니다."),
            ("3.3% 프리랜서나 면세사업자는 부가세를 어떻게 설정하나요?", "상단 드롭다운에서 '부가세 없음 (면세/프리랜서)'을 선택하면 부가세 0원으로 공급가액이 그대로 총 합계금액에 반영됩니다."),
            ("입력한 거래처 정보나 계좌번호가 서버에 남지 않나요?", "네. 어떠한 거래 정보도 외부 서버로 전송되지 않으며 브라우저 탭을 닫으면 즉시 삭제됩니다."),
            ("품목을 여러 개 추가할 수 있나요?", "'+ 품목 행 추가' 버튼으로 원하는 만큼 항목을 추가하고 개별 삭제할 수 있습니다."),
        ],
        "script": "  <script src=\"/assets/invoice-tool.js\"></script>\n  <script>document.addEventListener('DOMContentLoaded', function(){ initInvoiceGenerator(); });</script>",
    },
]
