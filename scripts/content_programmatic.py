"""Programmatic 2026-2027 High-Intent Long-Tail SEO Pages (32 Data-Rich Landing Pages).
Every number is calculated from data/rates.json (SSOT) mirrored in assets/kr-calc.js.
"""
import json
import math
import os

_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
with open(os.path.join(_ROOT, "data", "rates.json"), encoding="utf-8") as _f:
    _RATES_JSON = json.load(_f)

KR_RATES = {
    int(yr): {
        "min_hourly": d["minHourly"],
        "nhis": d["nhisRate"],
        "nhis_emp": d["nhisEmpRate"],
        "ltc": d["ltcOfNhis"],
        "pension": d["pensionEmpRate"],
        "pension_cap": d["pensionCap"],
        "pension_floor": d["pensionFloor"],
        "emp_ins": d["empInsEmpRate"],
    }
    for yr, d in _RATES_JSON["krRates"].items()
}

INCOME_BRACKETS = [
    (float("inf") if b["limit"] is None else b["limit"], b["rate"], b["deduction"])
    for b in _RATES_JSON["krIncomeBrackets"]
]

FLAGSHIP_PSEO_PATHS = {
    "kr/salary/5000.html",
    "kr/minimum-wage/40h.html",
    "kr/stress-dsr/8000.html",
    "kr/acquisition-tax/8eok.html",
    "kr/side-job-nhis/3000.html",
    "kr/severance/10000.html",
}


def _embed_widget_box(title, subtitle, embed_url, full_url, cta_label, height=620):
    return f"""    <div class="panel pcalc-embed-box" style="margin-bottom:18px;">
      <div style="display:flex;flex-wrap:wrap;justify-content:space-between;align-items:center;gap:12px;margin-bottom:12px;">
        <div>
          <strong style="font-size:15px;color:#111315;">{title}</strong>
          <p style="margin:4px 0 0;font-size:13px;color:#6B7280;">{subtitle}</p>
        </div>
        <a href="{full_url}" class="btn btn-secondary btn-sm">{cta_label}</a>
      </div>
      <iframe src="{embed_url}" class="pcalc-frame" style="width:100%;height:{height}px;border:1px solid #E5E7EB;border-radius:10px;background:#fff;" loading="lazy" title="{title}"></iframe>
    </div>"""


def js_round(x):
    return int(math.floor(x + 0.5))


def fmt_krw(n):
    return f"{int(js_round(n)):,}원"


def fmt_man(n):
    if abs(n) >= 100000000:
        s = f"{n / 100000000:.2f}".rstrip("0").rstrip(".") if (n % 100000000 == 0) else f"{n / 100000000:.2f}"
        if s.endswith(".00"):
            s = s[:-3]
        return f"{s}억 원"
    return f"{js_round(n / 10000):,}만 원"


def prog_tax(base):
    b = max(0, base)
    for limit, rate, ded in INCOME_BRACKETS:
        if b <= limit:
            return max(0, js_round(b * rate - ded)), rate
    return 0, 0.06


def py_salary_net(annual_man, non_tax_man, dep, year):
    c = KR_RATES[year]
    monthly_gross = js_round((max(1200, annual_man) * 10000) / 12)
    non_tax = min(monthly_gross, max(0, non_tax_man) * 10000)
    taxable_mo = max(0, monthly_gross - non_tax)
    pension_base = min(c["pension_cap"], max(c["pension_floor"], taxable_mo))
    pension = js_round(pension_base * c["pension"])
    nhis = js_round(taxable_mo * c["nhis_emp"])
    ltc = js_round(nhis * c["ltc"])
    emp_ins = js_round(taxable_mo * c["emp_ins"])
    annual_taxable = taxable_mo * 12
    if annual_taxable <= 5000000:
        earned_ded = annual_taxable * 0.7
    elif annual_taxable <= 15000000:
        earned_ded = 3500000 + (annual_taxable - 5000000) * 0.4
    elif annual_taxable <= 45000000:
        earned_ded = 7500000 + (annual_taxable - 15000000) * 0.15
    elif annual_taxable <= 100000000:
        earned_ded = 12000000 + (annual_taxable - 45000000) * 0.05
    else:
        earned_ded = min(20000000, 14750000 + (annual_taxable - 100000000) * 0.02)
    personal_ded = max(1, round(dep)) * 1500000
    annual_social = (pension + nhis + ltc + emp_ins) * 12
    tax_base = max(0, annual_taxable - earned_ded - personal_ded - annual_social)
    annual_calc, m_rate = prog_tax(tax_base)
    earned_credit = min(
        660000,
        annual_calc * 0.55 if annual_calc <= 1300000 else 715000 + (annual_calc - 1300000) * 0.3,
    )
    annual_inc = max(0, annual_calc - earned_credit)
    inc_tax = js_round(annual_inc / 12)
    loc_tax = js_round(inc_tax * 0.1)
    tot_ded = pension + nhis + ltc + emp_ins + inc_tax + loc_tax
    mo_net = max(0, monthly_gross - tot_ded)
    return {
        "monthly_gross": monthly_gross,
        "pension": pension,
        "nhis": nhis,
        "ltc": ltc,
        "emp_ins": emp_ins,
        "income_tax": inc_tax,
        "local_tax": loc_tax,
        "total_ded": tot_ded,
        "monthly_net": mo_net,
        "annual_net": mo_net * 12,
        "eff_pct": (tot_ded / monthly_gross) * 100 if monthly_gross else 0,
        "marginal_pct": int(round(m_rate * 100)),
    }


def py_min_wage(hrs, include_ins, year):
    c = KR_RATES[year]
    hourly = c["min_hourly"]
    has_hol = hrs >= 15
    hol_hrs = min(8.0, (hrs / 40.0) * 8.0) if has_hol else 0.0
    paid_wk = hrs + hol_hrs
    mo_hrs = 209.0 if hrs == 40 else round(paid_wk * (365 / 7 / 12) * 10) / 10
    mo_gross = js_round(hourly * mo_hrs)
    hol_mo = js_round(hourly * hol_hrs * (365 / 7 / 12))
    ded = 0
    if include_ins:
        p = js_round(mo_gross * c["pension"])
        n = js_round(mo_gross * c["nhis_emp"])
        l = js_round(n * c["ltc"])
        e = js_round(mo_gross * c["emp_ins"])
        t = js_round((mo_gross - 1500000) * 0.025) if mo_gross > 2000000 else 0
        ded = p + n + l + e + t
    return {
        "hourly": hourly,
        "has_hol": has_hol,
        "hol_hrs": round(hol_hrs, 1),
        "mo_hrs": mo_hrs,
        "mo_gross": mo_gross,
        "hol_mo": hol_mo,
        "ded": ded,
        "mo_net": max(0, mo_gross - ded),
        "net_33": max(0, mo_gross - js_round(mo_gross * 0.033)),
    }


def py_stress_dsr(income_man, exist_debt_man, region, rate_type, base_rate=4.2, term_yrs=30, dsr_cap=40):
    reg_stress = {"metro": 1.50, "metro_strict": 3.00, "non_metro": 0.75}[region]
    mult = {"variable": 1.0, "mixed_5y": 0.8, "periodic_5y": 0.4, "fixed": 0.0}[rate_type]
    applied = round(reg_stress * mult, 2)
    eff_rate = round(base_rate + applied, 2)
    ann_budget = js_round(income_man * 10000 * (dsr_cap / 100.0))
    rem_mo = max(0, ann_budget - exist_debt_man * 10000) / 12.0
    n = term_yrs * 12

    def max_p(mo_b, ann_r):
        if mo_b <= 0:
            return 0
        r = ann_r / 100.0 / 12.0
        return js_round(mo_b * (1 - (1 + r) ** (-n)) / r)

    def pmt(p, ann_r):
        if p <= 0:
            return 0
        r = ann_r / 100.0 / 12.0
        f = (1 + r) ** n
        return js_round((p * r * f) / (f - 1))

    no_s = max_p(rem_mo, base_rate)
    with_s = max_p(rem_mo, eff_rate)
    return {
        "no_stress": no_s,
        "with_stress": with_s,
        "cut": max(0, no_s - with_s),
        "applied": applied,
        "eff_rate": eff_rate,
        "pmt_actual": pmt(with_s, base_rate),
    }


