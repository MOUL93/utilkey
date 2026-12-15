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
          <div style="font-weight:800;font-size:14px;color:#111315;">사진을 클릭하거나 여기로 드래그하세요</div>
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
      <p>저장한 JPG 파일 용량을 500KB 이하 등 특정 수치로 정확히 맞추고 싶다면 <a href="/tools/image-compressor" style="color:#0052FF;text-decoration:underline;">목표 용량 이미지 압축기</a>를 함께 사용해 보세요.</p>""",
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
          <div style="font-weight:800;font-size:14px;color:#111315;">압축할 이미지를 클릭하거나 드래그하세요</div>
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
          <div id="cmp-status" style="font-size:13px;font-weight:700;color:#0052FF;margin-bottom:12px;">이미지를 불러오면 자동으로 목표 용량에 맞춰 압축됩니다.</div>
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
        "tag": "신분증·서류 안전 제출",
        "tag_cls": "tag-rose",
        "card_title": "신분증 모자이크 + 제출용 대각선 워터마크 도구",
        "card_desc": "신분증·통장사본·계약서에서 주민번호·계좌를 로컬에서 영구 가림 처리하고 'OO은행 대출 제출용' 대각선 도용 방지 워터마크를 한 번에 입힙니다.",
        "title": "신분증 모자이크 & 제출용 워터마크 무료 도구 (서버 전송 0% 오프라인) | UtilKey",
        "desc": "신분증 뒷자리·계좌번호를 외부 서버 전송 없이 브라우저 로컬에서 블랙박스/모자이크 가리고, 대출·계약·입사 제출용 대각선 도용 방지 워터마크를 즉시 삽입하세요.",
        "body": """    <nav class="breadcrumb"><a href="/">홈</a> / <a href="/tools/">로컬 파일 도구</a> / <span>신분증 모자이크·제출용 워터마크</span></nav>
    <h1 class="page-title">신분증 모자이크 + 제출용 대각선 워터마크 도구</h1>
    <p class="page-desc">대출·부동산·입사 서류용 신분증과 통장사본을 절대로 외부 서버에 올리지 마세요. 브라우저 메모리에서 주민번호 뒷자리를 영구 마스킹하고 도용 방지 워터마크까지 10초 만에 입혀 저장합니다.</p>
    <div id="uk-offline-badge" class="offline-pill"><span class="live-dot"></span>로컬 엔진 준비 완료 · 서버 전송 <strong>0 Bytes</strong> (지금 와이파이를 꺼도 작동합니다)</div>
    <div class="tool-grid">
      <div class="panel">
        <div id="pb-dropzone" class="dropzone" style="margin-bottom:16px;">
          <div style="font-weight:800;font-size:14px;color:#111315;">신분증·서류 이미지를 클릭하거나 드래그하세요</div>
          <div style="font-size:12px;color:#6B7280;margin-top:4px;">100% 브라우저 로컬 처리 · 원본 서버 업로드 0%</div>
          <input id="pb-file" type="file" accept="image/*" class="hidden" />
        </div>
        <div class="field">
          <label for="pb-mode" style="display:block;font-size:13px;font-weight:700;margin-bottom:6px;">1단계 · 개인정보 가림 방식</label>
          <select id="pb-mode">
            <option value="black" selected>완전 블랙박스 마스킹 (AI 복원 불가 · 신분증 추천)</option>
            <option value="mosaic">픽셀 모자이크 (얼굴·배경·차량번호 추천)</option>
          </select>
        </div>
        <div class="field">
          <div class="field-head"><label for="pb-strength">모자이크 블록 강도</label></div>
          <input id="pb-strength" type="range" min="6" max="36" step="2" value="18" />
        </div>
        <div class="field" style="padding-top:12px;border-top:1px solid #E5E7EB;">
          <label for="pb-wm-text" style="display:block;font-size:13px;font-weight:700;margin-bottom:6px;">2단계 · 도용 방지 대각선 워터마크 (선택)</label>
          <div class="preset-bar" style="margin-bottom:8px;">
            <button type="button" class="preset-chip pb-wm-preset" data-wm="OO은행 대출 심사 제출용 · 타 용도 사용 금지">대출 제출용</button>
            <button type="button" class="preset-chip pb-wm-preset" data-wm="부동산 임대차 계약 확인용 · 복사 금지">부동산 계약용</button>
            <button type="button" class="preset-chip pb-wm-preset" data-wm="입사·채용 서류 제출용 · 타 용도 사용 금지">입사 서류용</button>
            <button type="button" class="preset-chip pb-wm-preset" data-wm="관공서 민원 제출용 · 타 용도 사용 금지">관공서 민원용</button>
            <button type="button" class="preset-chip pb-wm-preset" data-wm="">없음</button>
          </div>
          <input id="pb-wm-text" type="text" placeholder="예: OO은행 대출 제출용 · 타 용도 사용 금지" value="" />
          <div class="field-row" style="margin-top:10px;">
            <div>
              <label for="pb-wm-opacity" style="display:block;font-size:12px;font-weight:600;color:#6B7280;margin-bottom:4px;">워터마크 진하기</label>
              <input id="pb-wm-opacity" type="range" min="10" max="55" step="3" value="26" />
            </div>
            <div>
              <label for="pb-wm-color" style="display:block;font-size:12px;font-weight:600;color:#6B7280;margin-bottom:4px;">글자 색상</label>
              <input id="pb-wm-color" type="color" value="#111315" style="height:36px;padding:3px;" />
            </div>
          </div>
          <label style="display:flex;align-items:center;gap:7px;font-size:12.5px;color:#374151;margin-top:10px;cursor:pointer;">
            <input id="pb-wm-date" type="checkbox" checked style="width:auto;" />
            워터마크 끝에 오늘 날짜 자동 표기 (예: 2026-12-15)
          </label>
        </div>
        <div style="display:flex;gap:8px;margin-bottom:10px;">
          <button type="button" id="pb-undo" class="btn btn-secondary" style="flex:1;">마지막 가림 취소</button>
          <button type="button" id="pb-clear" class="btn btn-secondary" style="flex:1;">전체 초기화</button>
        </div>
        <button type="button" id="pb-download" class="btn btn-primary" style="width:100%;">안전 제출용 PNG 저장</button>
        <div id="pb-count" style="margin-top:10px;font-size:12.5px;color:#6B7280;text-align:center;font-weight:600;">0개 영역</div>
      </div>
      <div class="panel">
        <div style="font-size:13px;font-weight:700;color:#374151;margin-bottom:10px;">작업 영역 (주민번호 뒷자리·계좌번호 위를 마우스나 손가락으로 드래그하세요)</div>
        <div class="canvas-stage" style="padding:10px;">
          <canvas id="pb-canvas" style="cursor:crosshair;max-height:500px;border-radius:6px;"></canvas>
        </div>
        <div class="cluster-strip" style="margin-top:14px;">
          <a href="/tools/image-compressor" class="cluster-link">
            <span class="cluster-kicker">다음 단계 · 용량 맞춤</span>
            <span class="cluster-title">제출용 이미지 200KB·500KB 압축하기 →</span>
            <span class="cluster-sub">정부24·채용사이트 업로드 용량 제한 즉시 맞추기</span>
          </a>
          <a href="/tools/pdf-merger-splitter" class="cluster-link">
            <span class="cluster-kicker">다음 단계 · 서류 합치기</span>
            <span class="cluster-title">통장사본·계약서 PDF 로컬 합치기 →</span>
            <span class="cluster-sub">회사 보안망에서도 전송 0%로 PDF 병합</span>
          </a>
        </div>
      </div>
    </div>""",
        "article": """      <h2>신분증 사본 제출 시 필수 보안 2단계: 블랙박스 마스킹 + 제출용 워터마크</h2>
      <p>최근 AI 초해상도 복원 기술 때문에 약한 모자이크나 가우시안 블러로 가린 숫자는 복원 위험이 존재합니다. 주민등록번호 뒷자리, 운전면허번호, 계좌번호처럼 <strong>절대 노출되면 안 되는 민감 텍스트는 '완전 블랙박스 마스킹'</strong>을 선택해 원본 픽셀 데이터를 완전히 덮어쓰는 것이 가장 안전합니다.</p>
      <p>또한 신분증 사본이 다른 대출·휴대폰 개통 등에 악용되는 것을 막으려면 <strong>"OO은행 대출 심사 제출용 · 타 용도 사용 금지 (제출일자)"</strong> 형태의 반투명 대각선 워터마크를 함께 입혀 보내는 것이 금융감독원 권장 실무입니다. UtilKey는 모든 처리를 기기 내 HTML5 Canvas로만 수행하므로 페이지를 연 뒤 와이파이·데이터를 꺼도 100% 동일하게 작동합니다.</p>""",
        "faqs": [
            ("정말 외부 서버로 신분증 이미지가 전송되지 않나요?", "네. 브라우저 개발자도구(Network 탭)에서 확인하거나 지금 바로 와이파이·비행기 모드를 켠 상태에서도 마스킹, 워터마크 삽입, PNG 저장이 100% 동일하게 작동합니다."),
            ("블랙박스로 가린 뒤 PNG로 저장하면 원본 글자가 파일에 남아있나요?", "아니요. HTML5 Canvas에 불투명 단색 픽셀로 완전히 덮어쓴 뒤 새 PNG 비트맵으로 렌더링하므로 레이어나 원본 문자가 전혀 복원되지 않습니다."),
            ("대각선 워터마크 문구만 넣고 마스킹은 안 해도 되나요?", "네. 드래그 가림 없이 워터마크 문구만 입력하거나 프리셋 버튼을 누른 뒤 바로 저장하면 제출용 워터마크만 입혀진 PNG가 생성됩니다."),
            ("스마트폰에서도 주민번호 가리기와 워터마크 삽입이 되나요?", "네. 모바일 터치 드래그를 완벽 지원해 스마트폰 카메라로 찍은 신분증도 앱 설치 없이 10초 만에 안전 제출용으로 저장할 수 있습니다."),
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
          <span style="font-size:18px;font-weight:800;color:#0052FF;">총 합계금액: <span id="inv-grand" class="tabular">0원</span></span>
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
        "script": "  <script src=\"/assets/invoice-tool.js?v=20261215d\"></script>\n  <script>document.addEventListener('DOMContentLoaded', function(){ initInvoiceGenerator(); });</script>",
    },
    {
        "path": "tools/pdf-merger-splitter.html",
        "tag": "PDF 로컬 병합·분할",
        "tag_cls": "tag-rose",
        "card_title": "100% 로컬 PDF 합치기·페이지 추출기 (서버 전송 0%)",
        "card_desc": "계약서·이력서·증빙 PDF를 외부 서버에 올리지 않고 브라우저 메모리에서 즉시 하나로 합치거나 원하는 페이지만 추출합니다.",
        "title": "무료 PDF 합치기·페이지 분할기 (서버 업로드 없는 100% 로컬) | UtilKey",
        "desc": "민감한 PDF 문서를 서버에 전송하지 않고 내 브라우저에서 안전하게 PDF 병합(합치기) 및 원하는 페이지 범위 추출(분할)을 수행하세요.",
        "body": """    <nav class="breadcrumb"><a href="/">홈</a> / <a href="/tools/">로컬 파일 도구</a> / <span>PDF 합치기·분할기</span></nav>
    <h1 class="page-title">100% 로컬 PDF 합치기 &amp; 페이지 추출기</h1>
    <p class="page-desc">재직증명서, 통장사본, 계약서 PDF를 해외 무료 변환 서버에 올리지 마세요. pdf-lib 엔진이 오직 내 브라우저 메모리에서만 즉시 병합·분할합니다.</p>
    <div class="grid-2" style="margin-bottom:20px;">
      <div class="panel">
        <h2 style="margin:0 0 12px;font-size:17px;font-weight:800;">1. 여러 PDF 하나로 합치기 (Merge)</h2>
        <div id="pdf-merge-zone" class="dropzone" style="margin-bottom:14px;">
          <div style="font-weight:800;font-size:14px;">합칠 PDF 파일들을 클릭하거나 드래그하세요</div>
          <div style="font-size:12px;color:#64748B;margin-top:4px;">다중 선택 가능 · 추가한 순서대로 병합</div>
          <input id="pdf-merge-files" type="file" accept="application/pdf,.pdf" multiple class="hidden" />
        </div>
        <div id="pdf-merge-list" style="margin-bottom:14px;"></div>
        <div style="display:flex;gap:8px;">
          <button type="button" id="pdf-merge-run" class="btn btn-primary" style="flex:1;">PDF 하나로 합치기</button>
          <button type="button" id="pdf-merge-clear" class="btn btn-secondary">비우기</button>
        </div>
        <div id="pdf-merge-status" style="margin-top:10px;font-size:12.5px;font-weight:700;color:#0052FF;"></div>
      </div>
      <div class="panel">
        <h2 style="margin:0 0 12px;font-size:17px;font-weight:800;">2. 원하는 페이지만 추출하기 (Split)</h2>
        <div id="pdf-split-zone" class="dropzone" style="margin-bottom:14px;">
          <div style="font-weight:800;font-size:14px;">분할할 PDF 파일 1개를 선택하세요</div>
          <div style="font-size:12px;color:#64748B;margin-top:4px;">100% 로컬 메모리 처리 · 파일 크기 제한 없음</div>
          <input id="pdf-split-file" type="file" accept="application/pdf,.pdf" class="hidden" />
        </div>
        <div class="field">
          <label for="pdf-split-range" style="display:block;font-size:12.5px;font-weight:700;margin-bottom:6px;">추출할 페이지 범위 (쉼표·하이픈 지원)</label>
          <input id="pdf-split-range" type="text" value="1-3" placeholder="예: 1-3, 5, 8-10" />
        </div>
        <button type="button" id="pdf-split-run" class="btn btn-dark" style="width:100%;">지정 페이지 PDF 추출</button>
        <div id="pdf-split-status" style="margin-top:10px;font-size:12.5px;font-weight:700;color:#047857;"></div>
      </div>
    </div>""",
        "article": """      <h2>서버 업로드 방식 PDF 사이트와 UtilKey 로컬 처리의 보안 차이</h2>
      <p>일반 무료 PDF 변환 사이트는 사용자가 선택한 계약서·소득금액증명원·이력서를 외부 클라우드 서버로 전송해 처리합니다. 반면 UtilKey PDF 병합·분할기는 오픈소스 <code>pdf-lib</code> 엔진을 브라우저에서 직접 구동하므로, <strong>네트워크 업로드 트래픽이 0바이트</strong>이며 회사 보안 문서나 개인 신원 서류도 안심하고 편집할 수 있습니다.</p>""",
        "faqs": [
            ("비밀번호가 걸린 PDF도 합치거나 나눌 수 있나요?", "암호화된 보안 PDF는 브라우저에서 복호화할 수 없으므로 먼저 암호를 해제한 PDF 파일을 사용해 주세요."),
            ("합칠 수 있는 파일 개수나 용량 제한이 있나요?", "서버 제한은 전혀 없으며 내 PC·스마트폰 브라우저가 감당할 수 있는 메모리 범위 내에서 수십 개 PDF도 무료로 합칠 수 있습니다."),
            ("원본 PDF의 텍스트 선택이나 벡터 품질이 깨지지 않나요?", "이미지로 재렌더링하지 않고 PDF 페이지 객체 자체를 그대로 복사하므로 텍스트 검색과 고해상도 인쇄 품질이 100% 유지됩니다."),
            ("모바일 아이폰·안드로이드에서도 작동하나요?", "네. 모바일 파일 앱에서 PDF를 선택해 바로 병합·추출한 뒤 저장할 수 있습니다."),
        ],
        "script": '  <script src="https://cdn.jsdelivr.net/npm/pdf-lib@1.17.1/dist/pdf-lib.min.js"></script>\n  <script src="/assets/pdf-qr-tools.js?v=20261215d"></script>\n  <script>document.addEventListener("DOMContentLoaded", function(){ initPdfTools(); });</script>',
    },
    {
        "path": "tools/qr-code-generator.html",
        "tag": "평생 만료 없음 · SVG/PNG",
        "tag_cls": "tag-indigo",
        "card_title": "무료 영구 QR코드 생성기 (만료 없음 · 고해상도 PNG/SVG)",
        "card_desc": "유료 만료 함정(동적 리다이렉트) 없는 100% 정적 영구 QR코드를 URL·텍스트·Wi-Fi용으로 즉시 생성하고 PNG·벡터 SVG로 저장합니다.",
        "title": "무료 영구 QR코드 생성기 (만료 없음 · PNG/SVG 다운로드) | UtilKey",
        "desc": "중간 추적 링크나 기간 만료 없이 평생 작동하는 고해상도 정적 QR코드를 브라우저에서 즉시 만들고 PNG·SVG 벡터로 다운로드하세요.",
        "body": """    <nav class="breadcrumb"><a href="/">홈</a> / <a href="/tools/">로컬 파일 도구</a> / <span>영구 QR코드 생성기</span></nav>
    <h1 class="page-title">무료 영구 QR코드 생성기 (만료 없음 · PNG / SVG)</h1>
    <p class="page-desc">일부 무료 QR 사이트처럼 14일 뒤 결제창이 뜨는 추적 리다이렉트 링크를 끼워 넣지 않습니다. 입력한 주소 그대로 인코딩해 평생 영구 작동하는 순수 정적 QR코드를 만듭니다.</p>
    <div class="tool-grid">
      <div class="panel">
        <div class="field">
          <label for="qr-text" style="display:block;font-size:13px;font-weight:700;margin-bottom:6px;">QR코드에 담을 URL 또는 텍스트</label>
          <input id="qr-text" type="text" value="https://utilkey.com" placeholder="https://example.com 또는 WIFI:T:WPA;S:네트워크;P:비밀번호;;" />
        </div>
        <div class="field">
          <label for="qr-size" style="display:block;font-size:13px;font-weight:700;margin-bottom:6px;">출력 해상도 (PNG 기준)</label>
          <select id="qr-size">
            <option value="300">300 × 300 px (웹/명함용)</option>
            <option value="500" selected>500 × 500 px (일반 인쇄/포스터)</option>
            <option value="1000">1000 × 1000 px (고해상도 배너)</option>
          </select>
        </div>
        <div class="field-row" style="margin-bottom:18px;">
          <div><label for="qr-fg" style="display:block;font-size:12px;font-weight:700;margin-bottom:6px;">전경(코드) 색상</label><input id="qr-fg" type="color" value="#111315" style="height:40px;padding:4px;" /></div>
          <div><label for="qr-bg" style="display:block;font-size:12px;font-weight:700;margin-bottom:6px;">배경 색상</label><input id="qr-bg" type="color" value="#FFFFFF" style="height:40px;padding:4px;" /></div>
        </div>
        <div style="display:flex;gap:10px;">
          <button type="button" id="qr-dl-png" class="btn btn-primary" style="flex:1;">PNG 다운로드</button>
          <button type="button" id="qr-dl-svg" class="btn btn-dark" style="flex:1;">벡터 SVG 저장</button>
        </div>
      </div>
      <div class="panel" style="display:flex;flex-direction:column;align-items:center;justify-content:center;min-height:320px;">
        <canvas id="qr-canvas" style="max-width:280px;height:auto;border:1px solid #E2E8F0;border-radius:12px;padding:8px;background:#fff;"></canvas>
        <div style="margin-top:12px;font-size:12.5px;color:#475569;font-weight:600;">스캔 테스트 완료 · 100% 영구 정적 QR코드</div>
      </div>
    </div>""",
        "article": """      <h2>정적(Static) QR코드 vs 동적(Dynamic) QR코드의 결정적 차이</h2>
      <p>전단지·명함·메뉴판에 인쇄한 QR코드가 몇 주 뒤 갑자기 "구독을 결제하세요" 화면으로 바뀌는 이유는 무료 사이트가 중간 단축 URL을 끼워 넣은 <strong>동적 QR코드</strong>를 발급했기 때문입니다. UtilKey가 만드는 QR코드는 원본 URL을 직접 비트맵/SVG로 인코딩하는 <strong>순수 정적 QR코드</strong>이므로 UtilKey 사이트와 무관하게 영원히 작동합니다.</p>""",
        "faqs": [
            ("정말 평생 무료이고 스캔 횟수 제한도 없나요?", "네. 중간 서버를 거치지 않고 입력한 주소 자체가 QR 패턴에 직접 담기므로 만료 기간과 스캔 횟수 제한이 원천적으로 존재하지 않습니다."),
            ("인쇄물(명함·현수막)에는 PNG와 SVG 중 어떤 걸 쓰면 좋나요?", "확대해도 픽셀이 전혀 깨지지 않는 벡터 포맷인 'SVG'를 다운로드해 일러스트레이터·피그마·캔바에 올리는 것을 권장합니다."),
            ("와이파이(Wi-Fi) 자동 접속 QR코드는 어떻게 만드나요?", "입력창에 WIFI:T:WPA;S:와이파이이름;P:비밀번호;; 형식으로 입력하면 스마트폰 카메라로 찍자마자 자동 연결되는 Wi-Fi QR코드가 생성됩니다."),
            ("어두운 배경에 밝은 QR코드를 써도 인식이 잘 되나요?", "일부 구형 카메라 앱은 반전 QR코드 인식이 느릴 수 있으므로, 가급적 밝은 배경(흰색) + 어두운 전경색(검정/네이비) 조합을 추천합니다."),
        ],
        "script": '  <script src="https://cdn.jsdelivr.net/npm/qrcode-generator@1.4.4/qrcode.min.js"></script>\n  <script src="/assets/pdf-qr-tools.js?v=20261215d"></script>\n  <script>document.addEventListener("DOMContentLoaded", function(){ initQrGenerator(); });</script>',
    },
]
