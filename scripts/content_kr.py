"""Korean 2026 & 2027 Finance, Tax & Wage Calculator Pages (7 High-CPC Tools, Zero Duplicate Boilerplate)."""

KR_PAGES = [
    {
        "path": "kr/minimum-wage.html",
        "tag": "2027 시즌 선점",
        "tag_cls": "tag-blue",
        "card_title": "2027 최저임금·주휴수당 실수령액 계산기",
        "card_desc": "2026년(10,320원) vs 2027년(10,700원) 시급 인상분과 주휴수당·4대보험 공제 후 실수령액을 즉시 비교합니다.",
        "title": "2027년 최저임금·주휴수당 실수령액 계산기 (2026 vs 2027 비교) | UtilKey",
        "desc": "2027년 최저시급 10,700원(월 2,236,300원) 기준 주 근무시간별 주휴수당, 4대보험 공제액, 실수령액을 2026년과 실시간 비교합니다.",
        "body": """    <nav class="breadcrumb"><a href="/">홈</a> / <a href="/kr/">한국 세무·급여</a> / <span>2027 최저임금·주휴수당 계산기</span></nav>
    <h1 class="page-title">2027년 최저임금·주휴수당 실수령액 계산기</h1>
    <p class="page-desc">2026년 최저시급 10,320원에서 2027년 10,700원(+3.7%)으로 인상될 때 내 주당 근무시간 기준 월급·주휴수당·4대보험 공제 후 실수령액 차이를 계산합니다.</p>
    <div class="tool-grid">
      <div class="panel">
        <div class="year-switch" role="group" aria-label="적용 연도">
          <button type="button" class="year-btn active" data-yr="2027">2027년 (10,700원)</button>
          <button type="button" class="year-btn" data-yr="2026">2026년 (10,320원)</button>
        </div>
        <div class="field">
          <div class="field-head"><label for="mw-hours">주당 소정근로시간</label><span id="mw-hours-val" class="field-val">40시간</span></div>
          <input id="mw-hours" type="range" min="5" max="40" step="1" value="40" />
        </div>
        <div class="field">
          <div class="field-head"><label for="mw-hourly">적용 시급 (0 입력 시 법정 최저시급)</label><span id="mw-hourly-val" class="field-val">10,700원</span></div>
          <input id="mw-hourly" type="number" min="0" max="100000" step="10" value="0" />
        </div>
        <div class="field">
          <label for="mw-ins" style="display:block;font-size:13px;font-weight:700;margin-bottom:6px;">4대보험·세금 공제 적용</label>
          <select id="mw-ins">
            <option value="yes" selected>4대보험 + 간이세액 공제 (일반 근로자)</option>
            <option value="no">공제 미적용 (세전 급여만 확인)</option>
          </select>
        </div>
      </div>
      <div>
        <div class="kpi-grid">
          <div class="kpi"><div class="kpi-label">예상 월 세전 급여</div><div id="mw-gross" class="kpi-num c-blue">-</div><div id="mw-hours-mo" class="kpi-sub">-</div></div>
          <div class="kpi"><div class="kpi-label">예상 월 실수령액</div><div id="mw-net" class="kpi-num c-emerald">-</div><div id="mw-ded" class="kpi-sub">-</div></div>
          <div class="kpi"><div class="kpi-label">월 포함 주휴수당</div><div id="mw-hol" class="kpi-num c-indigo">-</div><div id="mw-diff26" class="kpi-sub">-</div></div>
        </div>
        <div class="chart-box">
          <div class="chart-title">2026년 vs 2027년 동일 근무시간 세전·실수령 비교 (만 원)</div>
          <div id="chart-mw" class="chart-svg-wrap"></div>
        </div>
      </div>
    </div>""",
        "article": """      <h2>2026년 vs 2027년 최저임금 및 공제 요율 핵심 변화</h2>
      <p>2027년 법정 최저시급은 <strong>10,700원</strong>으로 2026년(10,320원) 대비 380원(+3.7%) 인상되었습니다. 주 40시간 풀타임 근로자(주휴시간 포함 월 209시간 기준)의 월 환산액은 2,156,880원에서 <strong>2,236,300원</strong>으로 월 79,420원 증가합니다. 다만 같은 해 장기요양보험료율이 건강보험료의 13.14%에서 13.90%로 소폭 조정되므로, 4대보험 가입 근로자는 세전 인상분과 세후 실수령 증가분을 함께 확인해야 합니다.</p>
      <div class="table-wrap">
        <table>
          <thead><tr><th>구분 (주 근무시간)</th><th>주휴수당 여부</th><th>2026년 월 세전</th><th>2027년 월 세전</th><th>월 인상 차액</th></tr></thead>
          <tbody>
            <tr><td>주 14시간 (초단시간)</td><td>미발생</td><td>627,797원</td><td>650,913원</td><td>+23,116원</td></tr>
            <tr><td>주 15시간 (최소 기준)</td><td>발생 (주 3시간)</td><td>807,168원</td><td>836,888원</td><td>+29,720원</td></tr>
            <tr><td>주 25시간 (파트타임)</td><td>발생 (주 5시간)</td><td>1,345,280원</td><td>1,394,813원</td><td>+49,533원</td></tr>
            <tr><td>주 40시간 (209시간)</td><td>발생 (주 8시간)</td><td>2,156,880원</td><td>2,236,300원</td><td>+79,420원</td></tr>
          </tbody>
        </table>
      </div>
      <h2>주휴수당 발생 조건과 '주 15시간' 구간 주의점</h2>
      <p>근로기준법상 주휴수당은 ① 1주 소정근로시간이 <strong>15시간 이상</strong>이고, ② 소정근로일을 개근했을 때 발생합니다. 주 14시간 근무에서 주 15시간으로 1시간만 늘어나도 3시간분 주휴수당이 추가로 붙어 실질 시급이 약 20% 점프합니다. 반대로 1주 15시간 미만 초단시간 근로자는 주휴수당과 퇴직금, 연차휴가 대상에서 제외되므로 알바 계약서 작성 전 소정근로시간을 반드시 확인해야 합니다.</p>""",
        "faqs": [
            ("주 15시간 이상 일했는데 하루 결근하면 주휴수당을 못 받나요?", "네. 주휴수당은 해당 주의 소정근로일을 개근해야 발생합니다. 단, 지각이나 조퇴는 결근이 아니므로 주휴수당이 그대로 지급됩니다."),
            ("월 209시간은 어떻게 계산된 숫자인가요?", "주 40시간 + 주휴 8시간 = 주 48시간에 연평균 월 주수(365일 ÷ 7일 ÷ 12개월 ≈ 4.345주)를 곱하면 208.57시간이 나오며, 이를 올림한 209시간을 법정 월 소정근로시간 기준으로 사용합니다."),
            ("2027년 건강보험료와 장기요양보험료는 얼마나 공제되나요?", "2027년 건강보험료율은 7.19%(근로자 부담 3.595%)로 동결되었고, 장기요양보험료율은 건강보험료의 13.90%(소득 대비 근로자 약 0.50%)가 적용됩니다."),
            ("수습기간에는 최저임금의 90%만 줄 수 있나요?", "1년 이상 근로계약을 체결한 경우 수습 시작일부터 최대 3개월까지 최저임금의 90%(2027년 기준 9,630원) 지급이 가능합니다. 단, 단순노무종사 직종과 1년 미만 계약직은 수습 감액이 불법입니다."),
        ],
        "script": """  <script>
    (function(){
      var curYear = 2027;
      function run(){
        var hrs = +document.getElementById('mw-hours').value;
        var ov = +document.getElementById('mw-hourly').value || 0;
        var ins = document.getElementById('mw-ins').value === 'yes';
        var r = calcMinimumWage(hrs, ov, ins, curYear);
        var r26 = calcMinimumWage(hrs, ov, ins, 2026);
        var r27 = calcMinimumWage(hrs, ov, ins, 2027);
        document.getElementById('mw-hours-val').textContent = hrs + '시간' + (hrs >= 15 ? ' (주휴 포함)' : ' (주휴 없음)');
        document.getElementById('mw-hourly-val').textContent = fmtKRW(r.hourly);
        document.getElementById('mw-gross').textContent = fmtKRW(r.monthlyGross);
        document.getElementById('mw-hours-mo').textContent = '월 유급 ' + r.monthlyHours + '시간 기준';
        document.getElementById('mw-net').textContent = fmtKRW(r.monthlyNet);
        document.getElementById('mw-ded').textContent = '예상 공제 ' + fmtKRW(r.totalDeduction);
        document.getElementById('mw-hol').textContent = r.hasHolidayAllowance ? fmtKRW(r.weeklyHolidayMonthly) : '0원 (15시간 미만)';
        var diff = r27.monthlyNet - r26.monthlyNet;
        document.getElementById('mw-diff26').textContent = '2026 대비 실수령 ' + (diff >= 0 ? '+' : '') + fmtKRW(diff);
        UtilCharts.renderBar('chart-mw', [
          { label: '2026 세전', value: r26.monthlyGross/10000, display: Math.round(r26.monthlyGross/10000)+'만', color: '#94A3B8' },
          { label: '2027 세전', value: r27.monthlyGross/10000, display: Math.round(r27.monthlyGross/10000)+'만', color: '#1D4ED8' },
          { label: '2026 실수령', value: r26.monthlyNet/10000, display: Math.round(r26.monthlyNet/10000)+'만', color: '#64748B' },
          { label: '2027 실수령', value: r27.monthlyNet/10000, display: Math.round(r27.monthlyNet/10000)+'만', color: '#047857' }
        ], { ariaLabel: '2026 vs 2027 최저임금 비교' });
      }
      document.querySelectorAll('.year-btn').forEach(function(b){
        b.addEventListener('click', function(){
          curYear = +b.dataset.yr;
          document.querySelectorAll('.year-btn').forEach(function(x){ x.classList.toggle('active', x === b); });
          run();
        });
      });
      ['mw-hours','mw-hourly','mw-ins'].forEach(function(id){
        document.getElementById(id).addEventListener('input', run);
        document.getElementById(id).addEventListener('change', run);
      });
      run();
    })();
  </script>""",
    },
    {
        "path": "kr/year-end-card-tax.html",
        "tag": "연말정산 시즌",
        "tag_cls": "tag-emerald",
        "card_title": "2027 연말정산 카드·연금 환급 시뮬레이터",
        "card_desc": "총급여 25% 문턱, 신용(15%)·체크(30%)·전통시장(40%), 자녀 수별 한도 상향과 연금저축·IRP 세액공제를 한 번에 계산합니다.",
        "title": "연말정산 신용카드·체크카드·IRP 환급 시뮬레이터 (2026·2027) | UtilKey",
        "desc": "총급여 25% 초과 기준과 신용카드 15%, 체크카드 30%, 전통시장 40%, 자녀 수별 공제 한도 상향 및 IRP 세액공제 환급액을 시뮬레이션합니다.",
        "body": """    <nav class="breadcrumb"><a href="/">홈</a> / <a href="/kr/">한국 세무·급여</a> / <span>연말정산 카드·연금 시뮬레이터</span></nav>
    <h1 class="page-title">연말정산 신용·체크카드 &amp; IRP 환급 시뮬레이터</h1>
    <p class="page-desc">총급여의 25% 사용 문턱을 넘긴 뒤 신용카드·체크카드·전통시장 비중과 연금저축·IRP 납입액에 따라 실제 줄어드는 세금을 추정합니다.</p>
    <div class="tool-grid">
      <div class="panel">
        <div class="field">
          <div class="field-head"><label for="ye-sal">연간 총급여 (세전)</label><span id="ye-sal-val" class="field-val">5,500만 원</span></div>
          <input id="ye-sal" type="range" min="2500" max="15000" step="100" value="5500" />
        </div>
        <div class="field">
          <div class="field-head"><label for="ye-cc">연간 신용카드 사용액 (15%)</label><span id="ye-cc-val" class="field-val">1,500만 원</span></div>
          <input id="ye-cc" type="range" min="0" max="6000" step="50" value="1500" />
        </div>
        <div class="field">
          <div class="field-head"><label for="ye-dc">연간 체크카드·현금영수증 (30%)</label><span id="ye-dc-val" class="field-val">800만 원</span></div>
          <input id="ye-dc" type="range" min="0" max="4000" step="50" value="800" />
        </div>
        <div class="field">
          <div class="field-head"><label for="ye-mt">전통시장·대중교통 (40%)</label><span id="ye-mt-val" class="field-val">200만 원</span></div>
          <input id="ye-mt" type="range" min="0" max="1500" step="20" value="200" />
        </div>
        <div class="field-row">
          <div>
            <label for="ye-kids" style="display:block;font-size:12px;font-weight:700;margin-bottom:6px;">20세 이하 자녀 수</label>
            <select id="ye-kids"><option value="0" selected>무자녀</option><option value="1">1명 (+50만 한도)</option><option value="2">2명 이상 (+100만 한도)</option></select>
          </div>
          <div>
            <label for="ye-irp" style="display:block;font-size:12px;font-weight:700;margin-bottom:6px;">연금저축·IRP 납입 (만원)</label>
            <input id="ye-irp" type="number" min="0" max="900" step="50" value="400" />
          </div>
        </div>
      </div>
      <div>
        <div class="kpi-grid">
          <div class="kpi"><div class="kpi-label">총 예상 절세(환급)액</div><div id="ye-total" class="kpi-num c-emerald">-</div><div id="ye-rate" class="kpi-sub">-</div></div>
          <div class="kpi"><div class="kpi-label">카드 소득공제 절세</div><div id="ye-card-save" class="kpi-num c-blue">-</div><div id="ye-thresh" class="kpi-sub">-</div></div>
          <div class="kpi"><div class="kpi-label">연금·IRP 세액공제</div><div id="ye-irp-save" class="kpi-num c-indigo">-</div><div id="ye-cap" class="kpi-sub">-</div></div>
        </div>
        <div class="chart-box">
          <div class="chart-title">항목별 예상 절세 기여도 (만 원)</div>
          <div id="chart-ye" class="chart-svg-wrap"></div>
        </div>
      </div>
    </div>""",
        "article": """      <h2>신용카드 vs 체크카드 '황금비율' 공식의 핵심 원리</h2>
      <p>연말정산 카드 소득공제는 연간 사용액 합계가 <strong>총급여의 25%를 초과하는 금액</strong>부터 시작합니다. 국세청 산정 순서상 공제율이 가장 낮은 신용카드(15%) 사용분이 25% 문턱을 먼저 채우고, 그 초과분에 체크카드·현금영수증(30%)과 전통시장·대중교통(40%)이 높은 공제율로 적용됩니다. 따라서 <strong>총급여의 25%까지는 혜택이 큰 신용카드로 결제하고, 25%를 넘는 지점부터 체크카드·지역화폐·전통시장 결제로 전환</strong>하는 것이 가장 효율적입니다.</p>
      <div class="table-wrap">
        <table>
          <thead><tr><th>총급여 구간</th><th>무자녀 기본 한도</th><th>자녀 1명</th><th>자녀 2명 이상</th><th>전통시장·교통 추가 한도</th></tr></thead>
          <tbody>
            <tr><td>7,000만 원 이하</td><td>300만 원</td><td>350만 원</td><td>400만 원</td><td>최대 300만 원</td></tr>
            <tr><td>7,000만 원 초과</td><td>250만 원</td><td>275만 원</td><td>300만 원</td><td>최대 200만 원</td></tr>
          </tbody>
        </table>
      </div>
      <h2>카드 공제 한도가 찼다면 연금저축·IRP가 압도적으로 유리한 이유</h2>
      <p>카드 공제는 '소득공제(과세표준을 줄임)'인 반면, 연금저축·IRP는 산출된 세금 자체를 직접 깎아주는 <strong>세액공제</strong>입니다. 총급여 5,500만 원 이하 근로자가 연간 900만 원 한도(연금저축 최대 600만 원 + IRP 합산 900만 원)를 채우면 지방소득세 포함 16.5%인 <strong>최대 148만 5,000원</strong>을, 5,500만 원 초과자는 13.2%인 <strong>최대 118만 8,000원</strong>을 직접 돌려받습니다.</p>""",
        "faqs": [
            ("신용카드 사용액이 총급여의 25% 미만이면 공제를 전혀 못 받나요?", "네. 신용·체크·현금영수증 전체 합산액이 총급여의 25% 이하이면 카드 소득공제는 0원입니다. 이 경우 무리하게 소비를 늘리기보다 카드 포인트·할인 혜택을 챙기는 편이 이득입니다."),
            ("자동차 구매, 보험료, 세금 납부도 카드 공제에 포함되나요?", "신차 구매 비용(중고차는 10%만 인정), 각종 보험료, 국세·지방세, 공과금, 아파트 관리비, 면세점 결제액 등은 카드 소득공제 대상에서 제외됩니다."),
            ("연말정산 환급금은 이미 낸 세금보다 더 많이 받을 수 있나요?", "아니요. 환급 한도는 해당 연도에 매월 급여에서 원천징수된 기납부세액(결정세액 0원까지)이 최대치입니다."),
            ("연금저축과 IRP는 12월 31일에 입금해도 해당 연도 공제가 되나요?", "네. 12월 말 영업시간 내 정상 납입 완료 시 당해 연도 세액공제 대상에 포함됩니다."),
        ],
        "script": """  <script>
    (function(){
      function run(){
        var sal = +document.getElementById('ye-sal').value;
        var cc = +document.getElementById('ye-cc').value;
        var dc = +document.getElementById('ye-dc').value;
        var mt = +document.getElementById('ye-mt').value;
        var kids = +document.getElementById('ye-kids').value;
        var irp = +document.getElementById('ye-irp').value || 0;
        document.getElementById('ye-sal-val').textContent = sal.toLocaleString() + '만 원';
        document.getElementById('ye-cc-val').textContent = cc.toLocaleString() + '만 원';
        document.getElementById('ye-dc-val').textContent = dc.toLocaleString() + '만 원';
        document.getElementById('ye-mt-val').textContent = mt.toLocaleString() + '만 원';
        var r = calcYearEndCard(sal, cc, dc, mt, kids, irp);
        document.getElementById('ye-total').textContent = fmtKRW(r.totalEstSaving);
        document.getElementById('ye-rate').textContent = '추정 한계세율 ' + r.marginalRatePct + '% 기준';
        document.getElementById('ye-card-save').textContent = fmtKRW(r.cardTaxSaving);
        document.getElementById('ye-thresh').textContent = '25% 문턱 ' + fmtMan(r.threshold);
        document.getElementById('ye-irp-save').textContent = fmtKRW(r.pensionTaxSaving);
        document.getElementById('ye-cap').textContent = '카드 기본한도 ' + fmtMan(r.basicCap);
        UtilCharts.renderBar('chart-ye', [
          { label: '카드 소득공제 절세', value: r.cardTaxSaving/10000, display: Math.round(r.cardTaxSaving/10000)+'만', color: '#1D4ED8' },
          { label: '연금·IRP 세액공제', value: r.pensionTaxSaving/10000, display: Math.round(r.pensionTaxSaving/10000)+'만', color: '#4338CA' },
          { label: '총 예상 절세액', value: r.totalEstSaving/10000, display: Math.round(r.totalEstSaving/10000)+'만', color: '#047857' }
        ], { ariaLabel: '연말정산 항목별 절세 비교' });
      }
      ['ye-sal','ye-cc','ye-dc','ye-mt','ye-kids','ye-irp'].forEach(function(id){
        document.getElementById(id).addEventListener('input', run);
        document.getElementById(id).addEventListener('change', run);
      });
      run();
    })();
  </script>""",
    },
    {
        "path": "kr/severance-irp-tax.html",
        "tag": "퇴직·절세",
        "tag_cls": "tag-indigo",
        "card_title": "퇴직금 일시금 vs IRP 연금수령 세금 비교기",
        "card_desc": "근속연수공제·환산급여 산식을 반영해 퇴직소득세와 IRP 연금 수령 시 30~40% 절세 효과를 시뮬레이션합니다.",
        "title": "퇴직금 일시금 vs IRP 연금수령 퇴직소득세 계산기 | UtilKey",
        "desc": "퇴직금 총액과 근속연수를 입력하면 일시금 퇴직소득세와 IRP 계좌 과세이연·연금수령 시 30~40% 감면 세액을 즉시 비교합니다.",
        "body": """    <nav class="breadcrumb"><a href="/">홈</a> / <a href="/kr/">한국 세무·급여</a> / <span>퇴직금 vs IRP 세금 비교기</span></nav>
    <h1 class="page-title">퇴직금 일시금 vs IRP 연금수령 세금 비교기</h1>
    <p class="page-desc">소득세법상 근속연수공제·환산급여 산식으로 퇴직소득세를 계산하고, IRP 연금 수령(1~10년차 30% 감면, 11년차 이후 40% 감면) 시 절약되는 세금을 비교합니다.</p>
    <div class="tool-grid">
      <div class="panel">
        <div class="field">
          <div class="field-head"><label for="sv-amt">예상 퇴직금 총액 (세전)</label><span id="sv-amt-val" class="field-val">6,000만 원</span></div>
          <input id="sv-amt" type="range" min="500" max="50000" step="100" value="6000" />
        </div>
        <div class="field">
          <div class="field-head"><label for="sv-yrs">총 근속연수</label><span id="sv-yrs-val" class="field-val">7년</span></div>
          <input id="sv-yrs" type="range" min="1" max="35" step="1" value="7" />
        </div>
        <div class="field">
          <div class="field-head"><label for="sv-pyrs">IRP 연금 수령 예정 기간</label><span id="sv-pyrs-val" class="field-val">12년</span></div>
          <input id="sv-pyrs" type="range" min="10" max="25" step="1" value="12" />
        </div>
      </div>
      <div>
        <div class="kpi-grid">
          <div class="kpi"><div class="kpi-label">일시금 퇴직소득세</div><div id="sv-lump-tax" class="kpi-num c-rose">-</div><div id="sv-eff" class="kpi-sub">-</div></div>
          <div class="kpi"><div class="kpi-label">IRP 연금 시 총 세금</div><div id="sv-irp-tax" class="kpi-num c-indigo">-</div><div id="sv-red" class="kpi-sub">-</div></div>
          <div class="kpi"><div class="kpi-label">IRP 절세 차액</div><div id="sv-save" class="kpi-num c-emerald">-</div><div id="sv-net" class="kpi-sub">-</div></div>
        </div>
        <div class="chart-box">
          <div class="chart-title">일시금 vs IRP 연금 세후 수령액 비교 (만 원)</div>
          <div id="chart-sv" class="chart-svg-wrap"></div>
        </div>
      </div>
    </div>""",
        "article": """      <h2>퇴직소득세 계산 구조와 근속연수공제 혜택</h2>
      <p>퇴직소득은 수년간 축적된 소득이 한 번에 실현되는 특성이 있어 일반 종합소득세와 합산하지 않고 <strong>분류과세</strong>합니다. 먼저 근속연수에 따라 1~5년차 연 100만 원, 6~10년차 연 200만 원, 11~20년차 연 250만 원, 21년차 이상 연 300만 원의 <strong>근속연수공제</strong>를 뺀 뒤 환산급여 공제와 기본세율을 적용합니다. 이 때문에 근속연수가 길수록 같은 퇴직금이라도 실효세율이 급격히 낮아집니다.</p>
      <h2>IRP 과세이연과 30% → 40% 감면 전략</h2>
      <p>퇴직금을 일반 계좌로 바로 받으면 퇴직소득세가 즉시 원천징수되지만, 개인형 퇴직연금(IRP) 계좌로 이전(또는 수령 후 60일 내 입금)하면 세금을 떼지 않고 전액 운용하는 <strong>과세이연</strong>이 적용됩니다. 이후 만 55세 이상에서 연간 연금수령한도 내로 수령하면 실제 수령 1~10년차는 퇴직소득세의 <strong>30%</strong>, 11년차부터는 <strong>40%</strong>를 감면받습니다.</p>""",
        "faqs": [
            ("만 55세 미만 퇴사자도 퇴직금을 무조건 IRP로 받아야 하나요?", "원칙적으로 퇴직급여가 300만 원을 초과하면 IRP 계좌로 이전하는 것이 의무입니다. 다만 IRP로 입금된 뒤 계좌를 해지해 일시금으로 인출하는 것은 가능하며, 이 경우 원래의 퇴직소득세만 공제됩니다."),
            ("이미 일시금으로 세금을 떼고 받았는데 나중에 IRP로 옮길 수 있나요?", "네. 퇴직금 수령일로부터 60일 이내에 IRP 계좌에 입금하면 이미 원천징수된 퇴직소득세를 환급받아 과세이연을 적용받을 수 있습니다."),
            ("IRP 계좌에서 퇴직금 원금을 굴려 얻은 운용수익도 퇴직소득세 감면 대상인가요?", "퇴직금 원금에는 감면된 퇴직소득세율이 적용되고, 운용수익은 연금 수령 시 연령에 따라 3.3%~5.5%의 저율 연금소득세가 부과됩니다."),
            ("근속연수가 4년 2개월이면 4년으로 계산하나요, 5년으로 계산하나요?", "퇴직소득세 근속연수는 1년 미만의 기간이 있으면 무조건 1년으로 올림(절상)하여 계산합니다. 따라서 4년 2개월은 5년 공제를 적용받습니다."),
        ],
        "script": """  <script>
    (function(){
      function run(){
        var amt = +document.getElementById('sv-amt').value;
        var yrs = +document.getElementById('sv-yrs').value;
        var pyrs = +document.getElementById('sv-pyrs').value;
        document.getElementById('sv-amt-val').textContent = amt.toLocaleString() + '만 원';
        document.getElementById('sv-yrs-val').textContent = yrs + '년';
        document.getElementById('sv-pyrs-val').textContent = pyrs + '년';
        var r = calcSeveranceVsIrp(amt, yrs, pyrs);
        document.getElementById('sv-lump-tax').textContent = fmtKRW(r.lumpTotalTax);
        document.getElementById('sv-eff').textContent = '실효세율 ' + r.effectiveTaxRatePct.toFixed(2) + '%';
        document.getElementById('sv-irp-tax').textContent = fmtKRW(r.irpTotalTax);
        document.getElementById('sv-red').textContent = '평균 ' + r.avgReductionPct + '% 세액 감면';
        document.getElementById('sv-save').textContent = '+' + fmtKRW(r.irpSavings);
        document.getElementById('sv-net').textContent = 'IRP 세후 ' + fmtMan(r.irpNet);
        UtilCharts.renderBar('chart-sv', [
          { label: '일시금 세후', value: r.lumpNet/10000, display: Math.round(r.lumpNet/10000)+'만', color: '#64748B' },
          { label: 'IRP 연금 세후', value: r.irpNet/10000, display: Math.round(r.irpNet/10000)+'만', color: '#047857' }
        ], { ariaLabel: '퇴직금 일시금 vs IRP 비교' });
      }
      ['sv-amt','sv-yrs','sv-pyrs'].forEach(function(id){
        document.getElementById(id).addEventListener('input', run);
      });
      run();
    })();
  </script>""",
    },
    {
        "path": "kr/side-job-health-insurance.html",
        "tag": "직장인 N잡",
        "tag_cls": "tag-blue",
        "card_title": "직장인 부업 건보료 추가 부과 계산기",
        "card_desc": "보수외소득 연 2,000만 원 초과 시 본인 100% 부담하는 소득월액보험료와 장기요양보험료(2026 13.14% / 2027 13.90%)를 계산합니다.",
        "title": "직장인 부업 건보료 추가 부과 계산기 (2026·2027 요율) | UtilKey",
        "desc": "보수외소득 연 2,000만 원 초과분 소득월액보험료(7.19%)와 장기요양보험료(2026 13.14%, 2027 13.90%) 추가 부담액 시뮬레이터.",
        "body": """    <nav class="breadcrumb"><a href="/">홈</a> / <a href="/kr/">한국 세무·급여</a> / <span>직장인 부업 건보료 계산기</span></nav>
    <h1 class="page-title">직장인 부업 건보료 추가 부과 계산기</h1>
    <p class="page-desc">직장가입자가 회사 급여 외에 사업·금융·임대소득으로 연 2,000만 원을 초과할 때 별도 고지되는 소득월액보험료를 2026·2027년 요율로 비교합니다.</p>
    <div class="tool-grid">
      <div class="panel">
        <div class="year-switch" role="group" aria-label="적용 연도">
          <button type="button" class="year-btn active" data-yr="2027">2027년 (요양 13.90%)</button>
          <button type="button" class="year-btn" data-yr="2026">2026년 (요양 13.14%)</button>
        </div>
        <div class="field">
          <div class="field-head"><label for="h-salary">본업 월 보수 (세전)</label><span id="h-salary-val" class="field-val">450만 원</span></div>
          <input id="h-salary" type="range" min="200" max="1500" step="10" value="450" />
        </div>
        <div class="field">
          <div class="field-head"><label for="h-side">연간 부업 순소득 (소득금액)</label><span id="h-side-val" class="field-val">3,200만 원</span></div>
          <input id="h-side" type="range" min="0" max="15000" step="100" value="3200" />
        </div>
        <div class="field">
          <div class="field-head"><label for="h-fin">연간 이자·배당소득 (일반계좌)</label><span id="h-fin-val" class="field-val">0만 원</span></div>
          <input id="h-fin" type="range" min="0" max="5000" step="100" value="0" />
        </div>
      </div>
      <div>
        <div class="kpi-grid">
          <div class="kpi"><div class="kpi-label">월 추가 건보료+요양료</div><div id="h-extra-monthly" class="kpi-num c-rose">-</div><div id="h-trigger" class="kpi-sub">-</div></div>
          <div class="kpi"><div class="kpi-label">연간 추가 부담 합계</div><div id="h-extra-annual" class="kpi-num">-</div><div id="h-eff" class="kpi-sub">-</div></div>
          <div class="kpi"><div class="kpi-label">본업 기존 월 건보료</div><div id="h-base-monthly" class="kpi-num c-blue">-</div><div class="kpi-sub">근로자 50% 부담분</div></div>
        </div>
        <div class="chart-box">
          <div class="chart-title">부업 순소득 구간별 월 추가 건보료 추이 (만 원)</div>
          <div id="chart-health" class="chart-svg-wrap"></div>
        </div>
      </div>
    </div>""",
        "article": """      <h2>보수외소득 2,000만 원 초과분 계산 공식</h2>
      <p>회사 급여에 붙는 보수월액보험료는 회사가 50%를 부담하지만, 보수외소득 연 2,000만 원 초과분에 붙는 <strong>소득월액보험료는 본인이 100% 전액 부담</strong>합니다. 계산식은 <code>[(보수외소득 합계 − 2,000만 원) ÷ 12] × 7.19%</code>이며, 여기에 장기요양보험료(2026년 13.14%, 2027년 13.90%)가 추가됩니다.</p>
      <div class="callout"><strong>금융소득 1,000만 원 절벽 주의:</strong> 일반 계좌의 이자·배당소득은 연 1,000만 원 이하이면 보수외소득에 0원으로 제외되지만, 1,001만 원이 되는 순간 전액(1,001만 원)이 합산됩니다. ISA·연금저축·IRP 계좌 내 수익은 금액과 무관하게 합산에서 제외됩니다.</div>
      <p>부업 소득금액 관리와 5월 종합소득세 합산 신고 전략은 <a href="/guides/side-job-nhis-and-tax-playbook" style="color:#1D4ED8;text-decoration:underline;">직장인 N잡러 건보료·종소세 실무 가이드</a>에서 자세히 다룹니다.</p>""",
        "faqs": [
            ("보수외소득 2,000만 원은 매출 기준인가요, 순이익 기준인가요?", "매출(총수입)이 아니라 5월 종합소득세 신고에서 필요경비를 뺀 '소득금액(순소득)' 기준입니다. 매출이 4,000만 원이어도 경비가 2,200만 원이면 소득금액은 1,800만 원으로 추가 건보료가 0원입니다."),
            ("추가 건보료가 나오면 회사 인사팀에 부업 사실이 통보되나요?", "소득월액보험료는 회사 급여에서 공제되지 않고 개인에게 별도 고지되므로, 건보료 고지 자체로 회사에 통보되지 않습니다."),
            ("언제부터 추가 고지서가 날아오나요?", "매년 5월 종합소득세 신고 자료가 국세청에서 공단으로 전달되어 같은 해 11월분부터 다음 해 10월분까지 12개월간 부과됩니다."),
            ("2027년에 건보료율이 동결됐는데 왜 추가 부담이 소폭 늘어나나요?", "건강보험료율은 7.19%로 동결되었지만 장기요양보험료율이 건강보험료의 13.14%에서 13.90%로 상향 조정되었기 때문입니다."),
        ],
        "script": """  <script>
    (function(){
      var curYear = 2027;
      function run(){
        var sal = +document.getElementById('h-salary').value;
        var side = +document.getElementById('h-side').value;
        var fin = +document.getElementById('h-fin').value;
        document.getElementById('h-salary-val').textContent = sal.toLocaleString() + '만 원';
        document.getElementById('h-side-val').textContent = side.toLocaleString() + '만 원';
        document.getElementById('h-fin-val').textContent = fin.toLocaleString() + '만 원';
        var r = calcHealthInsurance(sal, side, fin, curYear);
        document.getElementById('h-extra-monthly').textContent = fmtKRW(r.extraTotalMonthly);
        document.getElementById('h-trigger').textContent = r.isTriggered ? ('초과분 ' + fmtMan(r.excessAnnual) + ' 부과') : '2,000만 원 이하 (추가 0원)';
        document.getElementById('h-extra-annual').textContent = fmtKRW(r.extraTotalAnnual);
        document.getElementById('h-eff').textContent = '보수외소득 대비 실효 ' + r.effectiveExtraRate.toFixed(2) + '%';
        document.getElementById('h-base-monthly').textContent = fmtKRW(r.baseTotalMonthly);
        var pts = [1000, 2000, 3000, 4000, 5000, 7000, 10000];
        UtilCharts.renderLine('chart-health', pts.map(function(p){ return (p/1000)+'천만'; }), [
          { label: curYear + ' 월 추가 건보료(만원)', color: '#1D4ED8', fill: true, data: pts.map(function(p){ return +(calcHealthInsurance(sal, p, fin, curYear).extraTotalMonthly / 10000).toFixed(1); }) }
        ], { ariaLabel: '부업 순소득별 추가 건보료 추이' });
      }
      document.querySelectorAll('.year-btn').forEach(function(b){
        b.addEventListener('click', function(){
          curYear = +b.dataset.yr;
          document.querySelectorAll('.year-btn').forEach(function(x){ x.classList.toggle('active', x === b); });
          run();
        });
      });
      ['h-salary','h-side','h-fin'].forEach(function(id){ document.getElementById(id).addEventListener('input', run); });
      run();
    })();
  </script>""",
    },
    {
        "path": "kr/freelancer-tax-refund.html",
        "tag": "프리랜서 3.3%",
        "tag_cls": "tag-emerald",
        "card_title": "3.3% 프리랜서 종합소득세 환급 예측기",
        "card_desc": "미리 뗀 3.3% 기납부세액과 8단계 기본세율 결정세액을 비교해 5월 예상 환급액·추가납부액을 계산합니다.",
        "title": "3.3% 프리랜서 종합소득세 환급 예측기 (경비율·공제 반영) | UtilKey",
        "desc": "연간 3.3% 총수입, 필요경비율, 인적공제, 노란우산·연금 공제를 입력해 5월 종합소득세 환급액 또는 추가납부액을 예측합니다.",
        "body": """    <nav class="breadcrumb"><a href="/">홈</a> / <a href="/kr/">한국 세무·급여</a> / <span>3.3% 프리랜서 종소세 환급 예측기</span></nav>
    <h1 class="page-title">3.3% 프리랜서 종합소득세 환급 예측기</h1>
    <p class="page-desc">원천징수 3.3%(소득세 3% + 지방소득세 0.3%) 기납부세액과 실제 종합소득세 결정세액을 비교해 예상 환급액과 적용 한계세율 구간을 확인합니다.</p>
    <div class="tool-grid">
      <div class="panel">
        <div class="field">
          <div class="field-head"><label for="f-gross">연간 총수입 (3.3% 공제 전)</label><span id="f-gross-val" class="field-val">4,800만 원</span></div>
          <input id="f-gross" type="range" min="500" max="20000" step="100" value="4800" />
        </div>
        <div class="field">
          <div class="field-head"><label for="f-exp">적용 필요경비율 (단순/장부)</label><span id="f-exp-val" class="field-val">64.0%</span></div>
          <input id="f-exp" type="range" min="10" max="85" step="0.5" value="64" />
        </div>
        <div class="field-row">
          <div>
            <label for="f-dep" style="display:block;font-size:12px;font-weight:700;margin-bottom:6px;">인적공제 인원</label>
            <select id="f-dep"><option value="1" selected>1명 (본인)</option><option value="2">2명</option><option value="3">3명</option><option value="4">4명</option></select>
          </div>
          <div>
            <label for="f-ded" style="display:block;font-size:12px;font-weight:700;margin-bottom:6px;">국민연금·노란우산 (만원)</label>
            <input id="f-ded" type="number" min="0" max="1500" step="20" value="240" />
          </div>
        </div>
      </div>
      <div>
        <div class="kpi-grid">
          <div class="kpi"><div class="kpi-label">기납부세액 (3.3%)</div><div id="f-prepaid" class="kpi-num">-</div><div class="kpi-sub">원천징수 예납분</div></div>
          <div class="kpi"><div class="kpi-label">최종 결정세액 (지방세 포함)</div><div id="f-final" class="kpi-num c-blue">-</div><div id="f-bracket" class="kpi-sub">-</div></div>
          <div class="kpi"><div class="kpi-label">예상 환급 / 추가납부</div><div id="f-diff" class="kpi-num c-emerald">-</div><div id="f-base" class="kpi-sub">-</div></div>
        </div>
        <div class="chart-box">
          <div class="chart-title">기납부(3.3%) vs 최종 결정세액 비교 (만 원)</div>
          <div id="chart-fl" class="chart-svg-wrap"></div>
        </div>
      </div>
    </div>""",
        "article": """      <h2>3.3% 환급 여부는 '경비율'과 '과세표준 1,400만 원 구간'이 결정합니다</h2>
      <p>인적용역 프리랜서(강사·디자이너·개발자·유튜버 등)가 대가를 받을 때 떼는 3.3%는 확정 세금이 아니라 미리 낸 예납 세금입니다. 5월 종합소득세 신고에서 <strong>과세표준이 1,400만 원 이하(세율 6%)</strong>에 머무르면 실효세율이 3.3%보다 낮아져 환급이 발생하는 경우가 많고, 반대로 기준경비율 전환이나 매출 증가로 과세표준이 2,500만 원 이상으로 올라가면 추가 납부가 발생합니다.</p>
      <div class="table-wrap">
        <table>
          <thead><tr><th>과세표준 구간</th><th>기본세율</th><th>누진공제</th><th>지방세 포함 실질 한계세율</th></tr></thead>
          <tbody>
            <tr><td>1,400만 원 이하</td><td>6%</td><td>0원</td><td>6.6%</td></tr>
            <tr><td>1,400만 ~ 5,000만 원</td><td>15%</td><td>126만 원</td><td>16.5%</td></tr>
            <tr><td>5,000만 ~ 8,800만 원</td><td>24%</td><td>576만 원</td><td>26.4%</td></tr>
            <tr><td>8,800만 ~ 1억 5,000만 원</td><td>35%</td><td>1,544만 원</td><td>38.5%</td></tr>
          </tbody>
        </table>
      </div>""",
        "faqs": [
            ("단순경비율과 기준경비율은 누가 결정하나요?", "직전 연도 수입금액이 업종별 기준 미만(인적용역 통상 3,600만 원 미만)이거나 신규 사업자로 기준 미만이면 단순경비율이 적용됩니다. 5월 초 홈택스 종합소득세 신고도움서비스에서 본인 유형을 확인할 수 있습니다."),
            ("환급금이 나오면 지방소득세(0.3%)도 자동으로 같이 들어오나요?", "종합소득세 환급은 국세청에서, 지방소득세 환급은 지자체(위택스)에서 별도로 입금되며 통상 6월 말~7월 중순 사이 각각 계좌로 들어옵니다."),
            ("직장 근로소득과 3.3% 소득이 함께 있으면 어떻게 되나요?", "근로소득 과세표준 위에 사업소득이 합산되므로 기존 한계세율(15%~24% 등)이 바로 적용되어 단독 프리랜서보다 세 부담이 커집니다."),
            ("장부 작성 없이 기준경비율로 신고하면 불리한가요?", "수입이 커져 기준경비율 대상이 된 경우 주요 경비 증빙이 없으면 소득금액이 높게 잡히므로, 사업용 카드·세금계산서를 모아 간편장부로 신고하는 편이 대부분 유리합니다."),
        ],
        "script": """  <script>
    (function(){
      function run(){
        var g = +document.getElementById('f-gross').value;
        var e = +document.getElementById('f-exp').value;
        var dep = +document.getElementById('f-dep').value;
        var ded = +document.getElementById('f-ded').value || 0;
        document.getElementById('f-gross-val').textContent = g.toLocaleString() + '만 원';
        document.getElementById('f-exp-val').textContent = e.toFixed(1) + '%';
        var r = calcFreelancerTax(g, e, dep, ded);
        document.getElementById('f-prepaid').textContent = fmtKRW(r.prepaidTotal);
        document.getElementById('f-final').textContent = fmtKRW(r.totalFinalTax);
        document.getElementById('f-bracket').textContent = '적용 세율 구간 ' + r.bracketRatePct + '%';
        var diffEl = document.getElementById('f-diff');
        diffEl.textContent = (r.isRefund ? '환급 +' : '추가납부 -') + fmtKRW(Math.abs(r.diff));
        diffEl.className = 'kpi-num ' + (r.isRefund ? 'c-emerald' : 'c-rose');
        document.getElementById('f-base').textContent = '과세표준 ' + fmtMan(r.taxableBase);
        UtilCharts.renderBar('chart-fl', [
          { label: '기납부(3.3%)', value: r.prepaidTotal/10000, display: Math.round(r.prepaidTotal/10000)+'만', color: '#94A3B8' },
          { label: '최종 결정세액', value: r.totalFinalTax/10000, display: Math.round(r.totalFinalTax/10000)+'만', color: r.isRefund ? '#047857' : '#BE123C' }
        ], { ariaLabel: '기납부세액 vs 결정세액 비교' });
      }
      ['f-gross','f-exp','f-dep','f-ded'].forEach(function(id){
        document.getElementById(id).addEventListener('input', run);
        document.getElementById(id).addEventListener('change', run);
      });
      run();
    })();
  </script>""",
    },
    {
        "path": "kr/simplified-vs-general-tax.html",
        "tag": "개인사업자",
        "tag_cls": "tag-amber",
        "card_title": "간이과세자 vs 일반과세자 부가세 손익분기 비교기",
        "card_desc": "연 매출 1억 400만 원 기준, 4,800만 원 납부면제, 업종별 부가가치율 및 매입 비중별 유리한 과세유형을 분석합니다.",
        "title": "간이과세자 vs 일반과세자 부가가치세 비교기 (1억 400만 원 기준) | UtilKey",
        "desc": "공급대가 1억 400만 원 미만 간이과세자와 일반과세자의 부가가치세 부담액 및 매입 비중별 손익분기점을 실시간 그래프로 비교합니다.",
        "body": """    <nav class="breadcrumb"><a href="/">홈</a> / <a href="/kr/">한국 세무·급여</a> / <span>간이 vs 일반과세자 비교기</span></nav>
    <h1 class="page-title">간이과세자 vs 일반과세자 부가세 손익분기 비교기</h1>
    <p class="page-desc">매출 규모와 업종별 부가가치율(15~40%), 매입 비중에 따라 간이과세자와 일반과세자 중 어느 쪽이 세금 측면에서 유리한지 비교합니다.</p>
    <div class="tool-grid">
      <div class="panel">
        <div class="field">
          <div class="field-head"><label for="v-sales">예상 연 매출 (부가세 포함 공급대가)</label><span id="v-sales-val" class="field-val">7,500만 원</span></div>
          <input id="v-sales" type="range" min="1000" max="15000" step="100" value="7500" />
        </div>
        <div class="field">
          <label for="v-industry" style="display:block;font-size:13px;font-weight:700;margin-bottom:6px;">업종별 부가가치율</label>
          <select id="v-industry">
            <option value="15">소매·음식점·재생재료 (15%)</option>
            <option value="20">제조·숙박·농림어업 (20%)</option>
            <option value="30" selected>정보통신·건설·운수·창고 (30%)</option>
            <option value="40">전문과학·서비스·임대 (40%)</option>
          </select>
        </div>
        <div class="field">
          <div class="field-head"><label for="v-purchase">세금계산서 수취 매입 비중</label><span id="v-purchase-val" class="field-val">35%</span></div>
          <input id="v-purchase" type="range" min="0" max="95" step="5" value="35" />
        </div>
      </div>
      <div>
        <div class="kpi-grid">
          <div class="kpi"><div class="kpi-label">간이과세자 부가세</div><div id="v-simp" class="kpi-num c-emerald">-</div><div id="v-simp-sub" class="kpi-sub">-</div></div>
          <div class="kpi"><div class="kpi-label">일반과세자 부가세</div><div id="v-gen" class="kpi-num">-</div><div class="kpi-sub">매출10% − 매입10%</div></div>
          <div class="kpi"><div class="kpi-label">유리한 선택 / 차액</div><div id="v-diff" class="kpi-num c-blue">-</div><div class="kpi-sub">연간 부가세 기준</div></div>
        </div>
        <div class="chart-box">
          <div class="chart-title">매입 비중 변화에 따른 간이 vs 일반 부가세 손익분기 (만 원)</div>
          <div id="chart-vat" class="chart-svg-wrap"></div>
        </div>
      </div>
    </div>""",
        "article": """      <h2>매입 비중이 높을수록 일반과세자가 역전하는 이유</h2>
      <p>간이과세자는 매출세율이 업종별 부가가치율(15~40%) × 10%로 매우 낮아 마진율이 높은 1인 서비스·IT·음식점 업종에 압도적으로 유리합니다. 하지만 매입 세액 공제가 <strong>매입액의 0.5%</strong>에 불과하고 환급도 불가능합니다. 반대로 일반과세자는 매입세액 10% 전액을 공제·환급받으므로, 초기 인테리어 투자나 상품 원가 비중이 <strong>65~75%를 넘는 구간</strong>부터는 일반과세자가 오히려 유리해집니다.</p>""",
        "faqs": [
            ("매출 4,800만 원 미만 간이과세자는 부가세 신고를 안 해도 되나요?", "아니요. 부가세 '납부'만 면제될 뿐 매년 1월 확정신고는 반드시 진행해야 매출 증빙이 남고 불이익을 피할 수 있습니다."),
            ("간이과세자도 세금계산서를 발행할 수 있나요?", "직전 연도 매출이 4,800만 원 이상~1억 400만 원 미만인 간이과세자는 세금계산서를 발급해야 합니다. 4,800만 원 미만 또는 신규 간이과세자는 영수증만 발급 가능합니다."),
            ("연 매출이 1억 400만 원을 넘으면 즉시 일반과세자가 되나요?", "해당 연도 매출이 1억 400만 원을 초과하면 다음 해 7월 1일부터 일반과세자로 자동 전환됩니다."),
            ("부동산임대업도 1억 400만 원 기준인가요?", "아니요. 부동산임대업과 과세유흥장소는 종전과 동일하게 직전 연도 공급대가 4,800만 원 미만 기준이 유지됩니다."),
        ],
        "script": """  <script>
    (function(){
      function run(){
        var s = +document.getElementById('v-sales').value;
        var va = +document.getElementById('v-industry').value;
        var p = +document.getElementById('v-purchase').value;
        document.getElementById('v-sales-val').textContent = s.toLocaleString() + '만 원';
        document.getElementById('v-purchase-val').textContent = p + '%';
        var r = calcVatComparison(s, va, p);
        document.getElementById('v-simp').textContent = r.isSimplifiedEligible ? (r.isVatExempt ? '0원 (면제)' : fmtKRW(r.simplifiedVat)) : '적용 불가';
        document.getElementById('v-simp-sub').textContent = !r.isSimplifiedEligible ? '1억 400만 초과' : (r.isVatExempt ? '4,800만 미만 납부면제' : '부가가치율 ' + va + '%');
        document.getElementById('v-gen').textContent = r.generalVat < 0 ? fmtKRW(Math.abs(r.generalVat)) + ' 환급' : fmtKRW(r.generalVat);
        var diffEl = document.getElementById('v-diff');
        if (!r.isSimplifiedEligible) {
          diffEl.textContent = '일반 의무';
          diffEl.className = 'kpi-num';
        } else if (r.savings >= 0) {
          diffEl.textContent = '간이 ' + fmtKRW(r.savings) + ' 절감';
          diffEl.className = 'kpi-num c-emerald';
        } else {
          diffEl.textContent = '일반 ' + fmtKRW(Math.abs(r.savings)) + ' 유리';
          diffEl.className = 'kpi-num c-amber';
        }
        var ratios = [10, 25, 40, 55, 70, 85];
        UtilCharts.renderLine('chart-vat', ratios.map(function(x){ return '매입 '+x+'%'; }), [
          { label: '간이(만원)', color: '#047857', data: ratios.map(function(x){ return Math.round(calcVatComparison(s, va, x).simplifiedVat/10000); }) },
          { label: '일반(만원)', color: '#D97706', data: ratios.map(function(x){ return Math.round(calcVatComparison(s, va, x).generalVat/10000); }) }
        ], { ariaLabel: '매입비중별 간이 vs 일반 부가세 비교' });
      }
      ['v-sales','v-industry','v-purchase'].forEach(function(id){
        document.getElementById(id).addEventListener('input', run);
        document.getElementById(id).addEventListener('change', run);
      });
      run();
    })();
  </script>""",
    },
    {
        "path": "kr/unemployment-benefit.html",
        "tag": "실업급여·퇴사",
        "tag_cls": "tag-indigo",
        "card_title": "실업급여 & 조기재취업수당 시뮬레이터",
        "card_desc": "2026년(하한 66,048원) vs 2027년(하한 68,480원) 구직급여와 조기재취업수당 월 300만 원 제한 기준을 판정합니다.",
        "title": "2026·2027 실업급여 & 조기재취업수당 계산기 | UtilKey",
        "desc": "연령·고용보험 가입기간별 소정급여일수, 2026·2027년 구직급여 일액 및 조기재취업수당 월 300만 원 기준 충족 여부를 즉시 시뮬레이션합니다.",
        "body": """    <nav class="breadcrumb"><a href="/">홈</a> / <a href="/kr/">한국 세무·급여</a> / <span>실업급여 시뮬레이터</span></nav>
    <h1 class="page-title">실업급여 &amp; 조기재취업수당 시뮬레이터</h1>
    <p class="page-desc">2026년과 2027년 최저임금 연동 구직급여 하한액 변화(66,048원 → 68,480원) 및 조기재취업수당 세전 월 300만 원 제한 기준을 동시에 판정합니다.</p>
    <div class="tool-grid">
      <div class="panel">
        <div class="year-switch" role="group" aria-label="적용 연도">
          <button type="button" class="year-btn active" data-yr="2027">2027년 (하한 68,480원)</button>
          <button type="button" class="year-btn" data-yr="2026">2026년 (하한 66,048원)</button>
        </div>
        <div class="field-row" style="margin-bottom:16px;">
          <div>
            <label for="u-age" style="display:block;font-size:12px;font-weight:700;margin-bottom:6px;">퇴사일 연령</label>
            <select id="u-age"><option value="under50" selected>만 50세 미만</option><option value="over50">만 50세 이상 / 장애인</option></select>
          </div>
          <div>
            <label for="u-tenure" style="display:block;font-size:12px;font-weight:700;margin-bottom:6px;">고용보험 가입기간</label>
            <select id="u-tenure"><option value="lt1">1년 미만</option><option value="y1_3">1~3년</option><option value="y3_5" selected>3~5년</option><option value="y5_10">5~10년</option><option value="gte10">10년 이상</option></select>
          </div>
        </div>
        <div class="field">
          <div class="field-head"><label for="u-wage">퇴직 전 월평균 급여 (세전)</label><span id="u-wage-val" class="field-val">380만 원</span></div>
          <input id="u-wage" type="range" min="200" max="800" step="10" value="380" />
        </div>
        <div class="field">
          <div class="field-head"><label for="u-elapsed">재취업 시점 (경과일)</label><span id="u-elapsed-val" class="field-val">60일 차 / 180일</span></div>
          <input id="u-elapsed" type="range" min="15" max="180" step="5" value="60" />
        </div>
        <div class="field">
          <div class="field-head"><label for="u-reemp">재취업 직장 세전 월평균 임금</label><span id="u-reemp-val" class="field-val">280만 원</span></div>
          <input id="u-reemp" type="range" min="200" max="600" step="10" value="280" />
        </div>
      </div>
      <div>
        <div class="kpi-grid">
          <div class="kpi"><div class="kpi-label">1일 구직급여액</div><div id="u-daily" class="kpi-num">-</div><div id="u-mo30" class="kpi-sub">-</div></div>
          <div class="kpi"><div class="kpi-label">만기 수령 총액</div><div id="u-full" class="kpi-num c-indigo">-</div><div id="u-days" class="kpi-sub">-</div></div>
          <div class="kpi"><div class="kpi-label">조기재취업수당</div><div id="u-early" class="kpi-num c-emerald">-</div><div id="u-cond" class="kpi-sub">-</div></div>
        </div>
        <div class="chart-box">
          <div class="chart-title">만기 수령 vs 조기재취업 시 총 수령액 비교 (만 원)</div>
          <div id="chart-unemp" class="chart-svg-wrap"></div>
        </div>
      </div>
    </div>""",
        "article": """      <h2>2027년 최저임금 인상이 실업급여 하한액에 미치는 영향</h2>
      <p>구직급여 1일 하한액은 <strong>최저시급의 80% × 1일 소정근로시간(8시간)</strong>으로 자동 연동됩니다. 이에 따라 2026년 66,048원(30일 1,981,440원)이던 하한액이 2027년 최저시급 10,700원 적용 시 <strong>68,480원(30일 2,054,400원)</strong>으로 올라갑니다. 또한 개편된 조기재취업수당 기준에 따라 재취업 후 12개월 평균 세전 임금이 <strong>월 300만 원 이상</strong>이면 조기재취업수당 대상에서 제외됩니다.</p>""",
        "faqs": [
            ("만 6개월 딱 채우고 퇴사하면 실업급여 180일 요건이 되나요?", "주 5일 근로자는 월 유급일수(피보험단위기간)가 약 25~26일이므로 6개월만으로는 약 155일 수준에 그쳐 180일에 미달합니다. 통상 7개월 이상 근무하거나 이직 전 18개월 내 이전 직장 기간을 합산해야 합니다."),
            ("조기재취업수당은 재취업하자마자 바로 나오나요?", "아니요. 재취업 후 동일 사업장에서 12개월 이상 계속 고용된 것이 확인된 뒤(65세 이상은 6개월) 신청해 일시금으로 수령합니다."),
            ("실업급여 수급 중 알바나 애드센스 수익이 생기면 어떻게 되나요?", "실업인정일 신청 시 반드시 근로·소득 발생 사실을 정직하게 신고해야 합니다. 미신고 시 부정수급으로 간주되어 지급액 반환 및 최대 5배 추가 징수 대상이 됩니다."),
            ("자발적 퇴사도 실업급여를 받을 수 있는 예외가 있나요?", "임금 체불, 최저임금 미달, 통근 왕복 3시간 이상 사업장 이전, 질병·부상으로 인한 업무 수행 불가 등 법령상 정당한 이직 사유가 증빙되면 수급이 가능합니다."),
        ],
        "script": """  <script>
    (function(){
      var curYear = 2027;
      function run(){
        var age = document.getElementById('u-age').value;
        var ten = document.getElementById('u-tenure').value;
        var w = +document.getElementById('u-wage').value;
        var elIn = document.getElementById('u-elapsed');
        var maxDays = (UNEMP_DAYS_TABLE[age] && UNEMP_DAYS_TABLE[age][ten]) || 180;
        elIn.max = String(maxDays);
        if (+elIn.value > maxDays) elIn.value = String(maxDays);
        var el = +elIn.value;
        var rw = +document.getElementById('u-reemp').value;
        document.getElementById('u-wage-val').textContent = w.toLocaleString() + '만 원';
        document.getElementById('u-elapsed-val').textContent = el + '일 차 / ' + maxDays + '일';
        document.getElementById('u-reemp-val').textContent = rw.toLocaleString() + '만 원';
        var r = calcUnemployment(age, ten, w, el, rw, curYear);
        document.getElementById('u-daily').textContent = fmtKRW(r.dailyBenefit);
        document.getElementById('u-mo30').textContent = '30일 환산 ' + fmtKRW(r.monthlyEquiv30);
        document.getElementById('u-full').textContent = fmtKRW(r.fullTotalBenefit);
        document.getElementById('u-days').textContent = '소정급여일수 ' + r.totalDays + '일';
        var eEl = document.getElementById('u-early');
        eEl.textContent = r.earlyEligible ? fmtKRW(r.earlyBonus) : '0원 (미충족)';
        eEl.className = 'kpi-num ' + (r.earlyEligible ? 'c-emerald' : 'c-rose');
        document.getElementById('u-cond').textContent = r.earlyEligible ? ('잔여 ' + r.remainingDays + '일의 50%') : (!r.wageConditionMet ? '월 300만 이상 제외' : '잔여일수 1/2 미만');
        UtilCharts.renderBar('chart-unemp', [
          { label: '만기 수령 총액', value: r.fullTotalBenefit/10000, display: Math.round(r.fullTotalBenefit/10000)+'만', color: '#4338CA' },
          { label: '조기재취업 총 수령', value: r.totalWithEarly/10000, display: Math.round(r.totalWithEarly/10000)+'만', color: r.earlyEligible ? '#047857' : '#94A3B8' }
        ], { ariaLabel: '실업급여 만기 vs 조기재취업 비교' });
      }
      document.querySelectorAll('.year-btn').forEach(function(b){
        b.addEventListener('click', function(){
          curYear = +b.dataset.yr;
          document.querySelectorAll('.year-btn').forEach(function(x){ x.classList.toggle('active', x === b); });
          run();
        });
      });
      ['u-age','u-tenure','u-wage','u-elapsed','u-reemp'].forEach(function(id){
        document.getElementById(id).addEventListener('input', run);
        document.getElementById(id).addEventListener('change', run);
      });
      run();
    })();
  </script>""",
    },
    {
        "path": "kr/regional-vs-voluntary-nhis.html",
        "tag": "퇴사 건보료 절감",
        "tag_cls": "tag-blue",
        "card_title": "퇴사 후 지역가입자 건보료 vs 임의계속가입 36개월 비교기",
        "card_desc": "퇴사 직후 재산·소득 때문에 급증하는 지역건강보험료와 직장 시절 수준으로 36개월 유지하는 임의계속가입의 월·3년 절감액을 비교합니다.",
        "title": "퇴사 후 지역가입자 건보료 vs 임의계속가입 36개월 비교기 | UtilKey",
        "desc": "퇴사 전 급여, 퇴사 후 소득, 보유 부동산 과세표준을 입력해 지역건강보험료와 임의계속가입제도 중 유리한 선택을 즉시 비교하세요.",
        "body": """    <nav class="breadcrumb"><a href="/">홈</a> / <a href="/kr/">한국 세무·급여</a> / <span>지역건보료 vs 임의계속가입 비교기</span></nav>
    <h1 class="page-title">퇴사 후 지역가입자 건보료 vs 임의계속가입 36개월 비교기</h1>
    <p class="page-desc">퇴사 후 자가 주택·전세금·금융소득 때문에 지역건보료 폭탄이 걱정된다면, 직전 12개월 보수 기준 임의계속가입(최대 36개월)과 2026·2027 요율로 즉시 비교해 보세요.</p>
    <div class="tool-grid">
      <div class="panel">
        <div class="year-switch" role="group" aria-label="적용 연도">
          <button type="button" class="year-btn active" data-yr="2027">2027년 (요양 13.90%)</button>
          <button type="button" class="year-btn" data-yr="2026">2026년 (요양 13.14%)</button>
        </div>
        <div class="field">
          <div class="field-head"><label for="rv-prev">퇴사 전 12개월 평균 월 보수</label><span id="rv-prev-val" class="field-val">400만 원</span></div>
          <input id="rv-prev" type="range" min="200" max="1200" step="10" value="400" />
        </div>
        <div class="field">
          <div class="field-head"><label for="rv-inc">퇴사 후 연간 사업·금융·연금 소득</label><span id="rv-inc-val" class="field-val">1,200만 원</span></div>
          <input id="rv-inc" type="range" min="0" max="10000" step="100" value="1200" />
        </div>
        <div class="field">
          <div class="field-head"><label for="rv-prop">주택·토지 재산세 과세표준 (공시가격×60%)</label><span id="rv-prop-val" class="field-val">3억 5,000만 원</span></div>
          <input id="rv-prop" type="range" min="0" max="120000" step="1000" value="35000" />
        </div>
      </div>
      <div>
        <div class="kpi-grid">
          <div class="kpi"><div class="kpi-label">지역가입자 추정 월 보험료</div><div id="rv-reg" class="kpi-num c-rose">-</div><div class="kpi-sub">소득 + 재산(1억 기본공제)</div></div>
          <div class="kpi"><div class="kpi-label">임의계속가입 월 보험료</div><div id="rv-vol" class="kpi-num c-blue">-</div><div class="kpi-sub">직장 본인부담분 36개월</div></div>
          <div class="kpi"><div class="kpi-label">유리한 선택 / 36개월 차액</div><div id="rv-save" class="kpi-num c-emerald">-</div><div id="rv-mo-diff" class="kpi-sub">-</div></div>
        </div>
        <div class="chart-box">
          <div class="chart-title">월 건강보험료 + 장기요양보험료 비교 (원)</div>
          <div id="chart-rv" class="chart-svg-wrap"></div>
        </div>
      </div>
    </div>""",
        "article": """      <h2>임의계속가입제도 신청 기한과 필수 자격 요건</h2>
      <p>퇴사 후 지역가입자로 전환되면 기존에 회사가 절반 부담해 주던 혜택이 사라지고, 본인 명의 주택·전세보증금(기본공제 1억 원 초과분)에도 보험료가 부과됩니다. <strong>퇴사 전 18개월 동안 직장가입자 자격을 통산 1년(365일) 이상 유지</strong>했다면, 최초 지역건강보험료 고지서 납부기한으로부터 <strong>2개월 이내</strong>에 공단에 임의계속가입을 신청해 최대 36개월간 직장 시절 본인부담금 수준을 유지할 수 있습니다.</p>
      <p>세부 신청 절차와 재산 공제 팁은 <a href="/guides/regional-nhis-vs-voluntary-36m" style="color:#1D4ED8;text-decoration:underline;">임의계속가입 36개월 완벽 정리 가이드</a>를 참고하세요.</p>""",
        "faqs": [
            ("임의계속가입을 신청했다가 지역건보료가 더 싸지면 중도 해지할 수 있나요?", "네. 임의계속가입은 언제든지 본인이 원할 때 탈퇴해 일반 지역가입자로 전환할 수 있으며, 반대로 한 번 탈퇴하면 같은 퇴사 건으로 재가입은 불가능합니다."),
            ("자동차에 붙던 지역건보료는 지금도 나오나요?", "2024년 2월 건강보험 개편으로 지역가입자 자동차 보험료 부과는 전면 폐지되었으며, 재산 기본공제도 5,000만 원에서 1억 원으로 확대되었습니다."),
            ("배우자 직장건강보험 피부양자로 들어가는 것과 어떤 게 유리한가요?", "소득(연 2,000만 원 이하)과 재산(과세표준 5.4억 이하 등) 요건을 충족해 가족의 피부양자로 등재될 수 있다면 보험료가 0원이므로 피부양자 등재가 최우선입니다."),
            ("신청 기한인 '최초 지역보험료 납부기한 + 2개월'을 놓치면 어떻게 되나요?", "법정 기한을 하루라도 넘기면 임의계속가입 신청이 불가능하므로 퇴사 후 첫 지역고지서를 받자마자 바로 비교·신청해야 합니다."),
        ],
        "script": """  <script>
    (function(){
      var curYear = 2027;
      function run(){
        var prev = +document.getElementById('rv-prev').value;
        var inc = +document.getElementById('rv-inc').value;
        var prop = +document.getElementById('rv-prop').value;
        document.getElementById('rv-prev-val').textContent = prev.toLocaleString() + '만 원';
        document.getElementById('rv-inc-val').textContent = inc.toLocaleString() + '만 원';
        document.getElementById('rv-prop-val').textContent = fmtMan(prop * 10000);
        var r = calcRegionalVsVoluntary(prev, inc, prop, curYear);
        document.getElementById('rv-reg').textContent = fmtKRW(r.regMonthly);
        document.getElementById('rv-vol').textContent = fmtKRW(r.volMonthly);
        var sEl = document.getElementById('rv-save');
        if (r.betterOption === 'voluntary') {
          sEl.textContent = '임의계속 ' + fmtMan(r.savings36m) + ' 절감';
          sEl.className = 'kpi-num c-emerald';
          document.getElementById('rv-mo-diff').textContent = '월 ' + fmtKRW(r.monthlySavings) + ' 절약';
        } else {
          sEl.textContent = '지역가입 ' + fmtMan(Math.abs(r.savings36m)) + ' 유리';
          sEl.className = 'kpi-num c-blue';
          document.getElementById('rv-mo-diff').textContent = '월 ' + fmtKRW(Math.abs(r.monthlySavings)) + ' 저렴';
        }
        UtilCharts.renderBar('chart-rv', [
          { label: '지역가입자 월 보험료', value: r.regMonthly, display: fmtKRW(r.regMonthly), color: '#BE123C' },
          { label: '임의계속 월 보험료', value: r.volMonthly, display: fmtKRW(r.volMonthly), color: '#1D4ED8' }
        ], { ariaLabel: '지역가입자 vs 임의계속가입 월 건보료 비교' });
      }
      document.querySelectorAll('.year-btn').forEach(function(b){
        b.addEventListener('click', function(){
          curYear = +b.dataset.yr;
          document.querySelectorAll('.year-btn').forEach(function(x){ x.classList.toggle('active', x === b); });
          run();
        });
      });
      ['rv-prev','rv-inc','rv-prop'].forEach(function(id){ document.getElementById(id).addEventListener('input', run); });
      run();
    })();
  </script>""",
    },
    {
        "path": "kr/loan-refinance-calculator.html",
        "tag": "금융·대환대출",
        "tag_cls": "tag-emerald",
        "card_title": "주담대·신용대출 대환 갈아타기 손익분기 계산기",
        "card_desc": "중도상환수수료를 내고 저금리 대출로 갈아탈 때 몇 개월 만에 본전을 뽑는지와 잔여 기간 총 이자 순절감액을 계산합니다.",
        "title": "대환대출 갈아타기 손익분기 & 이자 절감 계산기 (중도상환수수료 반영) | UtilKey",
        "desc": "주택담보대출·전세대출·신용대출 갈아타기 시 중도상환수수료를 감안한 손익분기 월수, 월 상환액 감소분, 총 순절감 이자를 계산합니다.",
        "body": """    <nav class="breadcrumb"><a href="/">홈</a> / <a href="/kr/">한국 세무·급여</a> / <span>대환대출 손익분기 계산기</span></nav>
    <h1 class="page-title">주담대·신용대출 대환 갈아타기 손익분기 계산기</h1>
    <p class="page-desc">금리가 낮아 보여도 중도상환수수료가 크면 단기 보유 시 오히려 손해일 수 있습니다. 원리금균등 상환 기준으로 갈아타기 순이익과 본전 회수 개월 수를 즉시 확인하세요.</p>
    <div class="tool-grid">
      <div class="panel">
        <div class="field">
          <div class="field-head"><label for="lr-bal">남은 대출 원금</label><span id="lr-bal-val" class="field-val">3억 원</span></div>
          <input id="lr-bal" type="range" min="1000" max="100000" step="500" value="30000" />
        </div>
        <div class="field-row" style="margin-bottom:16px;">
          <div>
            <label for="lr-r1" style="display:block;font-size:12px;font-weight:700;margin-bottom:6px;">현재 대출 금리 (%)</label>
            <input id="lr-r1" type="number" min="1" max="20" step="0.05" value="4.80" />
          </div>
          <div>
            <label for="lr-r2" style="display:block;font-size:12px;font-weight:700;margin-bottom:6px;">갈아탈 새 금리 (%)</label>
            <input id="lr-r2" type="number" min="1" max="20" step="0.05" value="3.75" />
          </div>
        </div>
        <div class="field-row">
          <div>
            <label for="lr-mo" style="display:block;font-size:12px;font-weight:700;margin-bottom:6px;">잔여 상환 개월 수</label>
            <input id="lr-mo" type="number" min="6" max="480" step="6" value="240" />
          </div>
          <div>
            <label for="lr-fee" style="display:block;font-size:12px;font-weight:700;margin-bottom:6px;">중도상환수수료율 (%)</label>
            <input id="lr-fee" type="number" min="0" max="3" step="0.05" value="0.60" />
          </div>
        </div>
      </div>
      <div>
        <div class="kpi-grid">
          <div class="kpi"><div class="kpi-label">수수료 제외 총 순절감액</div><div id="lr-net" class="kpi-num c-emerald">-</div><div id="lr-fee-amt" class="kpi-sub">-</div></div>
          <div class="kpi"><div class="kpi-label">월 상환액 절감</div><div id="lr-mo-save" class="kpi-num c-blue">-</div><div id="lr-pmt" class="kpi-sub">-</div></div>
          <div class="kpi"><div class="kpi-label">본전 회수 (손익분기)</div><div id="lr-be" class="kpi-num c-indigo">-</div><div class="kpi-sub">유지 기간 초과 시 이득</div></div>
        </div>
        <div class="chart-box">
          <div class="chart-title">기존 대출 vs 대환 대출 총 잔여 이자 비교 (만 원)</div>
          <div id="chart-lr" class="chart-svg-wrap"></div>
        </div>
      </div>
    </div>""",
        "article": """      <h2>대환대출 갈아타기 전 반드시 확인할 3가지 비용</h2>
      <ul>
        <li><strong>중도상환수수료:</strong> 보통 대출 실행 3년 이내 상환 시 잔존일수에 비례해 차감됩니다. 3년이 지났다면 수수료율에 <code>0</code>을 입력해 계산하세요.</li>
        <li><strong>인지세 및 국민주택채권 매입비용:</strong> 주택담보대출 대환 시 대출금액 1억 초과~10억 이하 구간은 인지세 15만 원 중 본인 부담 7.5만 원 + 근저당 설정 관련 채권 할인 비용이 소액 추가됩니다.</li>
        <li><strong>실제 보유 예정 기간:</strong> 손익분기점이 18개월인데 1년 뒤 이사·매도 예정이라면 갈아타지 않고 기존 은행에 <strong>금리인하요구권</strong>을 먼저 행사하는 편이 유리합니다.</li>
      </ul>
      <p>상세 대환 체크리스트는 <a href="/guides/loan-refinance-break-even-guide" style="color:#1D4ED8;text-decoration:underline;">대환대출 손익분기 &amp; 금리인하요구권 실전 가이드</a>를 확인하세요.</p>""",
        "faqs": [
            ("금리 차이가 최소 몇 %p 이상이어야 갈아타기가 유리한가요?", "중도상환수수료가 면제(3년 경과) 상태라면 0.2~0.3%p 차이만으로도 즉시 이득이며, 수수료가 남아있다면 보통 0.5%p 이상 차이가 나고 2년 이상 유지할 때 확실히 유리합니다."),
            ("온라인 대환대출 인프라로 비대면 갈아타기도 가능한가요?", "네. 금융결제원 대환대출 인프라를 통해 주요 시중은행·인터넷은행 앱에서 주담대·전세대출·신용대출 금리를 비교하고 비대면으로 갈아탈 수 있습니다."),
            ("원리금균등이 아니라 원금균등 상환을 쓰고 있습니다.", "원금균등 상환은 초반 원금 상환 속도가 더 빨라 총 이자 절감 폭이 원리금균등 대비 약 5~10% 작아질 수 있으나, 손익분기 개월 수 판단 기준은 거의 유사합니다."),
            ("중도상환수수료가 0원이면 손익분기는 어떻게 되나요?", "갈아탈 금리가 현재 금리보다 낮고 수수료가 0원이면 1개월 차부터 즉시 순이익이 발생합니다."),
        ],
        "script": """  <script>
    (function(){
      function run(){
        var bal = +document.getElementById('lr-bal').value;
        var r1 = +document.getElementById('lr-r1').value || 4.8;
        var r2 = +document.getElementById('lr-r2').value || 3.75;
        var mo = +document.getElementById('lr-mo').value || 240;
        var fee = +document.getElementById('lr-fee').value || 0;
        document.getElementById('lr-bal-val').textContent = fmtMan(bal * 10000);
        var r = calcLoanRefinance(bal, r1, r2, mo, fee);
        var netEl = document.getElementById('lr-net');
        netEl.textContent = (r.netSaving >= 0 ? '+' : '-') + fmtKRW(Math.abs(r.netSaving));
        netEl.className = 'kpi-num ' + (r.netSaving >= 0 ? 'c-emerald' : 'c-rose');
        document.getElementById('lr-fee-amt').textContent = '중도상환수수료 ' + fmtKRW(r.switchFee);
        document.getElementById('lr-mo-save').textContent = (r.monthlySaving >= 0 ? '-' : '+') + fmtKRW(Math.abs(r.monthlySaving));
        document.getElementById('lr-pmt').textContent = fmtKRW(r.pmtOld) + ' → ' + fmtKRW(r.pmtNew);
        document.getElementById('lr-be').textContent = Number.isFinite(r.breakEvenMonths) ? (r.breakEvenMonths === 0 ? '즉시 이득' : r.breakEvenMonths + '개월 차') : '절감 없음';
        UtilCharts.renderBar('chart-lr', [
          { label: '기존 총 잔여이자', value: r.totalInterestOld/10000, display: Math.round(r.totalInterestOld/10000)+'만', color: '#94A3B8' },
          { label: '대환 총 이자+수수료', value: (r.totalInterestNew + r.switchFee)/10000, display: Math.round((r.totalInterestNew + r.switchFee)/10000)+'만', color: r.isWorthIt ? '#047857' : '#BE123C' }
        ], { ariaLabel: '기존 대출 vs 대환 대출 총 이자 비교' });
      }
      ['lr-bal','lr-r1','lr-r2','lr-mo','lr-fee'].forEach(function(id){
        document.getElementById(id).addEventListener('input', run);
        document.getElementById(id).addEventListener('change', run);
      });
      run();
    })();
  </script>""",
    },
    {
        "path": "kr/salary-net-pay.html",
        "tag": "2027 연봉표",
        "tag_cls": "tag-amber",
        "card_title": "2027 연봉 실수령액 계산기 (4대보험·세금 공제 내역)",
        "card_desc": "연봉 2,400만~2억 원 구간별 월 실수령액과 국민연금·건강보험·장기요양(2027 13.90%)·고용보험·소득세 세부 공제액을 계산합니다.",
        "title": "2027 연봉 실수령액 계산기 (2026 vs 2027 4대보험 공제표) | UtilKey",
        "desc": "연봉, 비과세 식대(월 20만 원), 부양가족 수를 입력하면 2026·2027년 4대보험과 근로소득세 공제 후 월 실수령액을 즉시 계산합니다.",
        "body": """    <nav class="breadcrumb"><a href="/">홈</a> / <a href="/kr/">한국 세무·급여</a> / <span>2027 연봉 실수령액 계산기</span></nav>
    <h1 class="page-title">2027 연봉 실수령액 계산기 (4대보험·소득세 상세)</h1>
    <p class="page-desc">이직·연봉 협상 시 세전 연봉이 통장에 실제로 얼마로 꽂히는지 4대보험(국민연금 상한 반영, 2027 장기요양 13.90%)과 소득세를 항목별로 분해해 보여줍니다.</p>
    <div class="tool-grid">
      <div class="panel">
        <div class="year-switch" role="group" aria-label="적용 연도">
          <button type="button" class="year-btn active" data-yr="2027">2027년 기준</button>
          <button type="button" class="year-btn" data-yr="2026">2026년 기준</button>
        </div>
        <div class="field">
          <div class="field-head"><label for="sn-sal">세전 연봉 (퇴직금 별도)</label><span id="sn-sal-val" class="field-val">5,000만 원</span></div>
          <input id="sn-sal" type="range" min="2400" max="20000" step="100" value="5000" />
        </div>
        <div class="field-row">
          <div>
            <label for="sn-nontax" style="display:block;font-size:12px;font-weight:700;margin-bottom:6px;">월 비과세 식대 등 (만원)</label>
            <input id="sn-nontax" type="number" min="0" max="100" step="5" value="20" />
          </div>
          <div>
            <label for="sn-dep" style="display:block;font-size:12px;font-weight:700;margin-bottom:6px;">부양가족 수 (본인 포함)</label>
            <select id="sn-dep"><option value="1" selected>1명 (본인)</option><option value="2">2명</option><option value="3">3명</option><option value="4">4명</option></select>
          </div>
        </div>
      </div>
      <div>
        <div class="kpi-grid">
          <div class="kpi"><div class="kpi-label">예상 월 실수령액</div><div id="sn-net" class="kpi-num c-emerald">-</div><div id="sn-yr-net" class="kpi-sub">-</div></div>
          <div class="kpi"><div class="kpi-label">월 총 공제액 (4대+세금)</div><div id="sn-ded" class="kpi-num c-rose">-</div><div id="sn-pct" class="kpi-sub">-</div></div>
          <div class="kpi"><div class="kpi-label">월 세전 급여 (1/12)</div><div id="sn-gross" class="kpi-num c-blue">-</div><div id="sn-detail" class="kpi-sub">-</div></div>
        </div>
        <div class="chart-box">
          <div class="chart-title">월 공제 항목별 구성 (만 원)</div>
          <div id="chart-sn" class="chart-svg-wrap"></div>
        </div>
      </div>
    </div>""",
        "article": """      <h2>연봉이 올라도 실수령 증가폭이 줄어드는 구간 (세율 점프)</h2>
      <p>연봉 5,000만 원에서 6,000만 원으로 1,000만 원 인상될 때와 연봉 9,000만 원에서 1억 원으로 1,000만 원 인상될 때의 월 실수령 증가폭은 크게 다릅니다. 국민연금은 기준소득월액 상한(약 617만 원)에 도달하면 더 이상 오르지 않지만, 건강보험료(3.595%)와 누진 소득세(24%→35%)는 계속 올라가기 때문입니다. 비과세 식대(월 20만 원)와 자가운전보조금(월 20만 원) 항목이 급여에 포함되어 있다면 4대보험과 소득세 산정 모수에서 빠져 실수령액이 의미 있게 늘어납니다.</p>""",
        "faqs": [
            ("비과세 식대 20만 원은 모든 회사에 자동 적용되나요?", "아니요. 회사에서 별도로 현물 식사를 제공하지 않고 급여명세서에 '식대' 항목을 구분 지급할 때 월 20만 원까지 비과세 적용됩니다."),
            ("국민연금이 연봉 8,000만 원이나 1억 5,000만 원이나 같은 이유는 무엇인가요?", "국민연금은 기준소득월액 상한액 제도가 있어 일정 월급을 초과해도 근로자 부담금(4.5%)이 상한선에서 고정됩니다."),
            ("실제 월급명세서와 몇 만 원 차이가 나는 이유는 무엇인가요?", "근로소득 간이세액표 선택 비율(80%/100%/120%), 사내 상조회비·기숙사비, 20세 이하 자녀 세액공제 적용 여부에 따라 매월 원천징수액이 소폭 달라지며 차액은 다음 해 2월 연말정산에서 정산됩니다."),
            ("퇴직금 포함 연봉인 경우에는 어떻게 입력하나요?", "연봉 계약서에 '퇴직금 포함'으로 적혀 있다면 기재된 금액에 12/13을 곱한 금액을 입력해야 실제 월급이 정확하게 계산됩니다."),
        ],
        "script": """  <script>
    (function(){
      var curYear = 2027;
      function run(){
        var sal = +document.getElementById('sn-sal').value;
        var nt = +document.getElementById('sn-nontax').value || 0;
        var dep = +document.getElementById('sn-dep').value;
        document.getElementById('sn-sal-val').textContent = sal.toLocaleString() + '만 원';
        var r = calcSalaryNetPay(sal, nt, dep, curYear);
        document.getElementById('sn-net').textContent = fmtKRW(r.monthlyNet);
        document.getElementById('sn-yr-net').textContent = '연 실수령 ' + fmtMan(r.annualNet);
        document.getElementById('sn-ded').textContent = '-' + fmtKRW(r.totalDeduction);
        document.getElementById('sn-pct').textContent = '실효 공제율 ' + r.effectiveDedPct.toFixed(1) + '%';
        document.getElementById('sn-gross').textContent = fmtKRW(r.monthlyGross);
        document.getElementById('sn-detail').textContent = '건보+요양 ' + fmtKRW(r.nhis + r.ltc);
        UtilCharts.renderBar('chart-sn', [
          { label: '국민연금', value: r.pension/10000, display: Math.round(r.pension/10000)+'만', color: '#4338CA' },
          { label: '건보+요양', value: (r.nhis+r.ltc)/10000, display: Math.round((r.nhis+r.ltc)/10000)+'만', color: '#1D4ED8' },
          { label: '고용보험', value: r.empIns/10000, display: (r.empIns/10000).toFixed(1)+'만', color: '#047857' },
          { label: '소득+지방세', value: (r.incomeTax+r.localTax)/10000, display: Math.round((r.incomeTax+r.localTax)/10000)+'만', color: '#BE123C' }
        ], { ariaLabel: '연봉 월 공제 항목별 구성' });
      }
      document.querySelectorAll('.year-btn').forEach(function(b){
        b.addEventListener('click', function(){
          curYear = +b.dataset.yr;
          document.querySelectorAll('.year-btn').forEach(function(x){ x.classList.toggle('active', x === b); });
          run();
        });
      });
      ['sn-sal','sn-nontax','sn-dep'].forEach(function(id){
        document.getElementById(id).addEventListener('input', run);
        document.getElementById(id).addEventListener('change', run);
      });
      run();
    })();
  </script>""",
    },
    {
        "path": "kr/real-estate-acquisition-tax.html",
        "tag": "부동산 · 초고CPC",
        "tag_cls": "tag-blue",
        "card_title": "아파트 취득세·생애최초 감면 & 중개보수(복비) 계산기",
        "card_desc": "주택 매매가·보유 주택수·전용 85㎡ 초과 여부·생애최초 200만 원 감면과 법정 중개수수료 상한액을 한 번에 계산합니다.",
        "title": "아파트 취득세·생애최초 감면 & 중개보수(복비) 계산기 | UtilKey",
        "desc": "6억~9억 사선 구간 취득세, 전용 85㎡ 초과 농어촌특별세, 생애최초 200만 원 감면, 법정 부동산 중개보수 상한을 즉시 계산합니다.",
        "body": """    <nav class="breadcrumb"><a href="/">홈</a> / <a href="/kr/">한국 세무·급여</a> / <span>아파트 취득세·복비 계산기</span></nav>
    <h1 class="page-title">아파트 취득세·생애최초 감면 &amp; 중개보수(복비) 계산기</h1>
    <p class="page-desc">주택 매수 시 잔금일에 현금으로 꼭 준비해야 하는 취득세·지방교육세·농어촌특별세와 부동산 중개보수 상한액(VAT 포함)을 한 번에 계산합니다.</p>
    <div class="tool-grid">
      <div class="panel">
        <div class="field">
          <div class="field-head"><label for="aq-price">주택 매매가격 (취득가액)</label><span id="aq-price-val" class="field-val">7억 5,000만 원</span></div>
          <input id="aq-price" type="range" min="10000" max="250000" step="1000" value="75000" />
        </div>
        <div class="field-row" style="margin-bottom:16px;">
          <div>
            <label for="aq-cnt" style="display:block;font-size:12px;font-weight:700;margin-bottom:6px;">취득 후 보유 주택 수</label>
            <select id="aq-cnt"><option value="1" selected>1주택 (일시적 2주택 포함)</option><option value="2">2주택</option><option value="3">3주택 이상</option></select>
          </div>
          <div>
            <label for="aq-area" style="display:block;font-size:12px;font-weight:700;margin-bottom:6px;">전용면적 기준</label>
            <select id="aq-area"><option value="no" selected>85㎡ 이하 (국민평형)</option><option value="yes">85㎡ 초과 (농특세 추가)</option></select>
          </div>
        </div>
        <div class="field-row">
          <div>
            <label for="aq-first" style="display:block;font-size:12px;font-weight:700;margin-bottom:6px;">생애최초 주택 구입 (12억 이하)</label>
            <select id="aq-first"><option value="no" selected>미적용</option><option value="yes">생애최초 감면 (-200만 원)</option></select>
          </div>
          <div>
            <label for="aq-reg" style="display:block;font-size:12px;font-weight:700;margin-bottom:6px;">조정대상지역 여부</label>
            <select id="aq-reg"><option value="no" selected>비조정지역</option><option value="yes">조정대상지역</option></select>
          </div>
        </div>
      </div>
      <div>
        <div class="kpi-grid">
          <div class="kpi"><div class="kpi-label">총 취득세 합계</div><div id="aq-tax" class="kpi-num c-rose">-</div><div id="aq-rate" class="kpi-sub">-</div></div>
          <div class="kpi"><div class="kpi-label">중개보수 상한 (VAT 포함)</div><div id="aq-broker" class="kpi-num c-blue">-</div><div id="aq-brate" class="kpi-sub">-</div></div>
          <div class="kpi"><div class="kpi-label">잔금일 필요 부대비용 합계</div><div id="aq-total" class="kpi-num c-indigo">-</div><div id="aq-relief" class="kpi-sub">-</div></div>
        </div>
        <div class="chart-box">
          <div class="chart-title">취득 부대비용 항목별 내역 (만 원)</div>
          <div id="chart-aq" class="chart-svg-wrap"></div>
        </div>
      </div>
    </div>""",
        "article": """      <h2>1주택 취득세 6억~9억 '사선 구간' 공식과 생애최초 감면</h2>
      <p>1주택 유상 취득 시 매매가 6억 원 이하는 1%, 9억 원 초과는 3%가 적용되며, <strong>6억 원 초과~9억 원 이하 구간은 <code>(취득가액(억) × 2/3 − 3)%</code></strong>의 연속 선형 세율이 적용됩니다. 전용면적 85㎡를 초과하면 농어촌특별세 0.2%가 추가됩니다. 생애최초 주택 구입자(취득가액 12억 원 이하)는 소득 요건 없이 최대 <strong>200만 원</strong>까지 취득세를 감면받습니다.</p>
      <p>자세한 다주택 중과세율과 중개보수 구간표는 <a href="/guides/kr-real-estate-acquisition-tax-guide" style="color:#1D4ED8;text-decoration:underline;">아파트 취득세·생애최초 감면·중개보수 총정리 가이드</a>에서 확인하세요.</p>""",
        "faqs": [
            ("생애최초 취득세 200만 원 감면은 소득 제한이 있나요?", "아니요. 취득가액 12억 원 이하 주택을 생애 최초로 구입하는 경우 연소득과 무관하게 최대 200만 원까지 취득세 감면 혜택을 받을 수 있습니다."),
            ("전용 84㎡(국민평형)와 85㎡ 초과는 세금이 얼마나 차이나나요?", "85㎡ 이하 주택은 농어촌특별세가 비과세이지만, 85㎡를 0.1㎡라도 초과하면 매매가의 0.2%(10억 아파트 기준 200만 원)가 농어촌특별세로 추가됩니다."),
            ("부동산 중개보수(복비)는 상한 요율을 무조건 다 내야 하나요?", "아닙니다. 계산기에 표시되는 금액은 법정 '상한' 요율이며, 계약 전 공인중개사와 상한선 이내에서 협의해 결정할 수 있습니다. 간이과세자 중개사무소라면 부가세 10%가 별도로 붙지 않습니다."),
            ("일시적 2주택자는 취득세 중과를 받나요?", "신규 주택 취득 후 법정 처분 기한(통상 3년) 내에 기존 주택을 매도하는 조건으로 일시적 2주택 특례를 신청하면 1주택 일반세율(1~3%)이 적용됩니다."),
        ],
        "script": """  <script>
    (function(){
      function run(){
        var pr = +document.getElementById('aq-price').value;
        var cnt = +document.getElementById('aq-cnt').value;
        var over85 = document.getElementById('aq-area').value === 'yes';
        var first = document.getElementById('aq-first').value === 'yes';
        var reg = document.getElementById('aq-reg').value === 'yes';
        document.getElementById('aq-price-val').textContent = fmtMan(pr * 10000);
        var r = calcAcquisitionTax(pr, cnt, over85, first, reg);
        document.getElementById('aq-tax').textContent = fmtKRW(r.totalTax);
        document.getElementById('aq-rate').textContent = '기본세율 ' + r.baseRatePct + '% + 교육·농특세';
        document.getElementById('aq-broker').textContent = fmtKRW(r.brokerageWithVat);
        document.getElementById('aq-brate').textContent = '법정 상한 ' + r.brokerRatePct + '% (+VAT 10%)';
        document.getElementById('aq-total').textContent = fmtKRW(r.totalClosingCost);
        document.getElementById('aq-relief').textContent = r.firstHomeRelief > 0 ? ('생애최초 ' + fmtKRW(r.firstHomeRelief) + ' 감면 반영') : '취득세 + 중개보수 합계';
        UtilCharts.renderBar('chart-aq', [
          { label: '취득세', value: r.acqTax/10000, display: Math.round(r.acqTax/10000)+'만', color: '#BE123C' },
          { label: '교육+농특세', value: (r.eduTax+r.ruralTax)/10000, display: Math.round((r.eduTax+r.ruralTax)/10000)+'만', color: '#D97706' },
          { label: '중개보수(VAT)', value: r.brokerageWithVat/10000, display: Math.round(r.brokerageWithVat/10000)+'만', color: '#1D4ED8' }
        ], { ariaLabel: '부동산 취득 부대비용 구성' });
      }
      ['aq-price','aq-cnt','aq-area','aq-first','aq-reg'].forEach(function(id){
        document.getElementById(id).addEventListener('input', run);
        document.getElementById(id).addEventListener('change', run);
      });
      run();
    })();
  </script>""",
    },
    {
        "path": "kr/housing-subscription-score.html",
        "tag": "청약 가점제",
        "tag_cls": "tag-indigo",
        "card_title": "주택 청약 가점 계산기 (84점 만점 · 배우자 통장 합산)",
        "card_desc": "무주택기간(32점), 부양가족 수(35점), 청약통장 가입기간(17점)과 배우자 통장 합산 최대 3점 보너스를 즉시 계산합니다.",
        "title": "아파트 청약 가점 계산기 (84점 만점 · 배우자 통장 합산 반영) | UtilKey",
        "desc": "무주택기간, 부양가족 수, 본인 및 배우자 청약통장 가입기간 합산(최대 3점)을 반영해 내 청약 가점과 수도권 당첨 경쟁력을 확인하세요.",
        "body": """    <nav class="breadcrumb"><a href="/">홈</a> / <a href="/kr/">한국 세무·급여</a> / <span>청약 가점 계산기</span></nav>
    <h1 class="page-title">주택 청약 가점 계산기 (84점 만점 · 배우자 합산)</h1>
    <p class="page-desc">민영주택 일반공급 가점제 3대 항목(무주택 32점 + 부양가족 35점 + 통장기간 17점)과 배우자 청약통장 가입기간 합산 보너스(최대 3점)를 즉시 산출합니다.</p>
    <div class="tool-grid">
      <div class="panel">
        <div class="field">
          <div class="field-head"><label for="hs-home">무주택 기간 (만 30세 또는 혼인신고일 기준)</label><span id="hs-home-val" class="field-val">8년</span></div>
          <input id="hs-home" type="range" min="0" max="15" step="1" value="8" />
        </div>
        <div class="field">
          <div class="field-head"><label for="hs-dep">부양가족 수 (본인 제외 · 배우자/자녀/직계존속)</label><span id="hs-dep-val" class="field-val">2명</span></div>
          <input id="hs-dep" type="range" min="0" max="6" step="1" value="2" />
        </div>
        <div class="field">
          <div class="field-head"><label for="hs-acc">본인 청약통장 가입기간</label><span id="hs-acc-val" class="field-val">10년</span></div>
          <input id="hs-acc" type="range" min="0" max="15" step="1" value="10" />
        </div>
        <div class="field">
          <label for="hs-sp" style="display:block;font-size:13px;font-weight:700;margin-bottom:6px;">배우자 청약통장 가입기간 (합산 최대 3점)</label>
          <select id="hs-sp"><option value="0" selected>미혼 / 배우자 통장 없음</option><option value="1">배우자 1년 이상 (+2점)</option><option value="2">배우자 2년 이상 (+3점 최대)</option></select>
        </div>
      </div>
      <div>
        <div class="kpi-grid">
          <div class="kpi"><div class="kpi-label">총 청약 가점 (84점 만점)</div><div id="hs-total" class="kpi-num c-indigo">-</div><div id="hs-tier" class="kpi-sub">-</div></div>
          <div class="kpi"><div class="kpi-label">무주택 + 부양가족</div><div id="hs-hd" class="kpi-num c-blue">-</div><div id="hs-hd-sub" class="kpi-sub">-</div></div>
          <div class="kpi"><div class="kpi-label">청약통장 점수 (17점 만점)</div><div id="hs-ap" class="kpi-num c-emerald">-</div><div id="hs-sp-sub" class="kpi-sub">-</div></div>
        </div>
        <div class="chart-box">
          <div class="chart-title">항목별 취득 점수 vs 만점 구성 (점)</div>
          <div id="chart-hs" class="chart-svg-wrap"></div>
        </div>
      </div>
    </div>""",
        "article": """      <h2>부양가족 오류로 당첨이 취소되는 가장 흔한 실수 2가지</h2>
      <ul>
        <li><strong>본인은 부양가족 수에서 제외:</strong> 3인 가족(본인+배우자+자녀 1명)이라면 부양가족 수는 3명이 아니라 <strong>2명(15점)</strong>입니다.</li>
        <li><strong>부모님(직계존속) 3년 등본 합가 요건:</strong> 부모님을 부양가족에 넣으려면 입주자모집공고일 기준 최근 <strong>3년 이상 계속 동일한 주민등록등본</strong>에 등재되어 있어야 하며, 부모님 역시 무주택(만 60세 이상 유주택 예외는 공공·민영별 규정 확인 필수) 요건을 충족해야 합니다.</li>
      </ul>""",
        "faqs": [
            ("만 30세 이전에 결혼하면 무주택기간은 언제부터 계산되나요?", "만 30세 이전에 혼인신고를 했다면 혼인신고일로부터 무주택기간을 기산하므로 미혼보다 훨씬 빠르게 무주택 가점을 쌓을 수 있습니다."),
            ("본인 청약통장이 이미 15년(17점 만점)인데 배우자 합산으로 20점이 되나요?", "아니요. 배우자 통장 합산 최대 3점 보너스를 더하더라도 청약통장 항목의 총 상한선은 17점입니다."),
            ("가점이 50점 미만이면 서울·수도권 청약은 불가능한가요?", "전용 85㎡ 이하에서도 비규제지역은 추첨제 비율이 60% 이상이고, 생애최초·신혼부부 특별공급은 가점과 무관하게 추첨 물량이 배정되므로 추첨제와 특별공급을 병행 공략할 수 있습니다."),
            ("배우자와 세대가 분리되어 있어도 부양가족에 포함되나요?", "네. 배우자는 주민등록이 분리되어 있어도 동일 세대로 간주하여 부양가족 1명에 포함됩니다."),
        ],
        "script": """  <script>
    (function(){
      function run(){
        var h = +document.getElementById('hs-home').value;
        var d = +document.getElementById('hs-dep').value;
        var a = +document.getElementById('hs-acc').value;
        var sp = +document.getElementById('hs-sp').value;
        document.getElementById('hs-home-val').textContent = h >= 15 ? '15년 이상' : h + '년';
        document.getElementById('hs-dep-val').textContent = d >= 6 ? '6명 이상' : d + '명';
        document.getElementById('hs-acc-val').textContent = a >= 15 ? '15년 이상' : a + '년';
        var r = calcSubscriptionScore(h, d, a, sp);
        document.getElementById('hs-total').textContent = r.total + '점 / 84점';
        document.getElementById('hs-tier').textContent = r.tier;
        document.getElementById('hs-hd').textContent = (r.homelessPts + r.depPts) + '점';
        document.getElementById('hs-hd-sub').textContent = '무주택 ' + r.homelessPts + ' + 부양 ' + r.depPts;
        document.getElementById('hs-ap').textContent = r.accPts + '점 / 17점';
        document.getElementById('hs-sp-sub').textContent = r.spouseBonus > 0 ? ('배우자 합산 +' + r.spouseBonus + '점 반영') : '본인 통장 단독 기준';
        UtilCharts.renderBar('chart-hs', [
          { label: '무주택 (32)', value: r.homelessPts, display: r.homelessPts + '점', color: '#1D4ED8' },
          { label: '부양가족 (35)', value: r.depPts, display: r.depPts + '점', color: '#4338CA' },
          { label: '청약통장 (17)', value: r.accPts, display: r.accPts + '점', color: '#047857' }
        ], { ariaLabel: '청약 가점 항목별 점수' });
      }
      ['hs-home','hs-dep','hs-acc','hs-sp'].forEach(function(id){
        document.getElementById(id).addEventListener('input', run);
        document.getElementById(id).addEventListener('change', run);
      });
      run();
    })();
  </script>""",
    },
]