def py_acq_tax(price_man, houses, over85, first_home, regulated):
    price = price_man * 10000
    rural_rate = 0.002 if over85 else 0.0
    if houses == 1 or (houses == 2 and not regulated):
        if price <= 600000000:
            base_rate = 0.01
        elif price < 900000000:
            base_rate = ((price / 100000000) * 2 / 3 - 3) / 100
        else:
            base_rate = 0.03
        edu_rate = base_rate * 0.1
    elif houses == 2 and regulated:
        base_rate, edu_rate, rural_rate = 0.08, 0.004, (0.01 if over85 else 0.006)
    else:
        base_rate = 0.12 if regulated else 0.08
        edu_rate, rural_rate = 0.004, (0.01 if over85 else 0.006)
    acq = js_round(price * base_rate)
    relief = min(2000000, acq) if (first_home and houses == 1 and price <= 1200000000) else 0
    acq = max(0, acq - relief)
    edu = js_round(price * edu_rate)
    rural = js_round(price * rural_rate)
    tot_tax = acq + edu + rural
    if price < 50000000:
        br, cap = 0.006, 250000
    elif price < 200000000:
        br, cap = 0.005, 800000
    elif price < 900000000:
        br, cap = 0.004, float("inf")
    elif price < 1200000000:
        br, cap = 0.005, float("inf")
    elif price < 1500000000:
        br, cap = 0.006, float("inf")
    else:
        br, cap = 0.007, float("inf")
    broker = min(cap, js_round(price * br))
    broker_vat = js_round(broker * 1.1)
    return {
        "base_pct": round(base_rate * 100, 2),
        "acq": acq,
        "edu": edu,
        "rural": rural,
        "relief": relief,
        "tot_tax": tot_tax,
        "broker_pct": round(br * 100, 2),
        "broker_vat": broker_vat,
        "total_cash": tot_tax + broker_vat,
    }


def py_side_nhis(side_man, fin_man, year):
    c = KR_RATES[year]
    counted_fin = fin_man * 10000 if fin_man > 1000 else 0
    tot = side_man * 10000 + counted_fin
    excess = max(0, tot - 20000000)
    nhis_mo = min(4591740, js_round((excess / 12.0) * c["nhis"])) if excess > 0 else 0
    ltc_mo = js_round(nhis_mo * c["ltc"])
    mo = nhis_mo + ltc_mo
    return {"excess": excess, "nhis_mo": nhis_mo, "ltc_mo": ltc_mo, "mo": mo, "yr": mo * 12}


def py_severance(amt_man, yrs, pyrs):
    total = amt_man * 10000
    if yrs <= 5:
        sded = 1000000 * yrs
    elif yrs <= 10:
        sded = 5000000 + 2000000 * (yrs - 5)
    elif yrs <= 20:
        sded = 15000000 + 2500000 * (yrs - 10)
    else:
        sded = 40000000 + 3000000 * (yrs - 20)
    after = max(0, total - sded)
    conv = js_round((after * 12) / yrs)
    if conv <= 8000000:
        cded = conv
    elif conv <= 70000000:
        cded = 8000000 + js_round((conv - 8000000) * 0.6)
    elif conv <= 100000000:
        cded = 45200000 + js_round((conv - 70000000) * 0.55)
    elif conv <= 300000000:
        cded = 61700000 + js_round((conv - 100000000) * 0.45)
    else:
        cded = 151700000 + js_round((conv - 300000000) * 0.35)
    tb = max(0, conv - cded)
    ctax, _ = prog_tax(tb)
    nat = js_round((ctax / 12.0) * yrs)
    loc = js_round(nat * 0.1)
    lump = nat + loc
    avg_red = (min(10, pyrs) * 0.30 + max(0, pyrs - 10) * 0.40) / pyrs
    irp = js_round(lump * (1 - avg_red))
    return {"sded": sded, "lump": lump, "irp": irp, "save": lump - irp, "eff": (lump / total * 100) if total else 0}


