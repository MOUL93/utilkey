"""Original, High-Density Pillar Guides for YMYL E-E-A-T & FinOps — SSOT: data/rates.json."""
import json
import os

_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
with open(os.path.join(_ROOT, "data", "rates.json"), encoding="utf-8") as _f:
    _R = json.load(_f)

_K26 = _R["krRates"]["2026"]
_K27 = _R["krRates"]["2027"]
_UPDATED = _R["meta"]["updated"]

_MW26_MO = round(_K26["minHourly"] * 209)
_MW27_MO = round(_K27["minHourly"] * 209)
_MW_DIFF = _MW27_MO - _MW26_MO
_LTC26_PCT = _K26["ltcOfNhis"] * 100
_LTC27_PCT = _K27["ltcOfNhis"] * 100
_LTC26_INC = _K26["nhisRate"] * _K26["ltcOfNhis"] * 100
_LTC27_INC = _K27["nhisRate"] * _K27["ltcOfNhis"] * 100
_PEN26_TOT = _K26["pensionEmpRate"] * 200
_PEN27_TOT = _K27["pensionEmpRate"] * 200
_PEN26_EMP = _K26["pensionEmpRate"] * 100
_PEN27_EMP = _K27["pensionEmpRate"] * 100
_PEN_CAP_MAN = _K27["pensionCap"] // 10000

_LLM_BY_ID = {m["id"]: m for m in _R["llmModels"]}
_FLASH = _LLM_BY_ID["gemini-3.8-flash"]
_SOL = _LLM_BY_ID["gpt-6.2-sol"]
_LUNA = _LLM_BY_ID["gpt-6-luna"]
_DS_OP = _LLM_BY_ID["deepseek-v4.1-offpeak"]
_DS_PRO_OP = _LLM_BY_ID["deepseek-v4-pro-offpeak"]
_HYDROGEN = _LLM_BY_ID["gemini-4-hydrogen"]
_NEON = _LLM_BY_ID["gemini-4-neon"]