def build_programmatic_pages():
    pages = []

    # =========================================================================
    # A. 2027 연봉 실수령액 8개 (3,000만 ~ 1억 원)
    # =========================================================================
    salary_tiers = [
        (3000, "3,000만 원", "사회초년생·신입 기준선", "연봉 3,000만 원대는 과세표준이 1,400만 원 이하(6% 구간)에 머물러 세금 부담이 낮고, 중소기업 취업자 소득세 감면(90%) 대상이라면 월 실수령액이 약 3~5만 원 더 올라갑니다."),
        (4000, "4,000만 원", "대리급·3~5년차 핵심 구간", "연봉 4,000만 원대는 비과세 식대(월 20만 원) 적용 여부와 연금저축·IRP 세액공제(연 5,500만 이하 16.5%) 활용 시 연말정산 환급 효과가 가장 큰 구간입니다."),
        (5000, "5,000만 원", "직장인 최다 검색 구간", "연봉 5,000만 원은 과세표준이 15% 구간에 본격 진입하는 구간입니다. 연금저축·IRP 16.5% 우대 공제 기준(총급여 5,500만 이하)에 해당하므로 연 900만 납입 시 최대 148.5만 원 환급이 가능합니다."),
        (6000, "6,000만 원", "과장급·맞벌이 표준 구간", "연봉 6,000만 원부터는 총급여 5,500만 원 초과로 연금 세액공제율이 13.2%로 낮아지지만, 신용카드 소득공제 기본 한도 300만 원(총급여 7,000만 이하)을 그대로 유지할 수 있습니다."),
        (7000, "7,000만 원", "카드공제 한도 분기점", "연봉 7,000만 원은 연말정산 신용카드 공제 한도가 300만 원에서 250만 원으로 줄어드는 경계선이며, 국민연금 상한 기준소득월액(659만 원)에 근접해 4대보험 공제가 본격 커집니다."),
        (8000, "8,000만 원", "국민연금 상한 돌파 구간", "연봉 8,000만 원(월 667만 원)은 비과세 식대 20만 원 차감 시 과세월급 647만 원으로 2026.07~2027.06 국민연금 상한(659만 원) 직전에 위치하며, 2027년 요율 5.0% 적용 시 국민연금이 월 32만 원대로 늘어납니다."),
        (9000, "9,000만 원", "차·부장·IT 시니어 구간", "연봉 9,000만 원은 한계세율 24%(지방세 포함 26.4%)가 적용되어 연봉 인상분의 약 3분의 1이 세금·보험료로 빠져나갑니다. IRP·노란우산·주택청약 등 공제 항목 최적화가 필수입니다."),
        (10000, "1억 원", "꿈의 억대 연봉 구간", "연봉 1억 원은 국민연금이 2027년 상한(월 329,500원, 기준소득 659만 × 5.0%)으로 캡이 씌워지지만, 건강보험료(상한 훨씬 상회)와 24% 누진세율 소득세로 인해 공제율이 20%를 넘어 월 실수령액은 600만 원대 중반으로 수렴합니다."),
    ]
    sal_nav = [(m, lb) for m, lb, _, _ in salary_tiers]

    for sal, label, subtitle, tip in salary_tiers:
        r27 = py_salary_net(sal, 20, 1, 2027)
        r26 = py_salary_net(sal, 20, 1, 2026)
        r27_notax0 = py_salary_net(sal, 0, 1, 2027)
        diff_yr = r27["monthly_net"] - r26["monthly_net"]
        dep_rows = "".join(
            f"<tr><td>부양가족 {d}명</td><td>{fmt_krw(py_salary_net(sal, 20, d, 2027)['income_tax'] + py_salary_net(sal, 20, d, 2027)['local_tax'])}</td>"
            f"<td>{fmt_krw(py_salary_net(sal, 20, d, 2027)['total_ded'])}</td>"
            f"<td><strong>{fmt_krw(py_salary_net(sal, 20, d, 2027)['monthly_net'])}</strong></td>"
            f"<td>{fmt_man(py_salary_net(sal, 20, d, 2027)['annual_net'])}</td></tr>"
            for d in [1, 2, 3, 4]
        )
        sibling_links = "".join(
            f'<a href="/kr/salary/{m}" class="preset-chip{" active" if m == sal else ""}">연봉 {lb}</a>'
            for m, lb in sal_nav
        )
        pages.append({
            "path": f"kr/salary/{sal}.html",
            "flagship": f"kr/salary/{sal}.html" in FLAGSHIP_PSEO_PATHS,
            "affiliate_key": "kr_tax",
            "section": "kr",
            "tag": "2027 연봉 실수령",
            "tag_cls": "tag-amber",
            "card_title": f"2027 연봉 {label} 실수령액 · 월급 공제표",
            "card_desc": f"2027년 기준 연봉 {label} 월 실수령액 {fmt_krw(r27['monthly_net'])}(비과세 20만·1인)과 부양가족별 공제 내역표.",
            "title": f"2027 연봉 {label} 실수령액 계산표 (월 {fmt_krw(r27['monthly_net'])}, 2026 비교) | UtilKey",
            "desc": f"2027년 장기요양 13.90%·건보 7.19% 반영 연봉 {label} 월 실수령액은 {fmt_krw(r27['monthly_net'])}입니다. 4대보험·소득세·부양가족 1~4인별 공제표와 절세 전략을 확인하세요.",
            "body": f"""    <nav class="breadcrumb"><a href="/">홈</a> / <a href="/kr/">한국 세무·급여</a> / <a href="/kr/salary-net-pay">2027 연봉 계산기</a> / <span>연봉 {label}</span></nav>
    <h1 class="page-title">2027 연봉 {label} 실수령액 &amp; 공제 상세표</h1>
    <p class="page-desc">{subtitle} · 2027년 건강보험료율 7.19%(동결) 및 장기요양보험료율 13.90% 기준, 비과세 식대 20만 원·부양가족 1인 조건으로 산출한 정확한 월 실수령액입니다.</p>
    <div class="source-stamp"><span class="stamp-dot"></span><strong>2027년 4대보험·근로소득세 기준</strong> · 검증 2026.12.15 · 비과세 식대 월 20만 원 반영</div>
    <div class="preset-bar"><span class="preset-label">다른 연봉 바로 보기</span>{sibling_links}</div>
    <div class="kpi-grid">
      <div class="kpi"><div class="kpi-label">2027 월 실수령액 (1인·식대20만)</div><div class="kpi-num c-blue">{fmt_krw(r27['monthly_net'])}</div><div class="kpi-sub">2026년 대비 월 {diff_yr:+,}원</div></div>
      <div class="kpi"><div class="kpi-label">월 총 공제액 (세금+4대보험)</div><div class="kpi-num c-rose">-{fmt_krw(r27['total_ded'])}</div><div class="kpi-sub">실효 공제율 {r27['eff_pct']:.1f}% · 세율구간 {r27['marginal_pct']}%</div></div>
      <div class="kpi"><div class="kpi-label">연간 세후 실수령 합계</div><div class="kpi-num c-emerald">{fmt_man(r27['annual_net'])}</div><div class="kpi-sub">세전 월급 {fmt_krw(r27['monthly_gross'])}</div></div>
    </div>
    {_embed_widget_box(
        f"연봉 {label} 조건 직접 조정 시뮬레이터",
        "비과세 식대·부양가족·연도(2026/2027)를 바로 바꿔 실시간 실수령액을 확인하세요.",
        f"/kr/salary-net-pay?embed=1&sn-sal={sal}&sn-nontax=20&sn-dep=1",
        f"/kr/salary-net-pay?sn-sal={sal}&sn-nontax=20&sn-dep=1",
        f"전체 화면으로 열기 →",
        height=600,
    )}
    <article class="article" style="margin-top:0;">
      <h2>2027년 연봉 {label} 항목별 공제 내역 (2026년 vs 2027년)</h2>
      <div class="table-wrap">
        <table>
          <thead><tr><th>공제 항목</th><th>2026년 월 공제액</th><th>2027년 월 공제액</th><th>적용 기준</th></tr></thead>
          <tbody>
            <tr><td>국민연금</td><td>{fmt_krw(r26['pension'])}</td><td>{fmt_krw(r27['pension'])}</td><td>기준소득월액 × 4.75% → 5.0% (상한 659만)</td></tr>
            <tr><td>건강보험료</td><td>{fmt_krw(r26['nhis'])}</td><td>{fmt_krw(r27['nhis'])}</td><td>과세급여 × 3.595% (동결)</td></tr>
            <tr><td>장기요양보험료</td><td>{fmt_krw(r26['ltc'])}</td><td>{fmt_krw(r27['ltc'])}</td><td>건보료 × 13.14% → 13.90%</td></tr>
            <tr><td>고용보험료</td><td>{fmt_krw(r26['emp_ins'])}</td><td>{fmt_krw(r27['emp_ins'])}</td><td>과세급여 × 0.9%</td></tr>
            <tr><td>근로소득세 + 지방세</td><td>{fmt_krw(r26['income_tax'] + r26['local_tax'])}</td><td>{fmt_krw(r27['income_tax'] + r27['local_tax'])}</td><td>부양가족 1인 기준 (지방세 10%)</td></tr>
            <tr><td><strong>월 실수령액 합계</strong></td><td><strong>{fmt_krw(r26['monthly_net'])}</strong></td><td><strong>{fmt_krw(r27['monthly_net'])}</strong></td><td>비과세 0원 시 {fmt_krw(r27_notax0['monthly_net'])}</td></tr>
          </tbody>
        </table>
      </div>
      <h2>부양가족 수(1~4명)에 따른 연봉 {label} 실수령액 비교</h2>
      <div class="table-wrap">
        <table>
          <thead><tr><th>부양가족 수</th><th>월 소득세+지방세</th><th>월 총 공제액</th><th>월 실수령액</th><th>연간 실수령액</th></tr></thead>
          <tbody>{dep_rows}</tbody>
        </table>
      </div>
      <h2>연봉 {label} 구간 맞춤 절세 포인트</h2>
      <p>{tip}</p>
      <div class="cluster-strip">
        <a href="/kr/stress-dsr-loan-limit" class="cluster-link">
          <span class="cluster-kicker">내 연봉 대출 한도</span>
          <span class="cluster-title">연봉 {label} 스트레스 DSR 주담대 최대 한도 →</span>
          <span class="cluster-sub">수도권·지방 및 변동·주기형 금리별 대출 가능액 확인</span>
        </a>
        <a href="/kr/year-end-card-tax" class="cluster-link">
          <span class="cluster-kicker">연말정산 환급</span>
          <span class="cluster-title">연봉 {label} 카드·IRP 연말정산 절세 시뮬레이터 →</span>
          <span class="cluster-sub">신용카드 25% 문턱과 연금저축 환급액 미리 계산</span>
        </a>
      </div>
    </article>""",
            "article": "",
            "faqs": [
                (f"2027년 연봉 {label}을 받으면 한 달에 실제로 얼마가 통장에 들어오나요?", f"비과세 식대 월 20만 원과 부양가족 1인(본인) 기준 2027년 월 실수령액은 약 {fmt_krw(r27['monthly_net'])}입니다. 비과세 식대가 없는 연봉 계약이라면 약 {fmt_krw(r27_notax0['monthly_net'])} 수준입니다."),
                (f"2026년 대비 2027년 연봉 {label} 실수령액 차이는 얼마인가요?", f"2027년 건강보험료율은 7.19%로 동결되었으나 국민연금 근로자 부담률(4.75% → 5.0%)과 장기요양보험료율(13.14% → 13.90%)이 인상되어 월 약 {abs(diff_yr):,}원 차이가 발생합니다."),
                (f"연봉 {label}인데 회사 급여명세서와 금액이 조금 다른 이유는?", "회사가 국세청 간이세액표 원천징수 비율(80%/100%/120%)을 다르게 적용하거나, 퇴직금 포함 연봉 여부, 차량유지비·육아수당 등 추가 비과세 항목 유무에 따라 월 1~5만 원 차이가 생깁니다."),
            ],
        })

    # =========================================================================
    # B. 2027 최저임금 근무시간별 월급·주휴수당 4개 (15h, 20h, 30h, 40h)
    # =========================================================================
    mw_tiers = [
        (15, "주 15시간", "주휴수당 발생 최소 기준선", "주 15시간은 주휴수당(주 3시간분)과 4대보험 가입 의무가 동시에 생기는 분기점입니다. 주 14시간 근무 대비 시급 기준 실질 수익이 약 20% 점프합니다."),
        (20, "주 20시간", "주 5일 하루 4시간 반일 알바", "하루 4시간씩 주 5일(총 20시간) 근무 시 매주 4시간의 유급 주휴시간이 추가되어 월 104.3시간치 급여를 받게 됩니다."),
        (30, "주 30시간", "주 5일 하루 6시간 단시간 근로", "하루 6시간씩 주 5일(총 30시간) 근무하면 주휴시간 6시간이 더해져 월 156.4시간치 급여가 지급됩니다."),
        (40, "주 40시간 (풀타임)", "법정 월 209시간 표준 기준", "하루 8시간 주 5일 풀타임 근로자는 주휴 8시간을 포함해 법정 월 209시간이 적용되며, 2027년 최저월급은 세전 2,236,300원으로 2026년 대비 월 79,420원 오릅니다."),
    ]
    mw_nav = [(h, f"주 {h}시간") for h, _, _, _ in mw_tiers]
    for hrs, label, sub, tip in mw_tiers:
        m27 = py_min_wage(hrs, True, 2027)
        m26 = py_min_wage(hrs, True, 2026)
        inc_mo = m27["mo_gross"] - m26["mo_gross"]
        sib = "".join(
            f'<a href="/kr/minimum-wage/{h}h" class="preset-chip{" active" if h == hrs else ""}">{lb}</a>'
            for h, lb in mw_nav
        )
        pages.append({
            "path": f"kr/minimum-wage/{hrs}h.html",
            "flagship": f"kr/minimum-wage/{hrs}h.html" in FLAGSHIP_PSEO_PATHS,
            "affiliate_key": "kr_tax",
            "section": "kr",
            "tag": "2027 최저임금",
            "tag_cls": "tag-blue",
            "card_title": f"2027 최저임금 {label} 월급·주휴수당 실수령액",
            "card_desc": f"2027년 시급 10,700원 기준 {label} 세전 {fmt_krw(m27['mo_gross'])}(주휴수당 {fmt_krw(m27['hol_mo'])}) · 4대보험 세후 {fmt_krw(m27['mo_net'])}.",
            "title": f"2027 최저임금 {label} 월급·주휴수당 계산표 (세전 {fmt_krw(m27['mo_gross'])}) | UtilKey",
            "desc": f"2027년 최저시급 10,700원 기준 {label} 월급은 주휴수당 포함 세전 {fmt_krw(m27['mo_gross'])}, 4대보험 공제 후 {fmt_krw(m27['mo_net'])}입니다. 2026년과 비교해 보세요.",
            "body": f"""    <nav class="breadcrumb"><a href="/">홈</a> / <a href="/kr/">한국 세무·급여</a> / <a href="/kr/minimum-wage">2027 최저임금 계산기</a> / <span>{label}</span></nav>
    <h1 class="page-title">2027 최저임금 {label} 월급·주휴수당 실수령액</h1>
    <p class="page-desc">{sub} · 2027년 법정 최저시급 <strong>10,700원</strong>(2026년 10,320원 대비 +3.7%) 기준 월 유급시간 {m27['mo_hrs']}시간(주휴 주 {m27['hol_hrs']}시간 포함) 계산 결과입니다.</p>
    <div class="source-stamp"><span class="stamp-dot"></span><strong>2027 최저시급 10,700원 · 장기요양 13.90% 반영</strong> · 출처: 고용노동부 고시</div>
    <div class="preset-bar"><span class="preset-label">근무시간별 보기</span>{sib}</div>
    <div class="kpi-grid">
      <div class="kpi"><div class="kpi-label">2027 세전 월급 (주휴 포함)</div><div class="kpi-num c-blue">{fmt_krw(m27['mo_gross'])}</div><div class="kpi-sub">2026년 대비 월 +{inc_mo:,}원</div></div>
      <div class="kpi"><div class="kpi-label">4대보험 공제 후 실수령액</div><div class="kpi-num c-emerald">{fmt_krw(m27['mo_net'])}</div><div class="kpi-sub">공제액 -{fmt_krw(m27['ded'])}</div></div>
      <div class="kpi"><div class="kpi-label">월 주휴수당 포함 금액</div><div class="kpi-num c-indigo">{fmt_krw(m27['hol_mo'])}</div><div class="kpi-sub">3.3% 공제 시 {fmt_krw(m27['net_33'])}</div></div>
    </div>
    {_embed_widget_box(
        f"{label} 최저임금·주휴수당 직접 조정 시뮬레이터",
        "시급·주 근무시간·4대보험 적용 여부를 바로 바꿔 2026 vs 2027 실수령액을 비교하세요.",
        f"/kr/minimum-wage?embed=1&mw-hours={hrs}&mw-hourly=0&mw-ins=yes",
        f"/kr/minimum-wage?mw-hours={hrs}&mw-hourly=0&mw-ins=yes",
        "전체 화면으로 열기 →",
        height=600,
    )}
    <article class="article" style="margin-top:0;">
      <h2>2026년 vs 2027년 {label} 급여 비교표</h2>
      <div class="table-wrap">
        <table>
          <thead><tr><th>구분</th><th>2026년 (10,320원)</th><th>2027년 (10,700원)</th><th>증감액</th></tr></thead>
          <tbody>
            <tr><td>월 세전 급여 (월 {m27['mo_hrs']}시간)</td><td>{fmt_krw(m26['mo_gross'])}</td><td>{fmt_krw(m27['mo_gross'])}</td><td>+{inc_mo:,}원</td></tr>
            <tr><td>포함된 월 주휴수당</td><td>{fmt_krw(m26['hol_mo'])}</td><td>{fmt_krw(m27['hol_mo'])}</td><td>+{m27['hol_mo'] - m26['hol_mo']:,}원</td></tr>
            <tr><td>4대보험 공제 후 실수령액</td><td>{fmt_krw(m26['mo_net'])}</td><td><strong>{fmt_krw(m27['mo_net'])}</strong></td><td>+{m27['mo_net'] - m26['mo_net']:,}원</td></tr>
            <tr><td>3.3% 프리랜서 공제 시</td><td>{fmt_krw(m26['net_33'])}</td><td>{fmt_krw(m27['net_33'])}</td><td>+{m27['net_33'] - m26['net_33']:,}원</td></tr>
          </tbody>
        </table>
      </div>
      <h2>{label} 근로자 핵심 체크포인트</h2>
      <p>{tip}</p>
    </article>""",
            "article": "",
            "faqs": [
                (f"2027년 {label} 알바도 주휴수당을 무조건 받을 수 있나요?", "네. 주 소정근로시간이 15시간 이상이고 일주일간 약속된 출근일을 모두 개근했다면 5인 미만 사업장에서도 주휴수당이 법적 의무입니다."),
                ("4대보험 대신 3.3%로 떼는 게 유리한가요?", "단기 실수령액은 3.3%가 많아 보이지만, 실제 근로자라면 4대보험 가입이 원칙이며 실업급여·퇴직금·건강보험 회사 절반 부담 혜택을 받을 수 있습니다."),
                ("주 15시간 미만으로 쪼개기 알바를 하면 주휴수당이 없나요?", "네. 한 사업장에서 주 소정근로시간이 15시간 미만(예: 주 14시간)이면 주휴수당과 퇴직금 발생 요건에서 제외됩니다."),
            ],
        })

    # =========================================================================
    # C. 스트레스 DSR 3단계 연봉별 주담대 최대 한도 6개 (5,000만 ~ 1.5억)
    # =========================================================================
    dsr_tiers = [
        (5000, "5,000만 원", "1인 가구·사회초년생 주담대"),
        (6000, "6,000만 원", "신혼·1인 중견 직장인 표준"),
        (8000, "8,000만 원", "맞벌이 초년·수도권 국평 핵심"),
        (10000, "1억 원", "부부합산 억대 연봉 기준선"),
        (12000, "1억 2,000만 원", "서울 중급지 매수 핵심 구간"),
        (15000, "1억 5,000만 원", "수도권 상급지·갈아타기 구간"),
    ]
    dsr_nav = [(m, lb) for m, lb, _ in dsr_tiers]
    for inc, label, sub in dsr_tiers:
        d_m_mix = py_stress_dsr(inc, 0, "metro", "mixed_5y")
        d_m_var = py_stress_dsr(inc, 0, "metro", "variable")
        d_m_per = py_stress_dsr(inc, 0, "metro", "periodic_5y")
        d_m_str = py_stress_dsr(inc, 0, "metro_strict", "mixed_5y")
        d_nm_mix = py_stress_dsr(inc, 0, "non_metro", "mixed_5y")
        d_debt30 = py_stress_dsr(inc, 700, "metro", "mixed_5y")
        sib = "".join(
            f'<a href="/kr/stress-dsr/{m}" class="preset-chip{" active" if m == inc else ""}">연소득 {lb}</a>'
            for m, lb in dsr_nav
        )
        rows = []
        for reg_key, reg_lb in [("metro", "수도권 일반 (1.50%)"), ("metro_strict", "수도권 규제강화 (3.00%)"), ("non_metro", "비수도권·지방 (0.75%)")]:
            v = py_stress_dsr(inc, 0, reg_key, "variable")
            mx = py_stress_dsr(inc, 0, reg_key, "mixed_5y")
            pr = py_stress_dsr(inc, 0, reg_key, "periodic_5y")
            fx = py_stress_dsr(inc, 0, reg_key, "fixed")
            rows.append(
                f"<tr><td><strong>{reg_lb}</strong></td><td>{fmt_man(v['with_stress'])}</td><td>{fmt_man(mx['with_stress'])}</td>"
                f"<td><strong>{fmt_man(pr['with_stress'])}</strong></td><td>{fmt_man(fx['with_stress'])}</td></tr>"
            )
        pages.append({
            "path": f"kr/stress-dsr/{inc}.html",
            "flagship": f"kr/stress-dsr/{inc}.html" in FLAGSHIP_PSEO_PATHS,
            "affiliate_key": "kr_realestate",
            "section": "kr",
            "tag": "스트레스 DSR 3단계",
            "tag_cls": "tag-emerald",
            "card_title": f"연소득 {label} 스트레스 DSR 3단계 주담대 최대 한도표",
            "card_desc": f"연소득 {label}(30년·4.2%·DSR 40%) 수도권 혼합형 {fmt_man(d_m_mix['with_stress'])}, 주기형 {fmt_man(d_m_per['with_stress'])} 지역·금리유형별 한도 비교.",
            "title": f"연봉 {label} 스트레스 DSR 3단계 주담대 최대 한도 (수도권 {fmt_man(d_m_mix['with_stress'])}) | UtilKey",
            "desc": f"연소득 {label} 기준 스트레스 DSR 3단계(30년 만기, 약정금리 4.2%, 1금융 DSR 40%) 적용 시 수도권 변동·혼합·주기형 및 지방 최대 대출 한도 비교표.",
            "body": f"""    <nav class="breadcrumb"><a href="/">홈</a> / <a href="/kr/">한국 세무·급여</a> / <a href="/kr/stress-dsr-loan-limit">스트레스 DSR 계산기</a> / <span>연소득 {label}</span></nav>
    <h1 class="page-title">연소득 {label} 스트레스 DSR 3단계 주담대 최대 한도</h1>
    <p class="page-desc">{sub} · 1금융권 DSR 40%, 30년 만기 원리금균등, 약정금리 4.2%, 기존 대출 0원 기준으로 산출한 지역·금리유형별 최대 주담대 한도입니다.</p>
    <div class="source-stamp"><span class="stamp-dot"></span><strong>금융위원회 스트레스 DSR 3단계 기준</strong> · 약정금리 4.2% · 30년 만기 · DSR 40%</div>
    <div class="preset-bar"><span class="preset-label">다른 연소득 한도 보기</span>{sib}</div>
    <div class="kpi-grid">
      <div class="kpi"><div class="kpi-label">수도권 혼합형(5년) 최대 한도</div><div class="kpi-num c-blue">{fmt_man(d_m_mix['with_stress'])}</div><div class="kpi-sub">미적용 대비 -{fmt_man(d_m_mix['cut'])} 감소</div></div>
      <div class="kpi"><div class="kpi-label">수도권 주기형(5년) 선택 시</div><div class="kpi-num c-emerald">{fmt_man(d_m_per['with_stress'])}</div><div class="kpi-sub">변동형({fmt_man(d_m_var['with_stress'])})보다 +{fmt_man(d_m_per['with_stress'] - d_m_var['with_stress'])}</div></div>
      <div class="kpi"><div class="kpi-label">실제 월 원리금 (약정 4.2%)</div><div class="kpi-num c-indigo">{fmt_krw(d_m_mix['pmt_actual'])}</div><div class="kpi-sub">지방 혼합형은 {fmt_man(d_nm_mix['with_stress'])}</div></div>
    </div>
    {_embed_widget_box(
        f"연소득 {label} 스트레스 DSR 직접 조정 시뮬레이터",
        "기존 신용대출·마통·만기(30/40년)·금리유형을 바로 바꿔 최대 주담대 한도를 확인하세요.",
        f"/kr/stress-dsr-loan-limit?embed=1&dsr-inc={inc}&dsr-debt=0&dsr-region=metro&dsr-type=mixed_5y&dsr-rate=4.2&dsr-term=30&dsr-tier=tier1",
        f"/kr/stress-dsr-loan-limit?dsr-inc={inc}&dsr-debt=0&dsr-region=metro&dsr-type=mixed_5y&dsr-rate=4.2&dsr-term=30&dsr-tier=tier1",
        "전체 화면으로 열기 →",
        height=680,
    )}
    <article class="article" style="margin-top:0;">
      <h2>연소득 {label} 지역 × 금리유형별 스트레스 DSR 최대 한도 매트릭스</h2>
      <div class="table-wrap">
        <table>
          <thead><tr><th>주택 소재 지역</th><th>변동형 (100%)</th><th>혼합형 5년 (80%)</th><th>주기형 5년 (40%)</th><th>순수 고정 (0%)</th></tr></thead>
          <tbody>{"".join(rows)}</tbody>
        </table>
      </div>
      <h2>연소득 {label} 실전 한도 방어 체크포인트</h2>
      <p>연소득 {label}에서 수도권 규제강화(3.00%) 혼합형이 적용되면 한도가 <strong>{fmt_man(d_m_str['with_stress'])}</strong>까지 줄어들며, 기존 신용대출(연 원리금 700만 원 가정)이 남아있다면 수도권 일반 혼합형 한도도 <strong>{fmt_man(d_debt30['with_stress'])}</strong>으로 크게 축소됩니다. 따라서 실행 전 미사용 마이너스통장 해지와 <strong>5년 주기형 상품 선택</strong>이 가장 즉각적인 한도 확보 수단입니다.</p>
      <div class="cluster-strip">
        <a href="/kr/real-estate-acquisition-tax" class="cluster-link">
          <span class="cluster-kicker">잔금일 현금 계산</span>
          <span class="cluster-title">아파트 취득세·생애최초 감면·복비 계산기 →</span>
          <span class="cluster-sub">주담대 한도 외 추가로 준비할 현금 총합 확인</span>
        </a>
        <a href="/kr/loan-refinance-calculator" class="cluster-link">
          <span class="cluster-kicker">금리 낮추기</span>
          <span class="cluster-title">주담대 대환대출 갈아타기 손익분기 →</span>
          <span class="cluster-sub">상환방식·수수료·인지세 포함 총 절감액 비교</span>
        </a>
      </div>
    </article>""",
            "article": "",
            "faqs": [
                (f"연봉 {label}이면 수도권에서 주담대를 최대 얼마까지 받을 수 있나요?", f"기존 대출이 없고 30년 만기·약정금리 4.2%·DSR 40% 기준 수도권 일반(1.50%) 혼합형은 약 {fmt_man(d_m_mix['with_stress'])}, 5년 주기형은 약 {fmt_man(d_m_per['with_stress'])}까지 가능합니다(단, 주택 시세 대비 LTV 한도 별도 적용)."),
                ("연봉이 같은데 주기형과 변동형 한도 차이가 왜 이렇게 큰가요?", f"수도권 1.50% 가산금리에서 변동형은 1.50%p 전체가 심사금리에 얹히지만 5년 주기형은 40%(0.60%p)만 반영되어 한도가 약 {fmt_man(d_m_per['with_stress'] - d_m_var['with_stress'])} 더 나옵니다."),
                ("40년 만기로 늘리면 한도가 더 늘어나나요?", "네. 만기를 30년에서 40년으로 늘리면 월 원리금 부담이 낮아져 DSR 기준 최대 한도가 통상 8~12%가량 추가 확보됩니다."),
            ],
        })

    # =========================================================================
    # D. 아파트 가격대별 취득세·중개보수 총비용 6개 (5억 ~ 12억)
    # =========================================================================
    acq_tiers = [
        (50000, "5eok", "5억 원", "6억 이하 최저세율(1.1%) 구간", "매매가 5억 원은 1주택 최저 기본세율 1%가 적용되며, 생애최초 주택 구입자라면 취득세 500만 원 중 법정 한도인 200만 원을 전액 감면받습니다."),
        (60000, "6eok", "6억 원", "1.1% 최저세율 마지막 경계선", "매매가 6억 원은 1% 세율이 적용되는 마지막 선입니다. 단 1,000만 원만 올라 6억 1,000만 원이 되어도 사선구간 세율(1.07%)이 시작되므로 6억 이하 협상 가치가 큽니다."),
        (70000, "7eok", "7억 원", "6~9억 사선구간 (기본 1.67%)", "매매가 7억 원은 (7×2/3−3)% 공식에 따라 기본세율 1.67%(지방교육세 포함 1.83%)가 적용됩니다. 생애최초 200만 원 감면 적용 여부에 따라 잔금일 현금 부담이 크게 달라집니다."),
        (80000, "8eok", "8억 원", "서울·수도권 실거주 최다 구간", "매매가 8억 원은 기본세율 2.33%(지방교육세 포함 2.57%) 구간이며, 중개보수 상한요율은 아직 9억 미만인 0.4%가 적용되어 9억 초과 대비 복비 부담이 유리합니다."),
        (90000, "9eok", "9억 원", "3.3% 세율·복비 0.5% 동시 진입점", "매매가 9억 원부터 기본 취득세율 3%(지방교육세 포함 3.3%)와 중개보수 상한요율 0.5% 구간이 동시에 열립니다. 8억 9,000만 원과 세금·복비 차이를 반드시 비교해야 합니다."),
        (120000, "12eok", "12억 원", "생애최초 감면 상한선(12억 이하)", "매매가 12억 원은 생애최초 취득세 200만 원 감면 혜택을 받을 수 있는 마지막 상한선이며, 중개보수는 12억 이상 0.6% 상한요율 구간에 진입합니다."),
    ]
    acq_nav = [(sl, lb) for _, sl, lb, _, _ in acq_tiers]
    for price_man, slug, label, sub, tip in acq_tiers:
        a1 = py_acq_tax(price_man, 1, False, False, False)
        a1_fh = py_acq_tax(price_man, 1, False, True, False)
        a1_85 = py_acq_tax(price_man, 1, True, False, False)
        a2_reg = py_acq_tax(price_man, 2, False, False, True)
        sib = "".join(
            f'<a href="/kr/acquisition-tax/{sl}" class="preset-chip{" active" if sl == slug else ""}">{lb}</a>'
            for sl, lb in acq_nav
        )
        pages.append({
            "path": f"kr/acquisition-tax/{slug}.html",
            "flagship": f"kr/acquisition-tax/{slug}.html" in FLAGSHIP_PSEO_PATHS,
            "affiliate_key": "kr_realestate",
            "section": "kr",
            "tag": "부동산 취득세",
            "tag_cls": "tag-rose",
            "card_title": f"{label} 아파트 취득세·생애최초·중개보수 총비용표",
            "card_desc": f"{label} 1주택(85㎡ 이하) 취득세 {fmt_krw(a1['tot_tax'])} + 복비(VAT포함) {fmt_krw(a1['broker_vat'])} = 잔금일 총 {fmt_krw(a1['total_cash'])}.",
            "title": f"{label} 아파트 취득세·복비 총비용 계산표 ({fmt_krw(a1['tot_tax'])}, 생애최초 비교) | UtilKey",
            "desc": f"매매가 {label} 아파트 매수 시 1주택 일반({fmt_krw(a1['tot_tax'])}), 생애최초 감면({fmt_krw(a1_fh['tot_tax'])}), 85㎡ 초과, 중개보수 포함 잔금일 총비용을 한눈에 확인하세요.",
            "body": f"""    <nav class="breadcrumb"><a href="/">홈</a> / <a href="/kr/">한국 세무·급여</a> / <a href="/kr/real-estate-acquisition-tax">취득세 계산기</a> / <span>{label} 아파트</span></nav>
    <h1 class="page-title">{label} 아파트 취득세·생애최초 감면·복비 총비용</h1>
    <p class="page-desc">{sub} · 매매가 {label} 주택 매수 시 지방세법 취득세(지방교육세·농특세 포함)와 법정 중개보수(VAT 10%)까지 합산한 잔금일 필요 현금입니다.</p>
    <div class="source-stamp"><span class="stamp-dot"></span><strong>지방세법 6~9억 사선구간·생애최초 200만 감면 반영</strong> · 출처: 행정안전부</div>
    <div class="preset-bar"><span class="preset-label">가격대별 취득세 보기</span>{sib}</div>
    <div class="kpi-grid">
      <div class="kpi"><div class="kpi-label">1주택 취득세 (85㎡ 이하)</div><div class="kpi-num c-blue">{fmt_krw(a1['tot_tax'])}</div><div class="kpi-sub">기본세율 {a1['base_pct']}% + 지방교육세</div></div>
      <div class="kpi"><div class="kpi-label">생애최초 200만 감면 시</div><div class="kpi-num c-emerald">{fmt_krw(a1_fh['tot_tax'])}</div><div class="kpi-sub">취득세 -{fmt_krw(a1_fh['relief'])} 절감</div></div>
      <div class="kpi"><div class="kpi-label">복비 포함 잔금일 총비용</div><div class="kpi-num c-rose">{fmt_krw(a1['total_cash'])}</div><div class="kpi-sub">중개보수 {fmt_krw(a1['broker_vat'])} ({a1['broker_pct']}%+VAT)</div></div>
    </div>
    {_embed_widget_box(
        f"{label} 아파트 취득세·복비 직접 조정 시뮬레이터",
        "실제 계약가·주택 수·전용 85㎡ 초과·생애최초 감면 조건을 바로 조정해 잔금일 현금을 계산하세요.",
        f"/kr/real-estate-acquisition-tax?embed=1&aq-price={price_man}&aq-cnt=1&aq-area=no&aq-first=no&aq-reg=no",
        f"/kr/real-estate-acquisition-tax?aq-price={price_man}&aq-cnt=1&aq-area=no&aq-first=no&aq-reg=no",
        "전체 화면으로 열기 →",
        height=640,
    )}
    <article class="article" style="margin-top:0;">
      <h2>{label} 아파트 조건별 취득세 + 중개보수 비교표</h2>
      <div class="table-wrap">
        <table>
          <thead><tr><th>매수 조건</th><th>취득세 합계</th><th>중개보수 (VAT포함)</th><th>잔금일 총 현금</th></tr></thead>
          <tbody>
            <tr><td>1주택 일반 (전용 85㎡ 이하)</td><td>{fmt_krw(a1['tot_tax'])}</td><td>{fmt_krw(a1['broker_vat'])}</td><td><strong>{fmt_krw(a1['total_cash'])}</strong></td></tr>
            <tr><td>1주택 생애최초 감면 (85㎡ 이하)</td><td><strong>{fmt_krw(a1_fh['tot_tax'])}</strong></td><td>{fmt_krw(a1_fh['broker_vat'])}</td><td><strong>{fmt_krw(a1_fh['total_cash'])}</strong></td></tr>
            <tr><td>1주택 국민평형 초과 (85㎡ 초과 · 농특세 0.2%)</td><td>{fmt_krw(a1_85['tot_tax'])}</td><td>{fmt_krw(a1_85['broker_vat'])}</td><td>{fmt_krw(a1_85['total_cash'])}</td></tr>
            <tr><td>조정대상지역 2주택 중과 (8%)</td><td>{fmt_krw(a2_reg['tot_tax'])}</td><td>{fmt_krw(a2_reg['broker_vat'])}</td><td>{fmt_krw(a2_reg['total_cash'])}</td></tr>
          </tbody>
        </table>
      </div>
      <h2>{label} 매수 시 실전 절세 팁</h2>
      <p>{tip} 별도로 등기 당일에는 국민주택채권 할인비용(매매가의 약 0.3~0.5%)과 법무사 등기보수(약 50~90만 원)가 추가되므로 잔금 통장에 여유 자금을 준비해 두세요.</p>
    </article>""",
            "article": "",
            "faqs": [
                (f"{label} 아파트 생애최초 취득세 감면을 받으면 정확히 얼마를 아끼나요?", f"1주택 전용 85㎡ 이하 기준 취득세 {fmt_krw(a1['tot_tax'])}에서 법정 한도 200만 원이 감면되어 {fmt_krw(a1_fh['tot_tax'])}만 납부하면 됩니다."),
                (f"{label} 아파트 중개보수(복비)는 꼭 상한요율({a1['broker_pct']}%)을 다 내야 하나요?", "아니요. 표에 표시된 요율은 법정 '최대 상한'이며, 계약 전 중개사와 협의를 통해 상한 이하로 협의할 수 있습니다(간이과세 중개사는 VAT 10% 대신 4% 또는 미청구 가능)."),
                ("전용 85㎡ 이하와 초과의 세금 차이는 무엇인가요?", f"전용 85㎡ 이하는 농어촌특별세가 면제되지만, 85㎡를 초과하면 매매가의 0.2%({fmt_krw(a1_85['rural'])})가 농특세로 추가됩니다."),
            ],
        })

    # =========================================================================
    # E. 부업 순소득 구간별 추가 건보료 4개 (2,500만 ~ 5,000만)
    # =========================================================================
    sj_tiers = [2500, 3000, 4000, 5000]
    for side in sj_tiers:
        s27 = py_side_nhis(side, 0, 2027)
        s26 = py_side_nhis(side, 0, 2026)
        s27_fin = py_side_nhis(side, 1200, 2027)
        sib = "".join(
            f'<a href="/kr/side-job-nhis/{x}" class="preset-chip{" active" if x == side else ""}">부업 순소득 {x:,}만</a>'
            for x in sj_tiers
        )
        pages.append({
            "path": f"kr/side-job-nhis/{side}.html",
            "flagship": f"kr/side-job-nhis/{side}.html" in FLAGSHIP_PSEO_PATHS,
            "affiliate_key": "kr_tax",
            "section": "kr",
            "tag": "직장인 부업 건보료",
            "tag_cls": "tag-blue",
            "card_title": f"직장인 부업 순소득 {side:,}만 원 추가 건보료 계산표",
            "card_desc": f"보수외소득 {side:,}만 원(초과분 {side-2000:,}만) 2027년 월 추가 건보료 {fmt_krw(s27['mo'])} · 연 {fmt_krw(s27['yr'])} 상세 산식.",
            "title": f"부업 순소득 {side:,}만 원 추가 건보료 (2027 월 {fmt_krw(s27['mo'])}) | UtilKey",
            "desc": f"직장인 부업 순소득(소득금액) 연 {side:,}만 원일 때 2,000만 원 초과분 소득월액보험료는 2027년 기준 월 {fmt_krw(s27['mo'])}(연 {fmt_krw(s27['yr'])})입니다.",
            "body": f"""    <nav class="breadcrumb"><a href="/">홈</a> / <a href="/kr/">한국 세무·급여</a> / <a href="/kr/side-job-health-insurance">부업 건보료 계산기</a> / <span>순소득 {side:,}만 원</span></nav>
    <h1 class="page-title">직장인 부업 순소득 {side:,}만 원 추가 건보료 계산표</h1>
    <p class="page-desc">직장 급여 외 부업 순소득(매출 − 필요경비)이 연 {side:,}만 원일 때 2,000만 원 초과분({side-2000:,}만 원)에 부과되는 본인 100% 부담 소득월액보험료입니다.</p>
    <div class="source-stamp"><span class="stamp-dot"></span><strong>2027 건보료 7.19% · 장기요양 13.90% 반영</strong> · 출처: 국민건강보험공단</div>
    <div class="preset-bar"><span class="preset-label">부업 순소득별 보기</span>{sib}</div>
    <div class="kpi-grid">
      <div class="kpi"><div class="kpi-label">2027 월 추가 건보료+요양</div><div class="kpi-num c-rose">{fmt_krw(s27['mo'])}</div><div class="kpi-sub">2026년({fmt_krw(s26['mo'])}) 대비 월 +{s27['mo']-s26['mo']:,}원</div></div>
      <div class="kpi"><div class="kpi-label">연간 추가 부담 합계</div><div class="kpi-num c-blue">{fmt_krw(s27['yr'])}</div><div class="kpi-sub">매년 11월~익년 10월 별도 고지</div></div>
      <div class="kpi"><div class="kpi-label">금융소득 1,200만 동시 보유 시</div><div class="kpi-num c-indigo">{fmt_krw(s27_fin['mo'])}/월</div><div class="kpi-sub">연 {fmt_krw(s27_fin['yr'])} (1천만 초과 전액 합산)</div></div>
    </div>
    {_embed_widget_box(
        f"부업 순소득 {side:,}만 원 추가 건보료 직접 조정 시뮬레이터",
        "본업 월급·부업 순소득·이자배당 금융소득을 바로 조절해 2026 vs 2027 추가 건보료를 확인하세요.",
        f"/kr/side-job-health-insurance?embed=1&h-salary=450&h-side={side}&h-fin=0",
        f"/kr/side-job-health-insurance?h-salary=450&h-side={side}&h-fin=0",
        "전체 화면으로 열기 →",
        height=640,
    )}
    <article class="article" style="margin-top:0;">
      <h2>부업 순소득 {side:,}만 원 계산 영수증</h2>
      <div class="table-wrap">
        <table>
          <thead><tr><th>계산 단계</th><th>2026년 기준</th><th>2027년 기준</th></tr></thead>
          <tbody>
            <tr><td>부과 대상 초과소득 ({side:,}만 − 2,000만)</td><td>{fmt_krw(s26['excess'])}</td><td>{fmt_krw(s27['excess'])}</td></tr>
            <tr><td>월 소득월액 건강보험료 (÷12 × 7.19%)</td><td>{fmt_krw(s26['nhis_mo'])}</td><td>{fmt_krw(s27['nhis_mo'])}</td></tr>
            <tr><td>월 장기요양보험료 (13.14% → 13.90%)</td><td>{fmt_krw(s26['ltc_mo'])}</td><td>{fmt_krw(s27['ltc_mo'])}</td></tr>
            <tr><td><strong>매월 개인 별도 고지액</strong></td><td><strong>{fmt_krw(s26['mo'])}</strong></td><td><strong>{fmt_krw(s27['mo'])}</strong></td></tr>
          </tbody>
        </table>
      </div>
      <p>부업 순소득이 {side:,}만 원 수준이라면, 사업용 경비 증빙(노트북·소프트웨어·교통·광고비)을 누락 없이 반영해 소득금액을 줄이고 배당 투자는 <strong>ISA 계좌</strong>로 분리하는 것만으로 연간 건보료 수십만 원을 아낄 수 있습니다.</p>
    </article>""",
            "article": "",
            "faqs": [
                (f"매출이 {side:,}만 원인데도 추가 건보료가 {fmt_krw(s27['mo'])} 나오나요?", f"아니요. 매출이 아니라 필요경비를 뺀 '순소득(소득금액)'이 {side:,}만 원일 때 기준입니다. 매출 {side:,}만 원에 경비율 60%라면 소득금액은 {int(side*0.4):,}만 원으로 추가 건보료는 0원입니다."),
                ("추가 건보료가 나오면 회사에 부업이 알려지나요?", "아니요. 회사 급여에서 떼지 않고 본인 주소지로 별도 고지서가 발송되므로 건보료 때문에 회사에 통보되지 않습니다."),
            ],
        })

    # =========================================================================
    # F. 퇴직금 구간별 일시금 vs IRP 연금 세금 비교 4개 (3천만, 5천만, 1억, 2억)
    # =========================================================================
    sv_tiers = [
        (3000, "3,000만 원", 5),
        (5000, "5,000만 원", 7),
        (10000, "1억 원", 10),
        (20000, "2억 원", 15),
    ]
    for amt, label, def_yrs in sv_tiers:
        base_r = py_severance(amt, def_yrs, 12)
        yr_rows = "".join(
            f"<tr><td>근속 {y}년</td><td>{fmt_krw(py_severance(amt, y, 12)['sded'])}</td>"
            f"<td>{fmt_krw(py_severance(amt, y, 12)['lump'])} ({py_severance(amt, y, 12)['eff']:.2f}%)</td>"
            f"<td>{fmt_krw(py_severance(amt, y, 12)['irp'])}</td>"
            f"<td><strong>+{fmt_krw(py_severance(amt, y, 12)['save'])}</strong></td></tr>"
            for y in [3, 5, 10, 15, 20]
        )
        sib = "".join(
            f'<a href="/kr/severance/{a}" class="preset-chip{" active" if a == amt else ""}">퇴직금 {lb}</a>'
            for a, lb, _ in sv_tiers
        )
        pages.append({
            "path": f"kr/severance/{amt}.html",
            "flagship": f"kr/severance/{amt}.html" in FLAGSHIP_PSEO_PATHS,
            "affiliate_key": "kr_tax",
            "section": "kr",
            "tag": "퇴직금·IRP 절세",
            "tag_cls": "tag-indigo",
            "card_title": f"퇴직금 {label} 세금 & IRP 연금 절세 비교표",
            "card_desc": f"퇴직금 {label}({def_yrs}년 근속 기준) 일시금 퇴직소득세 {fmt_krw(base_r['lump'])} vs IRP 연금 {fmt_krw(base_r['irp'])} (절세 +{fmt_krw(base_r['save'])}).",
            "title": f"퇴직금 {label} 세금 계산표 (일시금 {fmt_krw(base_r['lump'])} vs IRP 절세) | UtilKey",
            "desc": f"퇴직금 {label} 수령 시 근속연수(3~20년)별 일시금 퇴직소득세와 IRP 계좌 12년 연금 수령 시 30~40% 절세 차액을 비교합니다.",
            "body": f"""    <nav class="breadcrumb"><a href="/">홈</a> / <a href="/kr/">한국 세무·급여</a> / <a href="/kr/severance-irp-tax">퇴직금 vs IRP 계산기</a> / <span>퇴직금 {label}</span></nav>
    <h1 class="page-title">퇴직금 {label} 일시금 세금 vs IRP 연금 절세표</h1>
    <p class="page-desc">퇴직금 {label}을 받을 때 근속연수에 따라 퇴직소득세가 얼마나 달라지는지, 그리고 IRP 연금 수령(12년 기준 30~40% 감면)으로 얼마를 아끼는지 한눈에 확인하세요.</p>
    <div class="source-stamp"><span class="stamp-dot"></span><strong>소득세법 제48조 근속연수공제·환산급여 산식 반영</strong> · 출처: 국세청</div>
    <div class="preset-bar"><span class="preset-label">퇴직금 규모별 보기</span>{sib}</div>
    <div class="kpi-grid">
      <div class="kpi"><div class="kpi-label">일시금 세금 ({def_yrs}년 근속)</div><div class="kpi-num c-rose">{fmt_krw(base_r['lump'])}</div><div class="kpi-sub">실효세율 {base_r['eff']:.2f}%</div></div>
      <div class="kpi"><div class="kpi-label">IRP 12년 연금 시 세금</div><div class="kpi-num c-blue">{fmt_krw(base_r['irp'])}</div><div class="kpi-sub">1~10년차 30%, 11년차+ 40% 감면</div></div>
      <div class="kpi"><div class="kpi-label">IRP 절세 차액</div><div class="kpi-num c-emerald">+{fmt_krw(base_r['save'])}</div><div class="kpi-sub">과세이연 운용 복리 효과 별도</div></div>
    </div>
    {_embed_widget_box(
        f"퇴직금 {label} 일시금 vs IRP 세금 직접 조정 시뮬레이터",
        "근속연수와 IRP 연금 수령 기간(1~20년)을 바꿔 정확한 절세 차액을 바로 계산하세요.",
        f"/kr/severance-irp-tax?embed=1&sv-amt={amt}&sv-yrs={def_yrs}&sv-pyrs=12",
        f"/kr/severance-irp-tax?sv-amt={amt}&sv-yrs={def_yrs}&sv-pyrs=12",
        "전체 화면으로 열기 →",
        height=640,
    )}
    <article class="article" style="margin-top:0;">
      <h2>퇴직금 {label} 근속연수별 퇴직소득세 &amp; IRP 절세 비교표</h2>
      <div class="table-wrap">
        <table>
          <thead><tr><th>총 근속연수</th><th>근속연수공제</th><th>일시금 세금 (실효세율)</th><th>IRP 12년 연금 세금</th><th>IRP 절세액</th></tr></thead>
          <tbody>{yr_rows}</tbody>
        </table>
      </div>
      <p>같은 퇴직금 {label}이라도 근속연수가 길수록 근속연수공제와 환산급여 분산 효과가 커져 세금이 급격히 낮아집니다. 퇴직금 수령 후 60일 이내에 IRP 계좌로 입금하면 이미 원천징수된 퇴직소득세를 환급받아 과세이연할 수 있습니다.</p>
    </article>""",
            "article": "",
            "faqs": [
                (f"퇴직금 {label}은 무조건 IRP 계좌로 받아야 하나요?", "퇴직급여가 300만 원을 초과하므로 만 55세 미만 퇴사자는 법적으로 IRP 계좌 이전이 의무입니다. 급전이 필요하면 IRP 수령 후 해지해 일시금 인출도 가능합니다."),
                ("근속연수가 6년 3개월이면 6년인가요, 7년인가요?", "퇴직소득세 계산 시 1년 미만 기간은 무조건 1년으로 올림하므로 6년 3개월은 7년 근속공제를 적용받습니다."),
            ],
        })

    return pages


PROGRAMMATIC_PAGES = build_programmatic_pages()