GUIDE_PAGES = [
    {
        "path": "guides/2027-kr-tax-wage-changes.html",
        "tag": "2027 법령 총정리",
        "tag_cls": "tag-blue",
        "lang": "ko",
        "affiliate_key": "kr_tax",
        "published": "2026-12-15",
        "card_title": "2027년 달라지는 세법개정안·최저임금·국민연금·건보료·실업급여·DSR 총정리",
        "card_desc": "2026.12.2 국회 통과 2027 세법개정안(월세 1,400만·부양가족 300만·고배당 분리과세)과 4대보험·최저임금·실업급여 역전·지방 DSR 연장까지 단일 표로 정리합니다.",
        "title": "2027년 달라지는 세법개정안·최저임금·국민연금·실업급여·지방 DSR 총정리 | UtilKey",
        "desc": f"2027 세법개정안(월세 세액공제 1,400만 원, 부양가족 소득요건 300만/총급여 750만, 고배당 분리과세) 및 최저시급 {_K27['minHourly']:,}원, 국민연금 {_PEN27_TOT:.1f}%, 실업급여 하한 {_K27['unempDailyMin8h']:,}원, 지방 DSR 유예 2027.06.30 연장 총정리.",
        "body": f"""    <nav class="breadcrumb"><a href="/">홈</a> / <a href="/guides/">심층 가이드</a> / <span>2027 법령 총정리</span></nav>
    <article class="article" style="margin-top:0;">
      <div style="font-size:12px;font-weight:700;color:#0052FF;margin-bottom:8px;">2027 법령·세제 리서치 · 업데이트 {_UPDATED}</div>
      <h1 class="page-title">2027년 달라지는 세법개정안·최저임금·국민연금·건보료·실업급여 총정리</h1>
      <p>매년 1월은 직장인의 급여명세서 공제 항목과 연말정산 세법, 1인 사업자·프리랜서의 사회보험·인건비 예산이 동시에 바뀌는 분기점입니다. 아래 표는 <code>data/rates.json</code>에 반영된 2026년·2027년 공식 고시 기준과 <strong>2026년 12월 2일 국회 본회의를 통과한 2027년 세법개정안</strong>을 한눈에 비교한 핵심 매트릭스입니다.</p>
      <div class="table-wrap">
        <table>
          <thead><tr><th>항목</th><th>2026년 기준</th><th>2027년 기준</th><th>변동 폭 및 실무 영향</th></tr></thead>
          <tbody>
            <tr><td>최저시급</td><td>{_K26['minHourly']:,}원</td><td><strong>{_K27['minHourly']:,}원</strong></td><td>+{_K27['minHourly'] - _K26['minHourly']:,}원 (+{(_K27['minHourly']/_K26['minHourly']-1)*100:.1f}%)</td></tr>
            <tr><td>월 최저임금 (209시간)</td><td>{_MW26_MO:,}원</td><td><strong>{_MW27_MO:,}원</strong></td><td>월 +{_MW_DIFF:,}원 (연 +{_MW_DIFF*12:,}원)</td></tr>
            <tr><td>건강보험료율</td><td>{_K26['nhisRate']*100:.2f}% (근로자 {_K26['nhisEmpRate']*100:.3f}%)</td><td><strong>{_K27['nhisRate']*100:.2f}% 동결</strong></td><td>본보험료 요율 유지</td></tr>
            <tr><td>장기요양보험료율</td><td>건보료의 {_LTC26_PCT:.2f}%</td><td><strong>건보료의 {_LTC27_PCT:.2f}%</strong></td><td>소득 대비 {_LTC26_INC:.4f}% → {_LTC27_INC:.4f}%</td></tr>
            <tr><td>국민연금 보험료율</td><td>{_PEN26_TOT:.1f}% (근로자 {_PEN26_EMP:.2f}%)</td><td><strong>{_PEN27_TOT:.1f}% (근로자 {_PEN27_EMP:.1f}%)</strong></td><td>모수개혁 +0.5%p 인상 (기준소득 상한 {_PEN_CAP_MAN:,}만 원)</td></tr>
            <tr><td>실업급여 1일 하한액 (8h)</td><td>{_K26['unempDailyMin8h']:,}원</td><td><strong>{_K27['unempDailyMin8h']:,}원</strong></td><td>현행 상한액(68,100원) 380원 역전 → 시행령 개정 추진</td></tr>
            <tr><td>조기재취업수당 임금 제한</td><td>월 {_K26['earlyReempMonthlyCap']//10000:,}만 원 미만</td><td><strong>월 {_K27['earlyReempMonthlyCap']//10000:,}만 원 미만 유지</strong></td><td>재취업 세전 월급 300만 원 이상 지급 제외</td></tr>
            <tr><td>월세 세액공제 한도</td><td>연 1,000만 원</td><td><strong>연 1,400만 원 (2027 지출분)</strong></td><td>총급여 5,500만 이하 17%(최대 238만 원), 청년 15~34세 17% 특례</td></tr>
            <tr><td>부양가족 기본공제 소득요건</td><td>연 소득 100만 (총급여 500만)</td><td><strong>연 소득 300만 (총급여 750만)</strong></td><td>2027 귀속분부터 아르바이트·연금·파트타임 가족 공제 폭 확대</td></tr>
            <tr><td>고배당 배당소득 분리과세</td><td>금융소득 2,000만 초과 종합과세</td><td><strong>14% / 20% / 25% / 30% 분리과세</strong></td><td>2천만/3억/50억 구간 분리과세 + 자사주 소각('주주환원형') 기준 추가</td></tr>
            <tr><td>지방 주담대 스트레스 DSR</td><td>2단계 0.75% 유예</td><td><strong>2027.06.30까지 유예 연장 확정</strong></td><td>비수도권 0.75% 유지(수도권 일반 1.50% / 규제강화 3.00%)</td></tr>
          </tbody>
        </table>
      </div>
      <h2>1. 2026.12.2 국회 통과 '2027 세법개정안' 직장인·투자자 3대 핵심</h2>
      <ul>
        <li><strong>월세 세액공제 한도 연 1,400만 원 확대 (2027년 지출분부터):</strong> 기존 연 1,000만 원 한도가 <strong>1,400만 원</strong>으로 40% 상향됩니다. 총급여 5,500만 원 이하(종합소득 4,500만 원 이하) 무주택 세대주는 17% 적용 시 <strong>최대 238만 원</strong>을, 총급여 5,500만~8,000만 원 구간은 15%(만 15~34세 청년은 17% 특례)를 세액공제 받을 수 있습니다.</li>
        <li><strong>부양가족 기본공제 소득요건 3배 완화 (2027년 귀속분부터):</strong> 인적공제(1인당 150만 원)를 받기 위한 연간 소득금액 요건이 100만 원 이하에서 <strong>300만 원 이하</strong>로, 근로소득만 있는 경우 총급여 500만 원 이하에서 <strong>750만 원 이하</strong>로 완화됩니다. 단, 건강보험 피부양자 소득요건(연 2,000만 원 이하)과는 별개 기준이므로 연말정산과 건보 자격을 구분해 점검해야 합니다.</li>
        <li><strong>고배당기업 배당소득 분리과세 특례 및 '주주환원형' 신설:</strong> 요건을 충족한 고배당 상장기업의 배당소득은 금융소득종합과세(최고 49.5%) 대신 구간별 <strong>14%(2,000만 원 이하) / 20%(3억 원 이하) / 25%(50억 원 이하) / 30%(50억 원 초과)</strong> 분리과세가 정비되었으며, 국회 심의 과정에서 배당성향 외에 <strong>자사주 소각 실적('주주환원형')</strong> 기준이 추가되었습니다.</li>
      </ul>
      <h2>2. 직장인이 1월 급여명세서·고용·대출에서 반드시 대조할 4가지 경계값</h2>
      <ul>
        <li><strong>국민연금 상한선 ({_PEN_CAP_MAN:,}만 원) 전후 구간:</strong> 과세월급이 {_PEN_CAP_MAN:,}만 원 이상인 고소득 직장인은 기준소득월액 상한이 고정되므로 2027년 근로자 부담률 {_PEN27_EMP:.1f}% 적용 시 월 국민연금 상한액이 <strong>{round(_K27['pensionCap']*_K27['pensionEmpRate']):,}원</strong>으로 올라갑니다(2026년 {round(_K26['pensionCap']*_K26['pensionEmpRate']):,}원 대비 월 +{round(_K27['pensionCap']*(_K27['pensionEmpRate']-_K26['pensionEmpRate'])):,}원).</li>
        <li><strong>2027 실업급여 상·하한액 역전 및 시행령 개정:</strong> 최저시급 10,700원 연동 2027 구직급여 1일 하한액(<strong>{_K27['unempDailyMin8h']:,}원</strong>)이 현행 시행령 상한액(68,100원)을 380원 웃도는 역전이 발생해 고용노동부가 하한액 연동 시행령 개정을 추진 중입니다. 본 사이트 계산기는 2027년 구간에 보수적으로 하한액 기준 68,480원을 반영해 두었습니다.</li>
        <li><strong>비수도권 주담대 스트레스 DSR 2단계(0.75%) 유예 연장:</strong> 지방 부동산 경기 대응으로 비수도권 주택담보대출의 0.75% 유예가 <strong>2027년 6월 30일까지</strong> 연장 확정되었습니다. 지방 매수 예정자는 2027년 상반기 내 실행 여부에 따라 가산금리 적용 폭이 달라집니다.</li>
        <li><strong>주 15시간 단시간 근로자 경계 &amp; 비과세 식대:</strong> 주 15시간 이상 근무 시 주휴수당과 4대보험 가입 의무가 동시 발생하며, 월 20만 원 비과세 식대 분리 여부에 따라 월 실수령액이 3~5만 원 달라집니다.</li>
      </ul>
      <h2>3. N잡러·프리랜서·1인 사업자의 연초 세무·건보 타임라인</h2>
      <div class="table-wrap">
        <table>
          <thead><tr><th>시기</th><th>필수 신고·점검 항목</th><th>놓치면 발생하는 불이익</th></tr></thead>
          <tbody>
            <tr><td>1월 25일</td><td>부가가치세 확정신고 (일반·간이과세자)</td><td>무신고 가산세 20% + 납부지연가산세</td></tr>
            <tr><td>2월</td><td>직장인 연말정산 (신용카드·월세·연금저축·IRP)</td><td>공제 누락 시 5월 경정청구·합산신고 번거로움</td></tr>
            <tr><td>5월 1~31일</td><td>종합소득세 합산신고 (부업·3.3%·금융소득)</td><td>사업소득 미합산 시 추후 가산세 추징</td></tr>
            <tr><td>11월</td><td>건강보험 보수외소득(2,000만 초과) 재산정 고지</td><td>장기요양 {_LTC27_PCT:.2f}% 연동 소득월액보험료 12개월 별도 부과</td></tr>
          </tbody>
        </table>
      </div>
      <h2>4. 공식 법령·고시 1차 출처</h2>
      <ul>
        <li><a href="https://www.moef.go.kr" target="_blank" rel="noopener noreferrer" style="color:#0052FF;text-decoration:underline;">기획재정부 (2026.12.2 국회 통과 2027 세법개정안 보도자료)</a></li>
        <li><a href="https://www.nts.go.kr" target="_blank" rel="noopener noreferrer" style="color:#0052FF;text-decoration:underline;">국세청 (연말정산 월세·부양가족 공제 및 배당소득 과세 안내)</a></li>
        <li><a href="https://www.fsc.go.kr" target="_blank" rel="noopener noreferrer" style="color:#0052FF;text-decoration:underline;">금융위원회 (스트레스 DSR 3단계 및 지방 0.75% 유예 연장 고시)</a></li>
        <li><a href="https://www.moel.go.kr" target="_blank" rel="noopener noreferrer" style="color:#0052FF;text-decoration:underline;">고용노동부 (최저임금·구직급여 상·하한액 시행령 고시)</a></li>
        <li><a href="https://www.nhis.or.kr" target="_blank" rel="noopener noreferrer" style="color:#0052FF;text-decoration:underline;">국민건강보험공단 (건강보험료·장기요양보험료율 안내)</a></li>
        <li><a href="https://www.nps.or.kr" target="_blank" rel="noopener noreferrer" style="color:#0052FF;text-decoration:underline;">국민연금공단 (모수개혁 보험료율 및 기준소득월액 상·하한액)</a></li>
      </ul>
      <div class="callout callout-emerald">
        <strong>바로 시뮬레이션하기:</strong>
        <a href="/kr/salary-net-pay" style="text-decoration:underline;font-weight:700;">2027 연봉 실수령액 계산기</a> ·
        <a href="/kr/year-end-card-tax" style="text-decoration:underline;font-weight:700;">연말정산 카드·IRP 시뮬레이터</a> ·
        <a href="/kr/stress-dsr-loan-limit" style="text-decoration:underline;font-weight:700;">스트레스 DSR 한도 계산기</a> ·
        <a href="/kr/unemployment-benefit" style="text-decoration:underline;font-weight:700;">실업급여 계산기</a> ·
        <a href="/kr/minimum-wage" style="text-decoration:underline;font-weight:700;">2027 최저임금 계산기</a>
      </div>
    </article>""",
    },
    {
        "path": "guides/side-job-nhis-and-tax-playbook.html",
        "tag": "직장인 N잡 실무",
        "tag_cls": "tag-emerald",
        "lang": "ko",
        "affiliate_key": "kr_tax",
        "published": "2026-12-15",
        "card_title": "직장인 N잡러의 5월 종합소득세 합산과 건보료 2,000만 원 방어 전략",
        "card_desc": "회사 통보 여부 팩트체크, 누진세율 구간 점프 구조, 보수외소득 2,000만 원 및 금융소득 1,000만 원 경계 방어 실무.",
        "title": "직장인 부업 5월 종합소득세 합산신고 & 건보료 2,000만 원 방어 가이드 | UtilKey",
        "desc": "직장인이 3.3% 프리랜서·유튜브·애드센스·스마트스토어 부업 소득을 5월에 합산 신고할 때 알아야 할 세율 점프와 건보료 절감 전략.",
        "body": f"""    <nav class="breadcrumb"><a href="/">홈</a> / <a href="/guides/">심층 가이드</a> / <span>직장인 N잡 세무 실무</span></nav>
    <article class="article" style="margin-top:0;">
      <div style="font-size:12px;font-weight:700;color:#047857;margin-bottom:8px;">직장인 N잡 실무 · 업데이트 {_UPDATED}</div>
      <h1 class="page-title">직장인 N잡러의 5월 종합소득세 합산과 건보료 2,000만 원 방어 전략</h1>
      <p>회사에서 2월 연말정산을 마쳤더라도 같은 과세연도에 3.3% 원천징수 프리랜서 용역, 유튜브·애드센스 외화 수익, 스마트스토어·쿠팡파트너스 사업소득이 발생했다면 <strong>다음 해 5월 1일~31일 홈택스에서 근로소득과 부업 소득을 합산 신고</strong>해야 합니다.</p>
      <h2>1. 부업 사실이 회사에 알려지는 진짜 경로 vs 오해</h2>
      <div class="table-wrap">
        <table>
          <thead><tr><th>상황</th><th>회사 통보 여부</th><th>실무 근거</th></tr></thead>
          <tbody>
            <tr><td>5월 종합소득세 개인 합산신고</td><td><strong>통보 안 됨</strong></td><td>국세청 개인별 과세 정보(본인 계좌로 환급·납부)</td></tr>
            <tr><td>보수외소득 2,000만 초과 추가 건보료</td><td><strong>통보 안 됨</strong></td><td>소득월액보험료는 본인 주소지로 별도 고지서 발송</td></tr>
            <tr><td>다른 회사 4대보험 이중 취득 + 국민연금 상한 초과</td><td><strong>통보 가능</strong></td><td>상한({ _PEN_CAP_MAN:,}만 원) 초과 시 양쪽 사업장에 분담 비율 조정 통지</td></tr>
            <tr><td>연말정산 간소화 시 부업 관련 증빙 실수 제출</td><td><strong>본인 실수로 노출</strong></td><td>2월 연말정산에는 근로소득 관련 서류만 제출 필요</td></tr>
          </tbody>
        </table>
      </div>
      <h2>2. '매출'이 아니라 '소득금액(순이익)'이 두 개의 문턱을 결정한다</h2>
      <p>종합소득세 누진세율(6%~45%)과 국민건강보험법상 보수외소득 2,000만 원 판정 기준은 모두 <strong>총수입금액(매출)에서 필요경비를 뺀 소득금액</strong>입니다. 예를 들어 스마트스토어 연 매출이 4,500만 원이더라도 매입원가·택배비·광고비·수수료 등 필요경비가 2,700만 원이면 소득금액은 1,800만 원으로 <strong>추가 건보료는 0원</strong>입니다.</p>
      <h2>3. 가장 많이 걸리는 경계값 함정: 금융소득 1,000만 원 '절벽'</h2>
      <p>직장인 보수외소득 계산 시 이자·배당 소득은 <strong>연 1,000만 원 이하이면 0원으로 제외</strong>되지만, 1,000만 원을 단 1원이라도 초과(예: 1,001만 원)하면 초과분 1만 원이 아니라 <strong>1,001만 원 전액</strong>이 부업 사업소득과 합산됩니다. 부업 순이익이 1,500만 원인 직장인이 일반 계좌 배당 1,100만 원을 받으면 합산 보수외소득이 2,600만 원으로 뛰어 600만 원 초과분에 대해 건보료({_K27['nhisRate']*100:.2f}%)와 장기요양보험료({_LTC27_PCT:.2f}%)를 본인 100% 부담으로 내게 됩니다.</p>
      <h2>4. 합법적으로 소득금액과 세 부담을 줄이는 3단계 체크리스트</h2>
      <ol>
        <li><strong>사업용 카드 홈택스 등록:</strong> 노트북·소프트웨어 구독료·통신비·작업실 임차료·도서비 등 업무 지출을 전용 카드로 분리 결제하면 단순경비율/기준경비율 추계신고보다 간편장부 신고 시 경비 인정 폭이 커집니다.</li>
        <li><strong>배당·채권은 ISA·연금저축으로 격리:</strong> 중개형 ISA 계좌의 비과세·분리과세 수익과 연금저축 계좌 내 과세이연 배당은 보수외소득 1,000만 원 합산에서 제외됩니다.</li>
        <li><strong>한계세율 24% 이상 구간에서 연금저축·IRP 900만 원 활용:</strong> 부업 합산으로 과세표준이 5,000만 원(세율 24%)을 넘었다면 연금 세액공제(최대 118.8만~148.5만 원)로 5월 추가 납부 세액을 직접 상쇄하세요.</li>
      </ol>
      <h2>5. 공식 1차 출처</h2>
      <ul>
        <li><a href="https://www.law.go.kr/법령/국민건강보험법" target="_blank" rel="noopener noreferrer" style="color:#0052FF;text-decoration:underline;">국가법령정보센터 — 국민건강보험법 제69조·제71조 (소득월액보험료)</a></li>
        <li><a href="https://www.nts.go.kr" target="_blank" rel="noopener noreferrer" style="color:#0052FF;text-decoration:underline;">국세청 — 종합소득세 합산신고 및 경비율 안내</a></li>
      </ul>
      <div class="callout">
        <strong>관련 계산기:</strong>
        <a href="/kr/side-job-health-insurance" style="text-decoration:underline;font-weight:700;">직장인 부업 건보료 계산기</a> ·
        <a href="/kr/freelancer-tax-refund" style="text-decoration:underline;font-weight:700;">3.3% 종소세 환급 예측기</a> ·
        <a href="/kr/simplified-vs-general-tax" style="text-decoration:underline;font-weight:700;">간이 vs 일반과세자 비교기</a>
      </div>
    </article>""",
    },
    {
        "path": "guides/irp-severance-and-pension-strategy.html",
        "tag": "퇴직·연금 절세",
        "tag_cls": "tag-indigo",
        "lang": "ko",
        "affiliate_key": "kr_tax",
        "published": "2026-12-15",
        "card_title": "퇴직금 IRP 과세이연과 연금저축 900만 원 조합 실전 전략",
        "card_desc": "퇴직금 전용 IRP와 세액공제용 IRP 분리 원칙, 11년차 40% 감면 구조, 60일 이내 과세이연 환급 절차를 정리합니다.",
        "title": "퇴직금 IRP 과세이연·연금수령 30~40% 절세 & 연금저축 조합 전략 | UtilKey",
        "desc": "퇴직소득세 과세이연 원리, 11년차 이후 40% 감면 조건, 퇴직금 전용 IRP 분리 이유와 연금저축+IRP 900만 원 최적 배분 전략.",
        "body": f"""    <nav class="breadcrumb"><a href="/">홈</a> / <a href="/guides/">심층 가이드</a> / <span>퇴직금·IRP 절세 전략</span></nav>
    <article class="article" style="margin-top:0;">
      <div style="font-size:12px;font-weight:700;color:#4338CA;margin-bottom:8px;">퇴직·연금 절세 · 업데이트 {_UPDATED}</div>
      <h1 class="page-title">퇴직금 IRP 과세이연과 연금저축 900만 원 조합 실전 전략</h1>
      <p>이직이나 은퇴로 퇴직금을 수령할 때 가장 빈번하고 치명적인 실수는 <strong>퇴직금 수령 IRP 계좌와 개인 세액공제용 IRP 계좌를 하나로 합쳐 쓰는 것</strong>입니다. 소득세법상 퇴직소득세 과세이연 구조와 계좌 분리 원칙을 정리했습니다.</p>
      <h2>1. 퇴직금 전용 IRP와 세액공제용 IRP를 반드시 분리해야 하는 이유</h2>
      <p>IRP는 법정 사유(무주택 주택구입·전세보증금·6개월 이상 요양 등)를 제외하면 부분 인출이 불가하고 <strong>전액 해지</strong>만 가능합니다. 만약 개인 세액공제 납입금과 퇴직금이 섞인 계좌를 중도 해지하면, 세액공제를 받았던 개인 납입금과 운용수익 전체에 <strong>16.5% 기타소득세</strong>가 부과됩니다. 반면 퇴직금만 단독 입금한 전용 IRP는 해지하더라도 원래 냈어야 할 퇴직소득세(실효세율 2~8%대)만 정산하면 불이익이 없습니다.</p>
      <h2>2. 연금 수령 시 세금 감면 구조 (1~10년차 30% → 11년차 40%)</h2>
      <div class="table-wrap">
        <table>
          <thead><tr><th>수령 방식</th><th>적용 세율 및 감면</th><th>핵심 제약·조건</th></tr></thead>
          <tbody>
            <tr><td>일시금 수령 (IRP 해지 포함)</td><td>퇴직소득세 100% 원천징수</td><td>과세이연 종료, 원금 즉시 자유 사용</td></tr>
            <tr><td>IRP 연금 수령 (1~10년차)</td><td><strong>퇴직소득세의 70%만 납부 (30% 감면)</strong></td><td>만 55세 이후 + 연간 연금수령한도 이내 인출</td></tr>
            <tr><td>IRP 연금 수령 (11년차 이후)</td><td><strong>퇴직소득세의 60%만 납부 (40% 감면)</strong></td><td>10년 차까지 한도 내 수령 유지 시 자동 적용</td></tr>
          </tbody>
        </table>
      </div>
      <h2>3. 60일 이내 과세이연 환급 &amp; 연금저축+IRP 최적 납입 순서</h2>
      <ol>
        <li><strong>퇴직금을 일반 계좌로 받았다면 60일 골든타임 활용:</strong> 퇴직일로부터 60일 이내에 퇴직급여 전액(또는 일부)을 IRP 계좌로 입금하고 금융기관에 과세이연 신청을 하면, 이미 원천징수된 퇴직소득세를 계좌로 환급받아 세전 원금 전체를 복리 운용할 수 있습니다.</li>
        <li><strong>1순위 — 연금저축펀드 연 600만 원:</strong> 안전자산 30% 의무가 없어 주식형 ETF 100% 운용이 가능하고 중도 부분 인출 유연성이 높습니다.</li>
        <li><strong>2순위 — 개인 세액공제용 IRP 연 300만 원:</strong> 연금저축과 합산해 세액공제 최대 한도 900만 원(총급여 5,500만 이하 16.5% = 148.5만 원, 초과 13.2% = 118.8만 원 환급)을 채웁니다.</li>
        <li><strong>3순위 — 퇴직금 전용 IRP 별도 개설:</strong> 수수료(운용·자산관리수수료)가 면제되는 증권사 다이렉트 IRP를 퇴직금 전용으로 따로 열어 관리하세요.</li>
      </ol>
      <h2>4. 공식 1차 출처</h2>
      <ul>
        <li><a href="https://www.law.go.kr/법령/소득세법" target="_blank" rel="noopener noreferrer" style="color:#0052FF;text-decoration:underline;">국가법령정보센터 — 소득세법 제48조(퇴직소득공제)·제55조·제146조</a></li>
        <li><a href="https://www.nts.go.kr" target="_blank" rel="noopener noreferrer" style="color:#0052FF;text-decoration:underline;">국세청 — 연금계좌 세액공제 및 퇴직소득 과세이연 안내</a></li>
      </ul>
      <div class="callout callout-emerald">
        <strong>직접 계산해 보기:</strong>
        <a href="/kr/severance-irp-tax" style="text-decoration:underline;font-weight:700;">퇴직금 일시금 vs IRP 세금 비교기</a> ·
        <a href="/kr/year-end-card-tax" style="text-decoration:underline;font-weight:700;">연말정산 카드·IRP 환급 시뮬레이터</a>
      </div>
    </article>""",
    },
    {
        "path": "guides/llm-api-pricing-and-optimization.html",
        "tag": "AI FinOps",
        "tag_cls": "tag-amber",
        "lang": "en",
        "affiliate_key": "en_ai",
        "published": "2026-12-15",
        "card_title": "How to Cut Production LLM API Costs by 70%+ Without Losing Quality",
        "card_desc": "Engineering playbook covering tiered model routing, prompt caching prefixes, Batch API 50% discounts, and Jan 1, 2027 Gemini pricing shifts.",
        "title": "How to Cut Production LLM API Costs by 70%+ (2026–2027 FinOps Guide) | UtilKey",
        "desc": "Engineering FinOps guide to reducing OpenAI, Anthropic Claude, Google Gemini, and DeepSeek API spend via tiered routing, prompt caching, and batch pipelines.",
        "body": f"""    <nav class="breadcrumb"><a href="/">Home</a> / <a href="/guides/">Guides</a> / <span>LLM API Cost Optimization</span></nav>
    <article class="article" style="margin-top:0;">
      <div style="font-size:12px;font-weight:700;color:#B45309;margin-bottom:8px;">AI FinOps · Updated {_UPDATED}</div>
      <h1 class="page-title">How to Cut Production LLM API Costs by 70%+ Without Losing Quality</h1>
      <p>Most AI applications overspend on inference by routing every endpoint to a single flagship model. In real production traffic, <strong>75% to 85% of requests are classification, extraction, JSON formatting, or short RAG lookups</strong> that Ultra-Budget tiers solve at roughly 5% of frontier cost.</p>
      <h2>1. Live Rate Spread Across Tiers (SSOT: Dec 2026 List Rates)</h2>
      <div class="table-wrap">
        <table>
          <thead><tr><th>Tier Example</th><th>Input / 1M</th><th>Cached Input / 1M</th><th>Output / 1M</th><th>Cost Multiplier vs Ultra-Budget</th></tr></thead>
          <tbody>
            <tr><td>{_LUNA['name']} (Ultra-Budget)</td><td>${_LUNA['inputPer1M']:.2f}</td><td>${_LUNA['cachedInPer1M']:.2f}</td><td>${_LUNA['outputPer1M']:.2f}</td><td>1.0× baseline</td></tr>
            <tr><td>{_DS_OP['name']} (Off-Peak)</td><td>${_DS_OP['inputPer1M']:.2f}</td><td>${_DS_OP['cachedInPer1M']:.3f}</td><td>${_DS_OP['outputPer1M']:.2f}</td><td>1.2×–1.5×</td></tr>
            <tr><td>{_DS_PRO_OP['name']} (Reasoning Value)</td><td>${_DS_PRO_OP['inputPer1M']:.2f}</td><td>${_DS_PRO_OP['cachedInPer1M']:.3f}</td><td>${_DS_PRO_OP['outputPer1M']:.2f}</td><td>4.0×–6.6×</td></tr>
            <tr><td>{_FLASH['name']} (Dec 2026 → Jan 1, 2027)</td><td>${_FLASH['inputPer1M']:.2f} → ${_FLASH['jan2027']['inputPer1M']:.2f}</td><td>${_FLASH['cachedInPer1M']:.3f} → ${_FLASH['jan2027']['cachedInPer1M']:.2f}</td><td>${_FLASH['outputPer1M']:.2f} → ${_FLASH['jan2027']['outputPer1M']:.2f}</td><td>7.5× → 15.0×</td></tr>
            <tr><td>{_HYDROGEN['name']} (Gemini 4 Workhorse)</td><td>${_HYDROGEN['inputPer1M']:.2f}</td><td>${_HYDROGEN['cachedInPer1M']:.3f}</td><td>${_HYDROGEN['outputPer1M']:.2f}</td><td>15.0× (95% cache hit)</td></tr>
            <tr><td>{_SOL['name']} (Flagship)</td><td>${_SOL['inputPer1M']:.2f}</td><td>${_SOL['cachedInPer1M']:.2f}</td><td>${_SOL['outputPer1M']:.2f}</td><td>20.0×</td></tr>
            <tr><td>{_NEON['name']} (Fast Frontier)</td><td>${_NEON['inputPer1M']:.2f}</td><td>${_NEON['cachedInPer1M']:.2f}</td><td>${_NEON['outputPer1M']:.2f}</td><td>30.0× (95% cache hit)</td></tr>
          </tbody>
        </table>
      </div>
      <h2>2. Four High-Leverage FinOps Levers (Ordered by Effort vs Savings)</h2>
      <ol>
        <li><strong>Freeze Static Prompt Prefixes for Cache Hits:</strong> Prompt caching requires byte-identical prefixes. Move dynamic timestamps, request IDs, and user names to the <em>final</em> user turn so system instructions, tool schemas, and few-shot examples stay hot in cache (90–98% input discount).</li>
        <li><strong>Two-Tier Confidence Routing:</strong> Run an Ultra-Budget classifier/worker first and escalate to Flagship/Frontier only when schema validation fails, tool depth exceeds 2 hops, or the user is on a paid pro plan.</li>
        <li><strong>Offload Non-Realtime Jobs to Batch APIs (50% Flat Discount):</strong> Nightly ETL, document indexing, evaluations, and bulk translations rarely need sub-second latency. Queuing them via 24-hour Batch APIs immediately halves both input and output token spend.</li>
        <li><strong>Constrain Output Verbosity:</strong> Because output tokens cost 4× to 5× more than uncached input tokens (and up to 100× cached input), enforce compact JSON keys and set strict <code>max_tokens</code> ceilings on every programmatic endpoint.</li>
      </ol>
      <h2>3. Official Vendor Pricing Documentation</h2>
      <ul>
        <li><a href="https://openai.com/api/pricing/" target="_blank" rel="noopener noreferrer" style="color:#0052FF;text-decoration:underline;">OpenAI API Official Pricing</a></li>
        <li><a href="https://www.anthropic.com/pricing" target="_blank" rel="noopener noreferrer" style="color:#0052FF;text-decoration:underline;">Anthropic Claude API Official Pricing</a></li>
        <li><a href="https://ai.google.dev/gemini-api/docs/pricing" target="_blank" rel="noopener noreferrer" style="color:#0052FF;text-decoration:underline;">Google Gemini API Official Pricing</a></li>
        <li><a href="https://api-docs.deepseek.com/quick_start/pricing" target="_blank" rel="noopener noreferrer" style="color:#0052FF;text-decoration:underline;">DeepSeek API Pricing &amp; Off-Peak Schedule</a></li>
      </ul>
      <div class="callout">
        <strong>Model your own traffic:</strong>
        <a href="/en/ai-api-cost-calculator" style="text-decoration:underline;font-weight:700;">Open the LLM &amp; AI API Token Cost Calculator →</a>
      </div>
    </article>""",
    },
    {
        "path": "guides/regional-nhis-vs-voluntary-36m.html",
        "tag": "퇴사 건보료 전략",
        "tag_cls": "tag-blue",
        "lang": "ko",
        "affiliate_key": "kr_tax",
        "published": "2026-12-15",
        "card_title": "퇴사 후 지역건보료 폭탄 막는 임의계속가입 36개월 신청 조건·기한 총정리",
        "card_desc": "피부양자 등재 vs 임의계속가입 vs 일반 지역가입자 3가지 선택지의 우선순위, 2개월 기한, 재산 1억 공제 경계값을 정리합니다.",
        "title": "퇴사 후 지역건보료 vs 임의계속가입 36개월 신청 기한·조건 총정리 | UtilKey",
        "desc": "퇴사 직후 건강보험료 부담을 최소화하는 피부양자·임의계속가입·지역가입자 비교 기준과 재산 1억 공제, 자동차 폐지 반영 안내.",
        "body": f"""    <nav class="breadcrumb"><a href="/">홈</a> / <a href="/guides/">심층 가이드</a> / <span>퇴사 건보료 절감</span></nav>
    <article class="article" style="margin-top:0;">
      <div style="font-size:12px;font-weight:700;color:#0052FF;margin-bottom:8px;">건강보험 실무 · 업데이트 {_UPDATED}</div>
      <h1 class="page-title">퇴사 후 지역건보료 폭탄 막는 임의계속가입 36개월 신청 조건·기한 총정리</h1>
      <p>직장가입자가 퇴사하면 건강보험 자격이 지역가입자로 자동 전환됩니다. 퇴사 직후 반드시 검토해야 할 의사결정 순서는 <strong>① 가족 직장가입자 피부양자 등재(월 0원) → ② 임의계속가입(최대 36개월) vs ③ 일반 지역가입자</strong> 순입니다.</p>
      <h2>1. 퇴사 후 3가지 건강보험 선택지 핵심 비교</h2>
      <div class="table-wrap">
        <table>
          <thead><tr><th>선택지</th><th>핵심 자격 요건</th><th>보험료 산정 기준</th><th>유리한 대표 케이스</th></tr></thead>
          <tbody>
            <tr><td><strong>1순위: 피부양자 등재</strong></td><td>연소득 2,000만 이하 + 재산세 과표 5.4억 이하(9억 이하 시 연소득 1,000만 이하)</td><td><strong>월 0원</strong></td><td>배우자·자녀가 직장가입자이고 요건 충족 시</td></tr>
            <tr><td><strong>2순위: 임의계속가입</strong></td><td>퇴사 전 18개월 내 직장가입자 자격 통산 <strong>1년(365일) 이상</strong></td><td>퇴사 전 12개월 평균 보수월액 × {_K27['nhisEmpRate']*100:.3f}% (+장기요양 {_LTC27_PCT:.2f}%)</td><td>수도권 자가·고액 전세 보유자, 전년도 고소득 퇴사자</td></tr>
            <tr><td><strong>3순위: 일반 지역가입자</strong></td><td>별도 신청 불필요 (자동 전환)</td><td>소득 점수 + 재산 점수(기본공제 1억, 자동차 폐지)</td><td>무주택·전세보증금 소액 + 퇴사 후 소득 0원(최저보험료 구간)</td></tr>
          </tbody>
        </table>
      </div>
      <h2>2. 절대 놓치면 안 되는 신청 기한과 중도 탈퇴 전략</h2>
      <ul>
        <li><strong>신청 기한:</strong> 퇴사 후 최초로 받은 <strong>지역가입자 보험료 고지서의 납부기한으로부터 2개월 이내</strong>. 하루라도 지나면 국민건강보험공단 전산상 신청이 원천 차단됩니다.</li>
        <li><strong>유지 기간과 탈퇴 유연성:</strong> 퇴사일 다음 날부터 최대 <strong>36개월</strong>까지 유지 가능하며, 중간에 소득이 줄거나 재산을 매도해 일반 지역가입자 보험료가 더 저렴해지면 <strong>언제든 임의계속 탈퇴 신청</strong>이 가능합니다(단, 2개월 이상 체납 시 자동 자격 상실).</li>
        <li><strong>2024년 이후 개편의 경계값:</strong> 자동차 부과가 전면 폐지되고 재산 기본공제가 1억 원으로 일괄 상향되었기 때문에, 과거처럼 "무조건 임의계속이 싸다"는 공식은 깨졌습니다. 반드시 공시가격·전세보증금(30% 평가 후 1억 공제)과 직전 12개월 급여를 숫자로 비교해야 합니다.</li>
      </ul>
      <h2>3. 공식 1차 출처</h2>
      <ul>
        <li><a href="https://www.law.go.kr/법령/국민건강보험법" target="_blank" rel="noopener noreferrer" style="color:#0052FF;text-decoration:underline;">국가법령정보센터 — 국민건강보험법 제110조 (실업자에 대한 특례 · 임의계속가입)</a></li>
        <li><a href="https://www.nhis.or.kr" target="_blank" rel="noopener noreferrer" style="color:#0052FF;text-decoration:underline;">국민건강보험공단 — 임의계속가입 제도 및 지역가입자 부과체계 안내</a></li>
      </ul>
      <div class="callout callout-emerald">
        <strong>내 상황 바로 계산하기:</strong>
        <a href="/kr/regional-vs-voluntary-nhis" style="text-decoration:underline;font-weight:700;">지역건보료 vs 임의계속가입 36개월 비교기</a> ·
        <a href="/kr/nhis-dependent-eligibility" style="text-decoration:underline;font-weight:700;">피부양자 자격·탈락 판독기</a>
      </div>
    </article>""",
    },
    {
        "path": "guides/loan-refinance-break-even-guide.html",
        "tag": "대출·이자 절감",
        "tag_cls": "tag-emerald",
        "lang": "ko",
        "affiliate_key": "kr_realestate",
        "published": "2026-12-15",
        "card_title": "대환대출 갈아타기 전 중도상환수수료 손익분기 계산법과 금리인하요구권",
        "card_desc": "주담대·신용대출 갈아타기 시 중도상환수수료·인지세·채권비용을 포함한 진짜 손익분기 계산법과 실행 전 3단계 체크리스트.",
        "title": "대환대출 갈아타기 손익분기 계산법 & 금리인하요구권 활용 가이드 | UtilKey",
        "desc": "중도상환수수료와 인지세를 반영한 대환대출 손익분기 계산 방법 및 갈아타기 전 기존 은행 금리인하요구권 활용 순서 안내.",
        "body": f"""    <nav class="breadcrumb"><a href="/">홈</a> / <a href="/guides/">심층 가이드</a> / <span>대환대출 손익분기</span></nav>
    <article class="article" style="margin-top:0;">
      <div style="font-size:12px;font-weight:700;color:#047857;margin-bottom:8px;">금융 실무 · 업데이트 {_UPDATED}</div>
      <h1 class="page-title">대환대출 갈아타기 전 중도상환수수료 손익분기 계산법과 금리인하요구권</h1>
      <p>신규 대출 금리가 기존보다 0.5%p 낮다고 해서 무조건 갈아타기가 유리한 것은 아닙니다. 대환 시점에는 <strong>중도상환수수료 + 인지세(은행과 50% 분담) + 국민주택채권 할인비용</strong>이 선불 현금으로 빠져나가기 때문에, 실제 대출 유지 예정 기간이 본전 회수 개월 수(손익분기)보다 길어야 진짜 이득이 됩니다.</p>
      <h2>1. 대환대출 실행 전 부대비용 구조 체크표</h2>
      <div class="table-wrap">
        <table>
          <thead><tr><th>비용 항목</th><th>부담 기준</th><th>절감 포인트</th></tr></thead>
          <tbody>
            <tr><td>중도상환수수료</td><td>잔존일수 비례 일할 계산 (통상 3년 경과 시 면제)</td><td>2년 9~10개월 차라면 3년 만료 직후 실행 검토</td></tr>
            <tr><td>인지세 (50% 본인 부담)</td><td>1억 초과~10억 이하 총 15만 원(본인 7.5만 원)</td><td>5,000만 원 이하 비과세</td></tr>
            <tr><td>스트레스 DSR 3단계 재심사</td><td>대환 시 신규 한도 기준 적용 가능성 확인</td><td>증액 없는 단순 대환 특례 여부 은행별 사전 확인</td></tr>
          </tbody>
        </table>
      </div>
      <h2>2. 수수료 0원부터 시작하는 대환 의사결정 3단계</h2>
      <ol>
        <li><strong>기존 은행 금리인하요구권 선신청:</strong> 연봉 인상, 승진, 신용점수 상승, 기존 부채 상환이 있었다면 중도상환수수료·인지세 0원으로 기존 은행 금리를 먼저 인하해 보세요.</li>
        <li><strong>손익분기 개월 수 검증:</strong> <code>총 갈아타기 비용 ÷ 월 이자 절감액</code>으로 회수 개월 수를 산출합니다. 향후 매도·전세 만기·상환 계획이 손익분기보다 최소 12개월 이상 길어야 안전마진이 확보됩니다.</li>
        <li><strong>상환방식 변경 착시 주의:</strong> 만기를 새로 30년으로 늘리면 월 납입액은 줄어들지만 총 이자 지출은 오히려 늘어날 수 있습니다. 반드시 <strong>동일 잔여 만기 기준 총 이자 차액</strong>으로 비교하세요.</li>
      </ol>
      <h2>3. 공식 1차 출처</h2>
      <ul>
        <li><a href="https://www.fsc.go.kr" target="_blank" rel="noopener noreferrer" style="color:#0052FF;text-decoration:underline;">금융위원회 — 대환대출 인프라 및 중도상환수수료 개편·스트레스 DSR 안내</a></li>
        <li><a href="https://finlife.fss.or.kr" target="_blank" rel="noopener noreferrer" style="color:#0052FF;text-decoration:underline;">금융감독원 금융상품한눈에 — 주택담보대출 금리 비교</a></li>
      </ul>
      <div class="callout">
        <strong>내 대출로 바로 계산:</strong>
        <a href="/kr/loan-refinance-calculator" style="text-decoration:underline;font-weight:700;">주담대·신용대출 대환 손익분기 계산기</a> ·
        <a href="/kr/stress-dsr-loan-limit" style="text-decoration:underline;font-weight:700;">스트레스 DSR 3단계 한도 계산기</a>
      </div>
    </article>""",
    },
    {
        "path": "guides/saas-churn-ltv-playbook.html",
        "tag": "B2B SaaS FinOps",
        "tag_cls": "tag-amber",
        "lang": "en",
        "affiliate_key": "en_saas",
        "published": "2026-12-15",
        "card_title": "Understanding SaaS Churn Ceilings, LTV:CAC Ratios, and Net Negative Churn",
        "card_desc": "Why cutting monthly churn from 6% to 3% doubles steady-state MRR faster than doubling ad spend, with unit economics formulas and benchmarks.",
        "title": "SaaS Churn Ceiling, LTV:CAC & Net Revenue Retention Guide | UtilKey",
        "desc": "Practical SaaS unit economics guide explaining how monthly revenue churn caps MRR growth and how expansion revenue unlocks uncapped compounding.",
        "body": f"""    <nav class="breadcrumb"><a href="/">Home</a> / <a href="/guides/">Guides</a> / <span>SaaS Unit Economics</span></nav>
    <article class="article" style="margin-top:0;">
      <div style="font-size:12px;font-weight:700;color:#B45309;margin-bottom:8px;">SaaS FinOps · Updated {_UPDATED}</div>
      <h1 class="page-title">Understanding SaaS Churn Ceilings, LTV:CAC Ratios, and Net Negative Churn</h1>
      <p>Early-stage SaaS founders obsess over acquisition channels while ignoring a silent mathematical wall: the <strong>MRR Churn Ceiling</strong>. Whenever monthly net revenue churn exceeds 0%, recurring revenue approaches a hard asymptote equal to <code>New Monthly MRR ÷ Monthly Net Churn Rate</code>.</p>
      <h2>1. How Monthly Churn Silently Caps Growth (Worked Table)</h2>
      <div class="table-wrap">
        <table>
          <thead><tr><th>New MRR / Mo</th><th>Monthly Net Churn</th><th>Annual Revenue Retained</th><th>Hard MRR Ceiling</th><th>Annual ARR Ceiling</th></tr></thead>
          <tbody>
            <tr><td>$2,500</td><td>8.0%</td><td>36.8%</td><td>$31,250</td><td>$375,000</td></tr>
            <tr><td>$2,500</td><td>5.0%</td><td>54.0%</td><td>$50,000</td><td>$600,000</td></tr>
            <tr><td>$2,500</td><td>2.5%</td><td>73.8%</td><td>$100,000</td><td>$1,200,000</td></tr>
            <tr><td>$2,500</td><td>-1.0% (Net Negative)</td><td>112.7% NRR</td><td><strong>Uncapped</strong></td><td><strong>Compounds Indefinitely</strong></td></tr>
          </tbody>
        </table>
      </div>
      <h2>2. Core Benchmarks Every Bootstrapped SaaS Should Track</h2>
      <ul>
        <li><strong>LTV : CAC ≥ 3.0×:</strong> Customer Lifetime Value (gross-margin adjusted) should at least triple acquisition cost so R&amp;D, hosting, and support stay profitable.</li>
        <li><strong>CAC Payback ≤ 12 Months:</strong> Bootstrapped teams without external funding typically target 3–6 months so customer cash flow self-funds growth.</li>
        <li><strong>Annual NRR ≥ 100%:</strong> Achieved when usage tiers, seat additions, or add-ons from retained cohorts outpace logo cancellations.</li>
      </ul>
      <h2>3. Practical Levers to Break Through Your Churn Ceiling</h2>
      <p>Offering annual billing discounts (2 months free) immediately removes 11 monthly card-failure and re-evaluation events per year. Combine automated dunning retries for failed cards with day-1 onboarding flows designed to reach a customer's first measurable win inside 5 minutes.</p>
      <h2>4. Official Reference Frameworks</h2>
      <ul>
        <li><a href="https://stripe.com/resources/more/saas-metrics" target="_blank" rel="noopener noreferrer" style="color:#0052FF;text-decoration:underline;">Stripe — SaaS Metrics &amp; Recurring Revenue Formulas</a></li>
        <li><a href="https://www.bvp.com/atlas/state-of-the-cloud" target="_blank" rel="noopener noreferrer" style="color:#0052FF;text-decoration:underline;">Bessemer Venture Partners — Cloud &amp; SaaS Unit Economics Benchmarks</a></li>
      </ul>
      <div class="callout">
        <strong>Run your own 24-month forecast:</strong>
        <a href="/en/saas-mrr-churn-calculator" style="text-decoration:underline;font-weight:700;">Open the SaaS MRR &amp; Churn Simulator →</a>
      </div>
    </article>""",
    },
    {
        "path": "guides/kr-real-estate-acquisition-tax-guide.html",
        "tag": "부동산 세무 실전",
        "tag_cls": "tag-blue",
        "lang": "ko",
        "affiliate_key": "kr_realestate",
        "published": "2026-12-15",
        "card_title": "아파트 취득세율표·생애최초 200만 원 감면·중개보수 요율 총정리",
        "card_desc": "1주택 6억~9억 사선 구간 공식, 다주택 중과 기준, 전용 85㎡ 농특세, 법정 중개보수 상한요율 및 생애최초 추징 방지 체크리스트.",
        "title": "아파트 취득세율표·생애최초 200만 원 감면 & 중개보수 요율 총정리 | UtilKey",
        "desc": "주택 매매 시 잔금일 필수 비용인 취득세, 지방교육세, 농어촌특별세, 생애최초 200만 원 감면, 법정 중개보수 상한 요율표.",
        "body": f"""    <nav class="breadcrumb"><a href="/">홈</a> / <a href="/guides/">심층 가이드</a> / <span>아파트 취득세·복비 총정리</span></nav>
    <article class="article" style="margin-top:0;">
      <div style="font-size:12px;font-weight:700;color:#0052FF;margin-bottom:8px;">부동산 세무 · 업데이트 {_UPDATED}</div>
      <h1 class="page-title">아파트 취득세율표·생애최초 200만 원 감면·중개보수 요율 총정리</h1>
      <p>주택 매수 계약금을 치르기 전 대출 한도만큼 꼼꼼히 계산해야 하는 항목이 <strong>잔금일 현금으로 납부하는 취득세(지방교육세·농특세 포함)와 중개보수(복비)</strong>입니다. 지방세법상 주택 수·매매가·전용면적(85㎡)에 따른 정확한 세율 구간을 정리했습니다.</p>
      <h2>1. 주택 수·매매가·전용면적별 취득세율 총정리표</h2>
      <div class="table-wrap">
        <table>
          <thead><tr><th>구분</th><th>매매가 구간</th><th>취득세 기본세율</th><th>85㎡ 이하 합계</th><th>85㎡ 초과 합계</th></tr></thead>
          <tbody>
            <tr><td>1주택 (비조정 2주택)</td><td>6억 원 이하</td><td>1.0%</td><td>1.1%</td><td>1.3%</td></tr>
            <tr><td>1주택 (비조정 2주택)</td><td>6억 초과 ~ 9억 이하</td><td><code>(가액×2/3−3)%</code></td><td>1.1% ~ 3.3%</td><td>1.3% ~ 3.5%</td></tr>
            <tr><td>1주택 (비조정 2주택)</td><td>9억 원 초과</td><td>3.0%</td><td>3.3%</td><td>3.5%</td></tr>
            <tr><td>조정 2주택 / 비조정 3주택</td><td>전 구간</td><td>8.0%</td><td>8.4%</td><td>9.0%</td></tr>
            <tr><td>조정 3주택 이상</td><td>전 구간</td><td>12.0%</td><td>12.4%</td><td>13.4%</td></tr>
          </tbody>
        </table>
      </div>
      <h2>2. 실거래에서 가장 자주 발생하는 경계값 2가지</h2>
      <ul>
        <li><strong>매매가 9억 원 동시 점프 구간:</strong> 8억 9,000만 원까지는 사선구간 세율과 중개보수 상한 0.4%가 적용되지만, <strong>9억 원</strong>에 도달하는 순간 취득세 기본세율 3%(합계 3.3%)와 중개보수 상한 0.5%가 동시에 적용됩니다.</li>
        <li><strong>생애최초 200만 원 감면 추징 요건:</strong> 12억 원 이하 주택 생애최초 구입으로 200만 원 감면을 받았다면, 취득일로부터 <strong>3개월 이내 전입</strong>해 <strong>3년 이상 상시 거주</strong>해야 합니다. 기간 내 임대·매도·증여 시 감면받은 취득세 전액과 가산세가 추징됩니다.</li>
      </ul>
      <h2>3. 공식 1차 출처</h2>
      <ul>
        <li><a href="https://www.law.go.kr/법령/지방세법" target="_blank" rel="noopener noreferrer" style="color:#0052FF;text-decoration:underline;">국가법령정보센터 — 지방세법 제11조·제13조의2 (유상거래 주택 취득세율)</a></li>
        <li><a href="https://www.law.go.kr/법령/지방세특례제한법" target="_blank" rel="noopener noreferrer" style="color:#0052FF;text-decoration:underline;">국가법령정보센터 — 지방세특례제한법 제36조의3 (생애최초 주택 취득세 감면)</a></li>
      </ul>
      <div class="callout callout-emerald">
        <strong>바로 계산하기:</strong>
        <a href="/kr/real-estate-acquisition-tax" style="text-decoration:underline;font-weight:700;">아파트 취득세·복비 계산기</a> ·
        <a href="/kr/stress-dsr-loan-limit" style="text-decoration:underline;font-weight:700;">스트레스 DSR 3단계 계산기</a> ·
        <a href="/kr/housing-subscription-score" style="text-decoration:underline;font-weight:700;">청약 가점 계산기</a>
      </div>
    </article>""",
    },
]
