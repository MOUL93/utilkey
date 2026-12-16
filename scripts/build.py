#!/usr/bin/env python3
"""UtilKey Static Site Generator (v2) — dist/ Output, data/rates.json SSOT, Two-Stage Monetization Flags."""
import hashlib
import json
import os
import shutil

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DIST = os.path.join(ROOT, "dist")
BASE_URL = "https://utilkey.com"
ADSENSE_ID = "ca-pub-2578674255294079"

with open(os.path.join(ROOT, "data", "rates.json"), encoding="utf-8") as _rf:
    RATES = json.load(_rf)

TODAY = RATES["meta"]["updated"]
RATES_HASH = hashlib.sha256(json.dumps(RATES, sort_keys=True).encode("utf-8")).hexdigest()[:8]
ASSET_VER = f"{TODAY.replace('-', '')}-{RATES_HASH}"

# =============================================================================
# TWO-STAGE ACTIVATION SWITCHES (Step A: AdSense Review -> Step B: Post-Approval)
# Set UTILKEY_STEP_B=1 in env for Step B dry-run verification without editing code.
# =============================================================================
_STEP_B_ENV = os.environ.get("UTILKEY_STEP_B") == "1"
PSEO_FULL_INDEX = _STEP_B_ENV or False      # Step A: 6 flagship pSEO indexed; Step B: True (all 32 indexed)
ADSENSE_ENABLED = _STEP_B_ENV or False      # Step A: False (clean review); Step B: True (manual slots)
AFFILIATES_ENABLED = _STEP_B_ENV or False   # Step A: False (zero affiliate links); Step B: True

# Paste your 3 AdSense Display Ad Unit slot IDs after approval (no Above-the-Fold TOP ad)
ADSENSE_SLOTS = {
    "result_top": os.environ.get("UTILKEY_AD_RESULT_TOP", "0000000001" if _STEP_B_ENV else ""),
    "mid": os.environ.get("UTILKEY_AD_MID", "0000000002" if _STEP_B_ENV else ""),
    "bottom": os.environ.get("UTILKEY_AD_BOTTOM", "0000000003" if _STEP_B_ENV else ""),
}

# Self-serve, zero-communication cash affiliate links (Step B: replace placeholder URLs with your ref links)
AFFILIATE_GROUPS = {
    "kr_tax": {
        "lang": "ko",
        "kicker": "실전 절세·업무 추천 도구",
        "disclosure": "이 영역에는 쿠팡 파트너스 및 제휴 링크가 포함되어 있으며, 이용 시 일정액의 수수료를 제공받을 수 있습니다.",
        "items": [
            {
                "name": "프리랜서·N잡러 절세 실무서 베스트",
                "desc": "5월 종합소득세·간편장부·건보료 절세 실무를 한 번에 정리하는 검증된 도서 모음",
                "cta": "도서 목록 보기 →",
                "url": os.environ.get("UTILKEY_AFF_COUPANG_BOOK", "https://www.coupang.com/np/search?q=%ED%94%84%EB%A6%AC%EB%9E%9C%EC%84%9C+%EC%A0%88%EC%84%B8"),
            },
            {
                "name": "홈오피스 경비처리 추천 장비",
                "desc": "사업용 카드로 경비 처리 가능한 업무용 노트북·모니터·영수증 스캐너",
                "cta": "추천 장비 보기 →",
                "url": os.environ.get("UTILKEY_AFF_COUPANG_GEAR", "https://www.coupang.com/np/search?q=%EC%97%85%EB%AC%B4%EC%9A%A9+%EB%AA%A8%EB%8B%88%ED%84%B0"),
            },
        ],
    },
    "kr_realestate": {
        "lang": "ko",
        "kicker": "잔금·이사 준비 체크리스트",
        "disclosure": "이 영역에는 제휴 링크가 포함되어 있으며, 견적 신청 또는 구매 시 일정액의 수수료를 제공받을 수 있습니다.",
        "items": [
            {
                "name": "포장이사·입주청소 무료 견적 비교",
                "desc": "잔금일 확정 후 최소 3곳 업체 견적을 1분 만에 비교해 이사 비용 절감",
                "cta": "무료 견적 비교 →",
                "url": os.environ.get("UTILKEY_AFF_KR_MOVING", "https://www.coupang.com/np/search?q=%EC%9E%85%EC%A3%BC+%EC%B2%AD%EC%86%8C+%EC%9A%A9%ED%92%88"),
            },
            {
                "name": "부동산 계약·등기·세무 실무 도서",
                "desc": "생애최초 취득세 감면, 셀프등기, 주담대 체크리스트 필수 참고서",
                "cta": "관련 도서 보기 →",
                "url": os.environ.get("UTILKEY_AFF_COUPANG_RE", "https://www.coupang.com/np/search?q=%EB%B6%80%EB%8F%99%EC%82%B0+%EC%B7%A8%EB%93%9D%EC%84%B8+%EC%85%80%ED%94%84%EB%93%B1%EA%B8%B0"),
            },
        ],
    },
    "en_ai": {
        "lang": "en",
        "kicker": "Recommended AI Workflow & Automation Tools",
        "disclosure": "Disclosure: Some links below are affiliate links. We may earn a commission at no extra cost to you.",
        "items": [
            {
                "name": "Make.com — Visual AI & Batch Workflow Automation",
                "desc": "Route prompts across OpenAI, Claude, and Gemini with automated webhooks and nightly batch queues.",
                "cta": "Explore Make.com →",
                "url": os.environ.get("UTILKEY_AFF_MAKE", "https://www.make.com/en"),
            },
            {
                "name": "n8n Cloud — Developer-First AI Agent Pipelines",
                "desc": "Build cached multi-step LLM chains and cost-controlled webhooks with full code nodes.",
                "cta": "Explore n8n →",
                "url": os.environ.get("UTILKEY_AFF_N8N", "https://n8n.io/"),
            },
        ],
    },
    "en_saas": {
        "lang": "en",
        "kicker": "Lean SaaS Growth & Analytics Stack",
        "disclosure": "Disclosure: Some links below are affiliate links. We may earn a commission at no extra cost to you.",
        "items": [
            {
                "name": "Rewardful — Self-Serve Stripe Affiliate & Referral Tracking",
                "desc": "Lower paid CAC by turning existing SaaS users into recurring affiliates connected directly to Stripe.",
                "cta": "Explore Rewardful →",
                "url": os.environ.get("UTILKEY_AFF_REWARDFUL", "https://www.rewardful.com/"),
            },
            {
                "name": "Plausible Analytics — Lightweight Privacy-First SaaS Analytics",
                "desc": "Track MRR funnel conversions and signup attribution with a <1KB cookieless script.",
                "cta": "Explore Plausible →",
                "url": os.environ.get("UTILKEY_AFF_PLAUSIBLE", "https://plausible.io/"),
            },
        ],
    },
}


def render_ad_slot(slot_name):
    """Build-time conditional manual AdSense slot. Emits empty string during Step A."""
    if not ADSENSE_ENABLED:
        return ""
    slot_id = ADSENSE_SLOTS.get(slot_name, "").strip()
    if not slot_id:
        return ""
    return (
        f'\n    <div class="uk-ad-slot is-active" data-slot-type="{slot_name}">'
        f'<ins class="adsbygoogle" style="display:block" data-ad-client="{ADSENSE_ID}" '
        f'data-ad-slot="{slot_id}" data-ad-format="auto" data-full-width-responsive="true"></ins>'
        f'<script>(adsbygoogle = window.adsbygoogle || []).push({{}});</script></div>'
    )


def render_affiliate_box(group_key):
    """Build-time conditional self-serve affiliate box. Emits empty string during Step A."""
    if not AFFILIATES_ENABLED or not group_key or group_key not in AFFILIATE_GROUPS:
        return ""
    grp = AFFILIATE_GROUPS[group_key]
    cards = "".join(
        f'<a href="{item["url"]}" class="uk-partner-card" target="_blank" rel="sponsored noopener noreferrer">'
        f'<strong>{item["name"]}</strong><span>{item["desc"]}</span><em>{item["cta"]}</em></a>'
        for item in grp["items"]
    )
    return (
        f'\n    <aside class="uk-partner-box" aria-label="{grp["kicker"]}">'
        f'<div class="uk-partner-head"><span>{grp["kicker"]}</span></div>'
        f'<div class="uk-partner-grid">{cards}</div>'
        f'<p class="uk-disclosure">{grp["disclosure"]}</p>'
        f"</aside>"
    )


def render_page(
    rel_path,
    title,
    description,
    body_html,
    active_nav="home",
    lang="ko",
    extra_head="",
    extra_scripts="",
    json_ld=None,
    robots=None,
):
    """Render one static HTML page into dist/ and return its canonical URL if indexable."""
    if rel_path == "index.html":
        clean_path = "/"
    elif rel_path.endswith("/index.html"):
        clean_path = "/" + rel_path[: -len("index.html")]
    elif rel_path.endswith(".html"):
        clean_path = "/" + rel_path[: -len(".html")]
    else:
        clean_path = "/" + rel_path
    canonical = BASE_URL + clean_path

    if active_nav == "kr":
        brand_sub = "한국 세무·건보·대출·부동산 시뮬레이터"
        brand_href = "/kr/"
        nav_items = [
            ("kr_hub", "/kr/", "전체 계산기"),
            ("kr_nhis", "/kr/nhis-dependent-eligibility", "건보·피부양자"),
            ("kr_dsr", "/kr/stress-dsr-loan-limit", "DSR·대환대출"),
            ("kr_tax", "/kr/freelancer-tax-refund", "프리랜서·간이"),
            ("kr_irp", "/kr/severance-irp-tax", "퇴직IRP·연봉"),
            ("guides", "/guides/", "심층 가이드"),
        ]
    elif active_nav == "en":
        brand_sub = "AI &amp; SaaS FinOps Calculators"
        brand_href = "/en/"
        nav_items = [
            ("en_hub", "/en/", "FinOps Hub"),
            ("en_ai", "/en/ai-api-cost-calculator", "AI API Cost"),
            ("en_saas", "/en/saas-mrr-churn-calculator", "SaaS MRR"),
            ("en_g_ai", "/guides/llm-api-pricing-and-optimization", "AI FinOps Guide"),
            ("en_g_saas", "/guides/saas-churn-ltv-playbook", "SaaS Playbook"),
            ("kr", "/kr/", "KR Tax (한국어)"),
        ]
    else:
        brand_sub = "AI &amp; SaaS FinOps Calculators" if lang == "en" else "한국 세무·건보·대출 &amp; FinOps 시뮬레이터"
        brand_href = "/en/" if lang == "en" else "/"
        nav_items = (
            [
                ("en", "/en/", "FinOps Hub"),
                ("en_ai", "/en/ai-api-cost-calculator", "AI API Cost"),
                ("en_saas", "/en/saas-mrr-churn-calculator", "SaaS MRR"),
                ("guides", "/guides/", "Guides"),
                ("kr", "/kr/", "KR Tax (한국어)"),
            ]
            if lang == "en"
            else [
                ("home", "/", "홈"),
                ("kr", "/kr/", "세무·건보·대출"),
                ("guides", "/guides/", "심층 가이드"),
                ("en", "/en/", "EN FinOps"),
                ("about", "/about", "출처·검증"),
            ]
        )

    desktop_links = "\n        ".join(
        f'<a href="{href}" class="nav-link{" active" if (href == clean_path or key == active_nav) else ""}">{label}</a>'
        for key, href, label in nav_items
    )
    mobile_links = "\n      ".join(
        f'<a href="{href}" class="{"active" if (href == clean_path or key == active_nav) else ""}">{label}</a>'
        for key, href, label in nav_items
    )

    footer_links_html = (
        '<a href="/en/">AI &amp; SaaS FinOps</a><a href="/guides/">Guides</a><a href="/kr/">KR Tax</a>'
        '<a href="/about">About</a><a href="/privacy">Privacy</a><a href="/terms">Terms</a><a href="/contact">Contact</a>'
        if lang == "en"
        else '<a href="/">홈</a><a href="/kr/">세무·건보·대출</a><a href="/guides/">심층 가이드</a><a href="/en/">EN FinOps</a>'
        '<a href="/about">출처·소개</a><a href="/privacy">개인정보처리방침</a><a href="/terms">이용약관</a><a href="/contact">문의</a>'
    )

    ld_tag = ""
    if json_ld:
        ld_tag = f'\n  <script type="application/ld+json">{json.dumps(json_ld, ensure_ascii=False)}</script>'

    robots_tag = f'\n  <meta name="robots" content="{robots}" />' if robots else ""

    # Load Korean Pretendard webfont ONLY on lang="ko" pages (zero font bloat on EN pages)
    font_tags = (
        '\n  <link rel="preconnect" href="https://cdn.jsdelivr.net" crossorigin />'
        '\n  <link rel="stylesheet" href="https://cdn.jsdelivr.net/gh/orioncactus/pretendard@v1.3.9/dist/web/variable/pretendardvariable-dynamic-subset.min.css" />'
        if lang == "ko"
        else ""
    )

    footer_tagline = (
        "100% browser-side FinOps &amp; tax calculators. Zero server uploads or account tracking."
        if lang == "en"
        else "모든 세무·금융 계산기는 100% 브라우저 내부에서 동작하며, 입력값은 외부 서버로 전송되지 않습니다."
    )

    og_locale = "en_US" if lang == "en" else "ko_KR"

    html = f"""<!DOCTYPE html>
<html lang="{lang}">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>{title}</title>
  <meta name="description" content="{description}" />{robots_tag}
  <meta property="og:site_name" content="UtilKey" />
  <meta property="og:locale" content="{og_locale}" />
  <meta property="og:title" content="{title}" />
  <meta property="og:description" content="{description}" />
  <meta property="og:type" content="website" />
  <meta property="og:url" content="{canonical}" />
  <meta property="og:image" content="{BASE_URL}/assets/og-cover.jpg" />
  <meta property="og:image:width" content="1200" />
  <meta property="og:image:height" content="630" />
  <meta name="twitter:card" content="summary_large_image" />
  <meta name="twitter:title" content="{title}" />
  <meta name="twitter:description" content="{description}" />
  <meta name="twitter:image" content="{BASE_URL}/assets/og-cover.jpg" />
  <meta name="google-adsense-account" content="{ADSENSE_ID}" />
  <meta name="naver-site-verification" content="a03603d15dfd5e1363d44794bef5d141061c4141" />
  <meta name="msvalidate.01" content="6E91FA5B8F0F58510BE515BB56BBCAB8" />{font_tags}
  <link rel="icon" type="image/svg+xml" href="/assets/favicon.svg" />
  <link rel="alternate" type="application/rss+xml" title="UtilKey Feed" href="{BASE_URL}/rss.xml" />
  <link rel="canonical" href="{canonical}" />
  <link rel="stylesheet" href="/assets/ui.css?v={ASSET_VER}" />
  <script async src="https://pagead2.googlesyndication.com/pagead/js/adsbygoogle.js?client={ADSENSE_ID}" crossorigin="anonymous"></script>
  <script src="/assets/site.js?v={ASSET_VER}"></script>{extra_head}{ld_tag}
</head>
<body>
  <header class="site-header">
    <div class="header-inner">
      <a href="{brand_href}" class="brand">
        <span class="brand-badge">UK</span>
        <span>
          <span class="brand-name">UtilKey</span>
          <span class="brand-sub">{brand_sub}</span>
        </span>
      </a>
      <nav class="nav-desktop" aria-label="Main navigation">
        {desktop_links}
      </nav>
      <button type="button" id="uk-mobile-btn" class="mobile-toggle" aria-label="Toggle menu" aria-expanded="false">
        <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><path d="M4 6h16M4 12h16M4 18h16"/></svg>
      </button>
    </div>
    <nav id="uk-mobile-nav" class="nav-mobile" aria-label="Mobile navigation">
      {mobile_links}
    </nav>
  </header>
  <main class="container">
{body_html}
  </main>
  <footer class="site-footer">
    <div class="footer-inner">
      <div>
        <div style="font-weight:800;color:#111315;font-size:14px;">UtilKey (utilkey.com)</div>
        <p style="margin:4px 0 0;">{footer_tagline}</p>
      </div>
      <div class="footer-links">
        {footer_links_html}
      </div>
    </div>
  </footer>
{extra_scripts}
</body>
</html>
"""
    full_path = os.path.join(DIST, rel_path)
    os.makedirs(os.path.dirname(full_path), exist_ok=True)
    with open(full_path, "w", encoding="utf-8") as f:
        f.write(html)
    is_noindex = bool(robots and "noindex" in robots.lower())
    return None if is_noindex else canonical


def build_faq_html(faqs):
    items = []
    for idx, (q, a) in enumerate(faqs):
        op = " open" if idx == 0 else ""
        items.append(f"<details{op}><summary>Q. {q}</summary><p>{a}</p></details>")
    return '<div class="faq-list">\n' + "\n".join(items) + "\n</div>"


def tool_graph_schema(name, desc, url, category, hub_name, hub_url, faqs):
    graph = [
        {
            "@type": "WebApplication",
            "name": name,
            "description": desc,
            "url": url,
            "applicationCategory": category,
            "operatingSystem": "All",
            "offers": {"@type": "Offer", "price": "0", "priceCurrency": "USD"},
            "publisher": {"@type": "Organization", "name": "UtilKey", "url": BASE_URL},
        },
        {
            "@type": "BreadcrumbList",
            "itemListElement": [
                {"@type": "ListItem", "position": 1, "name": "UtilKey", "item": BASE_URL + "/"},
                {"@type": "ListItem", "position": 2, "name": hub_name, "item": BASE_URL + hub_url},
                {"@type": "ListItem", "position": 3, "name": name, "item": url},
            ],
        },
    ]
    if faqs:
        graph.append(
            {
                "@type": "FAQPage",
                "mainEntity": [
                    {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}}
                    for q, a in faqs
                ],
            }
        )
    return {"@context": "https://schema.org", "@graph": graph}


def build_related_html(pages, current_path, title_text="함께 쓰면 좋은 도구"):
    cards = []
    for p in pages:
        if p["path"] == current_path:
            continue
        href = "/" + p["path"][:-5]
        cards.append(
            f'<a href="{href}" class="card">'
            f'<span class="tag {p["tag_cls"]}">{p["tag"]}</span>'
            f'<h3>{p["card_title"]}</h3>'
            f'<p>{p["card_desc"]}</p></a>'
        )
        if len(cards) >= 3:
            break
    if not cards:
        return ""
    return f"""    <div class="section-head"><h2>{title_text}</h2></div>
    <div class="grid-3">{"".join(cards)}</div>"""


def prepare_dist():
    """Clean dist/, copy only active static assets & verification files, and emit dist/assets/rates.js."""
    if os.path.exists(DIST):
        shutil.rmtree(DIST)
    os.makedirs(os.path.join(DIST, "assets", "img"), exist_ok=True)

    # Copy active root static files
    for fname in ["ads.txt", "robots.txt", "e8b4f7c2a9d14e6b8f0a3c5d7e2f1a9c.txt"]:
        src = os.path.join(ROOT, fname)
        if os.path.exists(src):
            shutil.copy2(src, os.path.join(DIST, fname))

    # Copy only active assets (exclude pruned game/tools JS & raw images)
    active_asset_files = [
        "charts.js",
        "en-calc.js",
        "favicon.svg",
        "kr-calc.js",
        "og-cover.jpg",
        "site.js",
        "ui.css",
    ]
    for fname in active_asset_files:
        src = os.path.join(ROOT, "assets", fname)
        if os.path.exists(src):
            shutil.copy2(src, os.path.join(DIST, "assets", fname))

    active_imgs = ["cat-en-ai.webp", "cat-kr-finance.webp", "hero-og.webp"]
    for fname in active_imgs:
        src = os.path.join(ROOT, "assets", "img", fname)
        if os.path.exists(src):
            shutil.copy2(src, os.path.join(DIST, "assets", "img", fname))

    # Emit SSOT browser/Node rates module from data/rates.json
    rates_js = "// Auto-generated from data/rates.json by scripts/build.py — do not edit directly.\n"
    rates_js += "globalThis.UTILKEY_RATES = " + json.dumps(RATES, ensure_ascii=False, indent=2) + ";\n"
    with open(os.path.join(DIST, "assets", "rates.js"), "w", encoding="utf-8") as f:
        f.write(rates_js)


def _kr_affiliate_key(path):
    if any(k in path for k in ("stress-dsr", "acquisition-tax", "loan-refinance", "housing-subscription")):
        return "kr_realestate"
    return "kr_tax"


def main():
    from content_kr import KR_PAGES
    from content_en import EN_PAGES
    from content_guides import GUIDE_PAGES
    from content_programmatic import PROGRAMMATIC_PAGES

    prepare_dist()
    sitemap_urls = []

    k26 = RATES["krRates"]["2026"]
    k27 = RATES["krRates"]["2027"]

    # Build Home Page (Focused 2-Suite Hub: KR Tax/Finance + EN AI & SaaS FinOps)
    all_tool_cards = []
    for p in KR_PAGES:
        all_tool_cards.append(("kr", p["tag"], p["tag_cls"], "/" + p["path"][:-5], p["card_title"], p["card_desc"]))
    for p in EN_PAGES:
        all_tool_cards.append(("en", p["tag"], p["tag_cls"], "/" + p["path"][:-5], p["card_title"], p["card_desc"]))

    home_cards_html = [
        f'<a href="{href}" class="card" data-category="{cat}">'
        f'<span class="tag {tag_cls}">{tag}</span>'
        f"<h3>{ctitle}</h3><p>{cdesc}</p></a>"
        for cat, tag, tag_cls, href, ctitle, cdesc in all_tool_cards
    ]

    guide_cards_html = [
        f'<a href="/{g["path"][:-5]}" class="card">'
        f'<span class="tag {g["tag_cls"]}">{g["tag"]}</span>'
        f'<h3>{g["card_title"]}</h3><p>{g["card_desc"]}</p></a>'
        for g in GUIDE_PAGES
    ]

    home_body = f"""    <section class="hero">
      <div>
        <div class="hero-eyebrow"><span class="hero-dot"></span>2026–2027 공식 법령 기준 · 100% 브라우저 로컬 연산</div>
        <h1>복잡한 한국 세무·건보·대출부터<br/>AI·SaaS FinOps 예산까지 한 번에</h1>
        <p>피부양자 탈락·스트레스 DSR 3단계·지역건보 vs 임의계속·대환대출·퇴직금 IRP·3.3% 환급 계산기와 LLM API·SaaS MRR 시뮬레이터를 로그인 없이 즉시 사용하세요.</p>
        <div class="hero-search">
          <svg class="hero-search-icon" width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><circle cx="11" cy="11" r="8"/><path d="m21 21-4.3-4.3"/></svg>
          <input type="text" id="uk-tool-search" placeholder="도구 검색 (피부양자, DSR, 부업 건보료, 대환대출, 퇴직금 IRP, 연봉, AI API...)" aria-label="도구 검색" />
          <span class="hero-kbd">⌘K</span>
        </div>
      </div>
      <div class="hero-visual">
        <img src="/assets/img/hero-og.webp" alt="UtilKey 세무·금융·AI FinOps 시뮬레이터 허브" width="640" height="400" loading="eager" />
      </div>
    </section>

    <div class="suites-grid-2">
      <a href="/kr/" class="suite-card">
        <div class="suite-thumb"><img src="/assets/img/cat-kr-finance.webp" alt="한국 세무·건보·대출·부동산 계산기" width="320" height="200" loading="lazy" /></div>
        <div class="suite-body">
          <span class="suite-kicker">KR TAX &amp; FINANCE · {len(KR_PAGES)} TOOLS</span>
          <h3>한국 세무·건보·대출·부동산</h3>
          <p>피부양자 탈락, 스트레스 DSR 3단계, 지역건보 vs 임의계속 36개월, 대환대출, 3.3% 환급, 퇴직금 IRP</p>
        </div>
      </a>
      <a href="/en/" class="suite-card">
        <div class="suite-thumb"><img src="/assets/img/cat-en-ai.webp" alt="Global AI API and SaaS FinOps Calculators" width="320" height="200" loading="lazy" /></div>
        <div class="suite-body">
          <span class="suite-kicker">GLOBAL FINOPS · {len(EN_PAGES)} TOOLS</span>
          <h3>AI API &amp; SaaS FinOps (English)</h3>
          <p>LLM API Token Cost (Dec 2026 &amp; Jan 1, 2027 Gemini 2× Hike) and 24-Month SaaS MRR &amp; Churn Ceiling Simulator</p>
        </div>
      </a>
    </div>

    <div class="section-head" style="margin-top:16px;">
      <h2>전체 시뮬레이터 ({len(all_tool_cards)}종)</h2>
    </div>
    <div class="filter-bar" role="tablist" aria-label="카테고리 필터">
      <button type="button" class="filter-btn active" data-filter="all">전체 ({len(all_tool_cards)})</button>
      <button type="button" class="filter-btn" data-filter="kr">한국 세무·건보·대출 ({len(KR_PAGES)})</button>
      <button type="button" class="filter-btn" data-filter="en">AI &amp; SaaS FinOps ({len(EN_PAGES)})</button>
    </div>

    <div class="grid-3">
      {"".join(home_cards_html)}
    </div>{render_ad_slot("mid")}

    <div class="section-head">
      <h2>실전 심층 가이드 &amp; 리서치</h2>
      <a href="/guides/">전체 {len(GUIDE_PAGES)}편 보기 →</a>
    </div>
    <div class="grid-2">
      {"".join(guide_cards_html)}
    </div>

    <article class="article">
      <h2>설계 원칙: 공식 고시 동기화, 프라이버시, 투명한 산식</h2>
      <p>UtilKey는 단일 기준 파일(<code>data/rates.json</code>)로 공식 법령과 API 가격을 관리하며, 100% 브라우저 내부 연산으로 개인 입력 데이터를 외부로 전송하지 않습니다.</p>
      <ul>
        <li><strong>연도 비교 지원 (2026 vs 2027):</strong> 최저임금({k26['minHourly']:,}원 → {k27['minHourly']:,}원), 국민연금({k26['pensionEmpRate']*200:.1f}% → {k27['pensionEmpRate']*200:.1f}%), 장기요양보험료율({k26['ltcOfNhis']*100:.2f}% → {k27['ltcOfNhis']*100:.2f}%), 실업급여 하한액({k26['unempDailyMin8h']:,}원 → {k27['unempDailyMin8h']:,}원)을 즉시 대조합니다.</li>
        <li><strong>100% 브라우저 로컬 연산:</strong> 급여·소득·대출·API 사용량 입력값은 외부 서버로 전송되거나 저장되지 않고 기기 메모리 안에서만 처리됩니다.</li>
        <li><strong>공식 1차 출처 공개:</strong> 모든 계산기와 가이드 하단에 법령 조항, 적용 공식, 정부·공급사 공식 원문 링크를 명시합니다.</li>
      </ul>
    </article>"""

    sitemap_urls.append(
        render_page(
            "index.html",
            "UtilKey — 2027 한국 세무·건보·대출 계산기 & AI·SaaS FinOps 시뮬레이터",
            "2026·2027 최저임금·국민연금·건보료·피부양자·스트레스 DSR·퇴직금 IRP·3.3% 환급 계산기와 글로벌 LLM API·SaaS MRR 비용 시뮬레이터.",
            home_body,
            active_nav="home",
            lang="ko",
            json_ld={
                "@context": "https://schema.org",
                "@type": "WebSite",
                "name": "UtilKey",
                "url": BASE_URL + "/",
                "description": "Free client-side Korean 2026–2027 tax, health insurance & loan calculators and global AI/SaaS FinOps simulators.",
            },
        )
    )

    # Category Hub: /kr/
    kr_cards = "".join(
        f'<a href="/{p["path"][:-5]}" class="card"><span class="tag {p["tag_cls"]}">{p["tag"]}</span><h3>{p["card_title"]}</h3><p>{p["card_desc"]}</p></a>'
        for p in KR_PAGES
    )
    visible_prog = PROGRAMMATIC_PAGES if PSEO_FULL_INDEX else [p for p in PROGRAMMATIC_PAGES if p.get("flagship")]
    prog_groups = [
        ("2027 연봉 구간별 실수령액표", [p for p in visible_prog if p["path"].startswith("kr/salary/")]),
        ("2027 최저임금 근무시간별 월급표", [p for p in visible_prog if p["path"].startswith("kr/minimum-wage/")]),
        ("스트레스 DSR 3단계 연소득별 한도표", [p for p in visible_prog if p["path"].startswith("kr/stress-dsr/")]),
        ("아파트 가격대별 취득세·복비표", [p for p in visible_prog if p["path"].startswith("kr/acquisition-tax/")]),
        ("부업 건보료 · 퇴직금 IRP 구간표", [p for p in visible_prog if p["path"].startswith("kr/side-job-nhis/") or p["path"].startswith("kr/severance/")]),
    ]
    prog_html = "".join(
        f'<div class="panel" style="padding:18px 20px;margin-bottom:12px;">'
        f'<div style="font-size:13.5px;font-weight:700;color:#111315;margin-bottom:10px;">{gtitle}</div>'
        f'<div class="preset-bar" style="margin-bottom:0;">'
        + "".join(
            f'<a href="/{p["path"][:-5]}" class="preset-chip">{p["card_title"].replace(" 실수령액 · 월급 공제표","").replace(" 월급·주휴수당 실수령액","").replace(" 스트레스 DSR 3단계 주담대 최대 한도표","").replace(" 아파트 취득세·생애최초·중개보수 총비용표","").replace(" 추가 건보료 계산표","").replace(" 세금 & IRP 연금 절세 비교표","")}</a>'
            for p in items
        )
        + "</div></div>"
        for gtitle, items in prog_groups
        if items
    )
    sitemap_urls.append(
        render_page(
            "kr/index.html",
            "한국 2026·2027 세무·건보·대출·부동산 계산기 모음 | UtilKey",
            f"2027년 최저임금 {k27['minHourly']:,}원, 국민연금 {k27['pensionEmpRate']*200:.1f}%, 장기요양 {k27['ltcOfNhis']*100:.2f}%, 피부양자 탈락, 스트레스 DSR 3단계, 직장인 부업 건보료, 3.3% 환급, 퇴직금 IRP 계산기.",
            f"""    <nav class="breadcrumb"><a href="/">UtilKey</a> / <span>한국 세무·건보·대출</span></nav>
    <div class="hub-banner">
      <div>
        <h1 class="page-title">한국 2026·2027 세무·건보·대출 계산기 ({len(KR_PAGES)}종)</h1>
        <p class="page-desc" style="margin-bottom:0;">직장인, N잡러, 프리랜서, 주택 매수·퇴사 예정자가 2026년과 2027년 공식 고시 기준으로 세금과 실수령액을 즉시 대조할 수 있습니다.</p>
      </div>
      <div class="hub-banner-art"><img src="/assets/img/cat-kr-finance.webp" alt="한국 세무·금융 계산기" width="180" height="180" /></div>
    </div>
    <div class="grid-2">{kr_cards}</div>
    <div class="section-head"><h2>2027 핵심 구간별 비교표 ({len(visible_prog)}편)</h2></div>
    {prog_html}""",
            active_nav="kr",
            lang="ko",
        )
    )

    # Category Hub: /en/ (Focused AI & SaaS FinOps Hub)
    en_cards = "".join(
        f'<a href="/{p["path"][:-5]}" class="card"><span class="tag {p["tag_cls"]}">{p["tag"]}</span><h3>{p["card_title"]}</h3><p>{p["card_desc"]}</p></a>'
        for p in EN_PAGES
    )
    en_guides = [g for g in GUIDE_PAGES if g.get("lang") == "en"]
    en_guide_cards = "".join(
        f'<a href="/{g["path"][:-5]}" class="card"><span class="tag {g["tag_cls"]}">{g["tag"]}</span><h3>{g["card_title"]}</h3><p>{g["card_desc"]}</p></a>'
        for g in en_guides
    )
    sitemap_urls.append(
        render_page(
            "en/index.html",
            "AI API & SaaS FinOps Calculators | UtilKey",
            "Free browser-side FinOps calculators for LLM API token costs (GPT-6.2, Claude 5.5, Gemini 4, DeepSeek V4.1) and 24-month SaaS MRR, churn ceiling, and LTV:CAC modeling.",
            f"""    <nav class="breadcrumb"><a href="/">Home</a> / <span>AI &amp; SaaS FinOps</span></nav>
    <div class="hub-banner">
      <div>
        <h1 class="page-title">AI API &amp; SaaS FinOps Calculators</h1>
        <p class="page-desc" style="margin-bottom:0;">Transparent, client-side inference budget and SaaS unit economics simulators for indie developers, CTOs, and founders. Zero login or server tracking.</p>
      </div>
      <div class="hub-banner-art"><img src="/assets/img/cat-en-ai.webp" alt="AI and SaaS FinOps Calculators" width="180" height="180" /></div>
    </div>
    <div class="grid-2">{en_cards}</div>
    <div class="section-head"><h2>FinOps Playbooks</h2></div>
    <div class="grid-2">{en_guide_cards}</div>""",
            active_nav="en",
            lang="en",
        )
    )

    # Category Hub: /guides/
    sitemap_urls.append(
        render_page(
            "guides/index.html",
            "실전 세무·건보·부동산·AI FinOps 심층 가이드 | UtilKey",
            "2027년 최저임금·국민연금·건보료 개정 해설, 직장인 부업 세금 실무, 퇴직금 IRP 절세 전략, 대환대출 손익분기, LLM API 비용 최적화 가이드.",
            f"""    <nav class="breadcrumb"><a href="/">홈</a> / <span>심층 가이드</span></nav>
    <h1 class="page-title">실전 심층 가이드 ({len(GUIDE_PAGES)}편)</h1>
    <p class="page-desc">계산기 숫자 뒤에 숨은 공식 법령 구조, 경계값 함정, 비용 최적화 전략을 1차 출처와 함께 정리한 오리지널 가이드입니다.</p>
    <div class="grid-2">{"".join(guide_cards_html)}</div>""",
            active_nav="guides",
            lang="ko",
        )
    )

    # Build individual KR pages
    kr_head = f'\n  <script src="/assets/rates.js?v={ASSET_VER}"></script>\n  <script src="/assets/kr-calc.js?v={ASSET_VER}"></script>\n  <script src="/assets/charts.js?v={ASSET_VER}"></script>'
    for p in KR_PAGES:
        url = BASE_URL + "/" + p["path"][:-5]
        body_with_slots = (
            p["body"]
            + render_ad_slot("result_top")
            + render_ad_slot("mid")
            + render_affiliate_box(_kr_affiliate_key(p["path"]))
            + f'\n    <article class="article">{p["article"]}\n      <h3>자주 묻는 질문 (FAQ)</h3>\n      {build_faq_html(p["faqs"])}\n    </article>'
            + render_ad_slot("bottom")
            + build_related_html(KR_PAGES, p["path"], "함께 쓰면 좋은 한국 세무·금융 계산기")
        )
        sitemap_urls.append(
            render_page(
                p["path"],
                p["title"],
                p["desc"],
                body_with_slots,
                active_nav="kr",
                lang="ko",
                extra_head=kr_head,
                extra_scripts=p["script"],
                json_ld=tool_graph_schema(p["card_title"], p["desc"], url, "FinanceApplication", "한국 세무·급여", "/kr/", p["faqs"]),
            )
        )

    # Build individual EN FinOps pages
    en_head = f'\n  <script src="/assets/rates.js?v={ASSET_VER}"></script>\n  <script src="/assets/en-calc.js?v={ASSET_VER}"></script>\n  <script src="/assets/charts.js?v={ASSET_VER}"></script>'
    for p in EN_PAGES:
        url = BASE_URL + "/" + p["path"][:-5]
        body_with_slots = (
            p["body"]
            + render_ad_slot("result_top")
            + render_ad_slot("mid")
            + render_affiliate_box(p.get("affiliate_key"))
            + f'\n    <article class="article">{p["article"]}\n      <h3>Frequently Asked Questions</h3>\n      {build_faq_html(p["faqs"])}\n    </article>'
            + render_ad_slot("bottom")
            + build_related_html(EN_PAGES, p["path"], "Related FinOps Calculators")
        )
        sitemap_urls.append(
            render_page(
                p["path"],
                p["title"],
                p["desc"],
                body_with_slots,
                active_nav="en",
                lang="en",
                extra_head=en_head,
                extra_scripts=p["script"],
                json_ld=tool_graph_schema(p["card_title"], p["desc"], url, "FinanceApplication", "AI & SaaS FinOps", "/en/", p["faqs"]),
            )
        )

    # Build 32 Programmatic KR Pages (Step A: 6 flagship indexed, 26 noindex,follow; Step B: all 32 indexed)
    for p in PROGRAMMATIC_PAGES:
        url = BASE_URL + "/" + p["path"][:-5]
        is_indexed = PSEO_FULL_INDEX or bool(p.get("flagship"))
        robots_val = None if is_indexed else "noindex, follow"
        faq_block = f'\n    <article class="article"><h3>자주 묻는 질문 (FAQ)</h3>{build_faq_html(p["faqs"])}</article>' if p.get("faqs") else ""
        body_with_slots = (
            p["body"]
            + render_ad_slot("mid")
            + render_affiliate_box(p.get("affiliate_key"))
            + faq_block
            + render_ad_slot("bottom")
        )
        sitemap_urls.append(
            render_page(
                p["path"],
                p["title"],
                p["desc"],
                body_with_slots,
                active_nav="kr",
                lang="ko",
                robots=robots_val,
                json_ld=tool_graph_schema(p["card_title"], p["desc"], url, "FinanceApplication", "한국 세무·급여", "/kr/", p["faqs"]),
            )
        )

    # Build 8 Pillar Guides
    for g in GUIDE_PAGES:
        g_body = g["body"] + render_ad_slot("mid") + render_affiliate_box(g.get("affiliate_key")) + render_ad_slot("bottom")
        sitemap_urls.append(
            render_page(
                g["path"],
                g["title"],
                g["desc"],
                g_body,
                active_nav="guides",
                lang=g.get("lang", "ko"),
                json_ld={
                    "@context": "https://schema.org",
                    "@type": "Article",
                    "headline": g["card_title"],
                    "description": g["desc"],
                    "datePublished": g["published"],
                    "dateModified": TODAY,
                    "author": {"@type": "Organization", "name": "UtilKey Editorial"},
                },
            )
        )

    # Trust / Legal pages (About, Privacy, Terms, Contact, 404 — zero ad slots)
    about_body = f"""    <nav class="breadcrumb"><a href="/">홈</a> / <span>소개 및 데이터 출처</span></nav>
    <article class="article" style="margin-top:0;">
      <h1 class="page-title">UtilKey (utilkey.com) 소개 및 데이터 검증 원칙</h1>
      <p>UtilKey는 직장인, N잡러, 프리랜서, 1인 사업자 및 소프트웨어 엔지니어가 반복적으로 마주하는 <strong>한국 세무·건보·대출 의사결정</strong>과 <strong>AI·SaaS FinOps 비용 추정</strong>을 로그인 없이 100% 브라우저 로컬 연산으로 검증할 수 있도록 만든 전문 시뮬레이터 허브입니다.</p>
      <h2>1. 단일 기준 데이터(SSOT) 및 현행 적용 요율 (검증일: {TODAY})</h2>
      <p>UtilKey의 모든 계산기와 비교표는 단일 JSON 기준 파일(<code>data/rates.json</code>)에서 자동 동기화되어 페이지 간 수치 불일치를 원천 차단합니다.</p>
      <div class="table-wrap">
        <table>
          <thead><tr><th>기준 항목</th><th>2026년 적용치</th><th>2027년 적용치</th><th>법령·공식 1차 출처</th></tr></thead>
          <tbody>
            <tr><td>최저시급 (주휴 포함 월 209h)</td><td>{k26['minHourly']:,}원</td><td><strong>{k27['minHourly']:,}원</strong></td><td><a href="https://www.moel.go.kr" target="_blank" rel="noopener noreferrer" style="color:#0052FF;text-decoration:underline;">고용노동부 최저임금 고시</a> · <a href="https://www.law.go.kr/법령/근로기준법" target="_blank" rel="noopener noreferrer" style="color:#0052FF;text-decoration:underline;">근로기준법</a></td></tr>
            <tr><td>국민연금 보험료율 및 상·하한</td><td>{k26['pensionEmpRate']*200:.1f}% (근로자 {k26['pensionEmpRate']*100:.2f}%)</td><td><strong>{k27['pensionEmpRate']*200:.1f}% (근로자 {k27['pensionEmpRate']*100:.1f}%)</strong><br/>상한 {k27['pensionCap']:,}원 ({RATES['meta']['krPensionCapPeriod']})</td><td><a href="https://www.nps.or.kr" target="_blank" rel="noopener noreferrer" style="color:#0052FF;text-decoration:underline;">국민연금공단</a> · <a href="https://www.law.go.kr/법령/국민연금법" target="_blank" rel="noopener noreferrer" style="color:#0052FF;text-decoration:underline;">국민연금법</a></td></tr>
            <tr><td>건강보험료율 · 장기요양보험료율</td><td>건보 {k26['nhisRate']*100:.2f}% · 요양 {k26['ltcOfNhis']*100:.2f}%</td><td><strong>건보 {k27['nhisRate']*100:.2f}% 동결 · 요양 {k27['ltcOfNhis']*100:.2f}%</strong></td><td><a href="https://www.nhis.or.kr" target="_blank" rel="noopener noreferrer" style="color:#0052FF;text-decoration:underline;">국민건강보험공단</a> · <a href="https://www.law.go.kr/법령/국민건강보험법" target="_blank" rel="noopener noreferrer" style="color:#0052FF;text-decoration:underline;">국민건강보험법</a></td></tr>
            <tr><td>근로·종합·퇴직소득세 및 취득세</td><td colspan="2">현행 누진세율(6~45%), 퇴직소득 근속연수공제, 지방세법 6~9억 사선구간·생애최초 200만 감면</td><td><a href="https://www.nts.go.kr" target="_blank" rel="noopener noreferrer" style="color:#0052FF;text-decoration:underline;">국세청</a> · <a href="https://www.law.go.kr/법령/소득세법" target="_blank" rel="noopener noreferrer" style="color:#0052FF;text-decoration:underline;">소득세법</a> · <a href="https://www.law.go.kr/법령/지방세법" target="_blank" rel="noopener noreferrer" style="color:#0052FF;text-decoration:underline;">지방세법</a></td></tr>
            <tr><td>스트레스 DSR 3단계 가산금리</td><td colspan="2">수도권 1.50% (규제강화 3.00%) · 비수도권 0.75% (변동 100% / 혼합 80% / 주기 40%)</td><td><a href="https://www.fsc.go.kr" target="_blank" rel="noopener noreferrer" style="color:#0052FF;text-decoration:underline;">금융위원회 공식 발표</a></td></tr>
            <tr><td>글로벌 LLM API 단가 ({RATES['meta']['llmPricingDate']})</td><td colspan="2">OpenAI, Anthropic, Google Gemini, DeepSeek 공개 API 단가표 및 2027-01-01 변동 반영</td><td><a href="https://openai.com/api/pricing/" target="_blank" rel="noopener noreferrer" style="color:#0052FF;text-decoration:underline;">OpenAI</a> · <a href="https://www.anthropic.com/pricing" target="_blank" rel="noopener noreferrer" style="color:#0052FF;text-decoration:underline;">Anthropic</a> · <a href="https://ai.google.dev/gemini-api/docs/pricing" target="_blank" rel="noopener noreferrer" style="color:#0052FF;text-decoration:underline;">Google</a> · <a href="https://api-docs.deepseek.com/quick_start/pricing" target="_blank" rel="noopener noreferrer" style="color:#0052FF;text-decoration:underline;">DeepSeek</a></td></tr>
          </tbody>
        </table>
      </div>
      <h2>2. 운영·프라이버시 및 면책 원칙</h2>
      <ul>
        <li><strong>100% 클라이언트 로컬 연산:</strong> 입력하신 급여·부채·소득·API 사용량 데이터는 외부 서버로 전송되거나 저장되지 않으며, 브라우저 메모리 내에서만 계산됩니다.</li>
        <li><strong>정기 요율 감사:</strong> 세법·사회보험 고시 및 주요 AI 공급사 가격표를 주기적으로 대조해 <code>data/rates.json</code>을 업데이트하고 자동 회귀 테스트로 검증합니다.</li>
        <li><strong>법적 면책 고지:</strong> UtilKey의 모든 계산 결과와 가이드는 일반적인 정보 제공 및 사전 시뮬레이션 목적이며, 공인 세무사·회계사·노무사의 공식 법률·세무 자문이 아니며 실제 고지 금액과 차이가 있을 수 있습니다. 최종 신고와 계약은 반드시 관할 기관(국세청 홈택스, 국민건강보험공단, 금융기관) 및 전문가와 최종 확인하시기 바랍니다.</li>
      </ul>
      <h2>3. 오류 제보 및 문의</h2>
      <p>법령 개정 제보나 계산식 오류 신고는 <a href="/contact" style="color:#0052FF;text-decoration:underline;">문의하기 페이지</a>를 통해 접수하실 수 있습니다.</p>
    </article>"""

    sitemap_urls.append(
        render_page(
            "about.html",
            "소개 및 공식 데이터 출처 (About UtilKey) | UtilKey",
            "UtilKey 서비스 철학, 2026·2027 공식 법령·AI 가격 1차 출처 표, 100% 브라우저 로컬 연산 및 면책 원칙 안내.",
            about_body,
            active_nav="about",
            lang="ko",
        )
    )

    sitemap_urls.append(
        render_page(
            "privacy.html",
            "개인정보처리방침 (Privacy Policy) | UtilKey",
            "UtilKey 개인정보처리방침, 로컬 브라우저 연산 안내 및 Google AdSense 쿠키·맞춤형 광고 정책 고지.",
            """    <nav class="breadcrumb"><a href="/">홈</a> / <span>개인정보처리방침</span></nav>
    <article class="article" style="margin-top:0;">
      <h1 class="page-title">개인정보처리방침 (Privacy Policy)</h1>
      <p>시행일자: 2026년 12월 15일</p>
      <h2>1. 개인정보 비수집 및 로컬 연산 원칙</h2>
      <p>UtilKey(utilkey.com)는 별도의 회원가입 절차를 운영하지 않으며, 사용자가 계산기에 입력한 급여·소득·세액·API 사용량 수치를 외부 서버로 전송하거나 저장하지 않습니다. 모든 연산은 이용자 기기의 브라우저 메모리 내에서만 일시적으로 수행되며 페이지를 닫으면 즉시 소멸됩니다.</p>
      <h2>2. Google AdSense 및 제3자 광고 쿠키 안내</h2>
      <p>본 사이트는 무료 서비스 유지를 위해 Google AdSense 광고를 게재할 수 있습니다. Google을 포함한 제3자 광고 공급업체는 쿠키(Cookie)를 사용하여 이용자의 본 사이트 또는 타 웹사이트 이전 방문 기록을 기반으로 맞춤형 광고를 제공할 수 있습니다.</p>
      <ul>
        <li>이용자는 <a href="https://adssettings.google.com" target="_blank" rel="noopener noreferrer" style="color:#0052FF;text-decoration:underline;">Google 광고 설정</a>에서 맞춤형 광고를 언제든지 해제할 수 있습니다.</li>
        <li>또는 <a href="https://www.aboutads.info/choices/" target="_blank" rel="noopener noreferrer" style="color:#0052FF;text-decoration:underline;">aboutads.info</a>를 통해 제3자 공급업체의 맞춤형 광고 쿠키 사용을 거부할 수 있습니다.</li>
      </ul>
      <h2>3. 접속 로그 및 보안</h2>
      <p>본 사이트는 정적 웹 호스팅 및 CDN(Cloudflare Pages)을 통해 제공되며, 보안 및 트래픽 안정화 목적의 비식별 접속 메타데이터가 호스팅 제공자 정책에 따라 처리될 수 있습니다.</p>
      <h2>4. 개인정보 보호 문의</h2>
      <p>개인정보처리방침과 관련한 문의는 <a href="/contact" style="color:#0052FF;text-decoration:underline;">문의하기</a> 페이지를 통해 접수해 주시기 바랍니다.</p>
    </article>""",
            active_nav="about",
            lang="ko",
        )
    )

    sitemap_urls.append(
        render_page(
            "terms.html",
            "이용약관 및 면책 조항 (Terms & Disclaimer) | UtilKey",
            "UtilKey 서비스 이용약관 및 세무·노무·재무 계산 결과에 대한 법적 면책 고지.",
            """    <nav class="breadcrumb"><a href="/">홈</a> / <span>이용약관 및 면책</span></nav>
    <article class="article" style="margin-top:0;">
      <h1 class="page-title">이용약관 및 면책 조항 (Terms &amp; Disclaimer)</h1>
      <h2>1. 정보 제공 목적 및 세무·법률 면책</h2>
      <p>UtilKey가 제공하는 모든 세금·건보료·급여·실업급여·부동산·AI API 비용·SaaS 지표 계산기와 가이드 문서는 일반적인 정보 제공 및 사전 추정을 목적으로 합니다. 개별 납세자의 특수 공제 항목, 감면 요건, 가산세, 환율 및 법령·가격 개정에 따라 실제 고지 금액 또는 청구 금액과 차이가 발생할 수 있습니다.</p>
      <p>본 사이트의 계산 결과는 공인 세무사·회계사·노무사의 공식 법률·세무 자문이 아니며, 최종 신고 및 계약 의사결정은 반드시 국세청 홈택스, 국민건강보험공단, 고용24, 각 플랫폼 공식 요금표 또는 전문가와 확인하시기 바랍니다.</p>
      <h2>2. 저작권 및 허용 범위</h2>
      <p>본 사이트의 UI, 계산기 코드, 고유 가이드 텍스트의 무단 복제·자동 스크래핑을 금지합니다. 다만 개인·블로그·커뮤니티에서의 링크 공유는 자유롭게 허용됩니다.</p>
    </article>""",
            active_nav="about",
            lang="ko",
        )
    )

    sitemap_urls.append(
        render_page(
            "contact.html",
            "문의하기 및 오류 제보 (Contact) | UtilKey",
            "UtilKey 법령 업데이트 제보, 계산기 버그 신고 및 신규 도구 제안을 웹 폼으로 접수하세요.",
            """    <nav class="breadcrumb"><a href="/">UtilKey</a> / <span>문의하기</span></nav>
    <div class="panel" style="max-width:680px;">
      <h1 class="page-title">문의하기 및 오류 제보</h1>
      <p class="page-desc" style="margin-bottom:20px;">법령·요율 변경 제보, 계산기 오류 신고, 신규 도구 제안을 아래 양식으로 남겨주시면 담당 메일로 안전하게 전달됩니다.</p>
      <div id="uk-contact-sent" class="callout callout-emerald hidden" style="margin-bottom:18px;">
        <strong>문의가 정상적으로 접수되었습니다.</strong> 확인 후 입력하신 이메일로 순차 회신드리겠습니다.
      </div>
      <div id="uk-contact-err" class="callout callout-amber hidden" style="margin-bottom:18px;">
        <strong>전송 중 일시적인 오류가 발생했습니다.</strong> 잠시 후 다시 시도해 주세요.
      </div>
      <form id="uk-contact-form" action="https://api.web3forms.com/submit" method="POST">
        <input type="hidden" name="access_key" value="13b8048b-4ff2-405b-ab30-a342e16c2cdc" />
        <input type="hidden" name="subject" value="[UtilKey 문의] 새 메시지가 도착했습니다" />
        <input type="hidden" name="from_name" value="UtilKey Contact Form" />
        <input type="checkbox" name="botcheck" style="display:none" tabindex="-1" autocomplete="off" />
        <div class="field-row" style="margin-bottom:16px;">
          <div>
            <label for="ct-type" style="display:block;font-size:12.5px;font-weight:600;margin-bottom:6px;color:#374151;">문의 유형</label>
            <select id="ct-type" name="category">
              <option value="법령·요율 업데이트 제보">법령·요율 업데이트 제보</option>
              <option value="계산기 오류·버그 신고">계산기 오류·버그 신고</option>
              <option value="신규 도구 제안">신규 도구 제안</option>
              <option value="기타 문의">기타 문의</option>
            </select>
          </div>
          <div>
            <label for="ct-email" style="display:block;font-size:12.5px;font-weight:600;margin-bottom:6px;color:#374151;">회신받을 이메일</label>
            <input id="ct-email" name="email" type="email" required placeholder="you@example.com" />
          </div>
        </div>
        <div class="field">
          <label for="ct-page" style="display:block;font-size:12.5px;font-weight:600;margin-bottom:6px;color:#374151;">관련 페이지 주소 (선택)</label>
          <input id="ct-page" name="page_url" type="text" placeholder="예: https://utilkey.com/kr/minimum-wage" />
        </div>
        <div class="field">
          <label for="ct-msg" style="display:block;font-size:12.5px;font-weight:600;margin-bottom:6px;color:#374151;">문의 내용</label>
          <textarea id="ct-msg" name="message" rows="5" required placeholder="오류 상황, 제안 내용 또는 문의 사항을 자유롭게 적어주세요." style="width:100%;padding:10px 12px;border-radius:8px;border:1px solid #D1D5DB;font-family:inherit;font-size:14px;resize:vertical;"></textarea>
        </div>
        <div style="display:flex;align-items:center;justify-content:space-between;flex-wrap:wrap;gap:12px;margin-top:8px;">
          <span style="font-size:12px;color:#6B7280;">회신 이메일은 답변 발송 목적 외에 보관·활용되지 않습니다.</span>
          <button type="submit" id="ct-submit" class="btn btn-primary">문의 보내기</button>
        </div>
      </form>
    </div>""",
            active_nav="about",
            lang="ko",
            extra_scripts="""  <script>
    (function(){
      var form = document.getElementById('uk-contact-form');
      var okBox = document.getElementById('uk-contact-sent');
      var errBox = document.getElementById('uk-contact-err');
      var btn = document.getElementById('ct-submit');
      if (!form) return;
      form.addEventListener('submit', async function(e){
        e.preventDefault();
        okBox.classList.add('hidden');
        errBox.classList.add('hidden');
        btn.disabled = true;
        btn.textContent = '전송 중...';
        try {
          var fd = new FormData(form);
          var res = await fetch('https://api.web3forms.com/submit', { method: 'POST', body: fd });
          var data = await res.json();
          if (res.ok && data && data.success) {
            okBox.classList.remove('hidden');
            form.reset();
          } else {
            errBox.classList.remove('hidden');
          }
        } catch (err) {
          errBox.classList.remove('hidden');
        } finally {
          btn.disabled = false;
          btn.textContent = '문의 보내기';
        }
      });
    })();
  </script>""",
        )
    )

    render_page(
        "404.html",
        "페이지를 찾을 수 없습니다 (404) | UtilKey",
        "요청하신 페이지를 찾을 수 없습니다.",
        """    <div class="panel" style="max-width:560px;margin:40px auto;text-align:center;padding:42px 24px;">
      <span class="tag tag-blue">404 NOT FOUND</span>
      <h1 class="page-title" style="margin-top:12px;">요청하신 페이지를 찾을 수 없습니다</h1>
      <p style="font-size:14px;color:#475569;margin-bottom:22px;">주소가 변경되었거나 종료된 경로입니다. 아래 버튼으로 UtilKey 메인 허브로 이동해 주세요.</p>
      <a href="/" class="btn btn-dark">UtilKey 홈으로 이동</a>
    </div>""",
        active_nav="",
        lang="ko",
        robots="noindex",
    )

    # Write clean dist/sitemap.xml (indexable URLs only)
    urls = [u for u in sitemap_urls if u]
    sm_lines = ['<?xml version="1.0" encoding="UTF-8"?>', '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
    for u in urls:
        sm_lines.append(f"  <url><loc>{u}</loc><lastmod>{TODAY}</lastmod></url>")
    sm_lines.append("</urlset>\n")
    with open(os.path.join(DIST, "sitemap.xml"), "w", encoding="utf-8") as f:
        f.write("\n".join(sm_lines))

    # Write GEO dist/llms.txt (synced from data/rates.json)
    llms_lines = [
        "# UtilKey (https://utilkey.com)",
        "",
        "> Free, 100% browser-side Korean 2026–2027 tax/health-insurance/loan calculators and global AI/SaaS FinOps simulators. Zero server uploads.",
        "",
        f"## Verified 2026–2027 Korean Statutory Reference Data (Updated {TODAY})",
        f"- Minimum Hourly Wage: 2026 = {k26['minHourly']:,} KRW -> 2027 = {k27['minHourly']:,} KRW (209h = {round(k27['minHourly']*209):,} KRW/mo)",
        f"- National Health Insurance (NHIS): {k27['nhisRate']*100:.2f}% (employee share {k27['nhisEmpRate']*100:.3f}%) frozen for 2027; Extra non-wage income threshold 20M KRW/yr",
        f"- Long-Term Care (LTC) Insurance: 2026 = {k26['ltcOfNhis']*100:.2f}% of NHIS -> 2027 = {k27['ltcOfNhis']*100:.2f}% of NHIS",
        f"- National Pension: 2026 = {k26['pensionEmpRate']*200:.1f}% (employee {k26['pensionEmpRate']*100:.2f}%) -> 2027 = {k27['pensionEmpRate']*200:.1f}% (employee {k27['pensionEmpRate']*100:.1f}%); cap {k27['pensionCap']:,} KRW ({RATES['meta']['krPensionCapPeriod']})",
        f"- Unemployment Benefit Daily Floor (8h): 2026 = {k26['unempDailyMin8h']:,} KRW -> 2027 = {k27['unempDailyMin8h']:,} KRW",
        "",
        "## Korean Tax, Health Insurance & Loan Calculators (/kr/)",
    ]
    for p in KR_PAGES:
        llms_lines.append(f'- [{p["card_title"]}]({BASE_URL}/{p["path"][:-5]}): {p["card_desc"]}')
    llms_lines += ["", "## Global AI & SaaS FinOps Calculators (/en/)"]
    for p in EN_PAGES:
        llms_lines.append(f'- [{p["card_title"]}]({BASE_URL}/{p["path"][:-5]}): {p["card_desc"]}')
    llms_lines += ["", "## Deep Guides & Methodology (/guides/)"]
    for g in GUIDE_PAGES:
        llms_lines.append(f'- [{g["card_title"]}]({BASE_URL}/{g["path"][:-5]}): {g["card_desc"]}')
    with open(os.path.join(DIST, "llms.txt"), "w", encoding="utf-8") as f:
        f.write("\n".join(llms_lines) + "\n")

    # Write RSS 2.0 feed (dist/rss.xml) for Naver Search Advisor & syndication
    def xml_esc(s):
        return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")

    rss_items = []
    for p in KR_PAGES + EN_PAGES + GUIDE_PAGES:
        link = f'{BASE_URL}/{p["path"][:-5]}'
        rss_items.append(
            f"    <item>\n      <title>{xml_esc(p['card_title'])}</title>\n      <link>{link}</link>\n      <guid>{link}</guid>\n      <description>{xml_esc(p['card_desc'])}</description>\n      <pubDate>Wed, 16 Dec 2026 09:00:00 +0900</pubDate>\n    </item>"
        )
    rss_xml = (
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        '<rss version="2.0">\n  <channel>\n'
        '    <title>UtilKey — Korean Tax, Finance &amp; AI FinOps Calculators</title>\n'
        f'    <link>{BASE_URL}/</link>\n'
        '    <description>2026–2027 Korean tax/health-insurance/loan calculators and global AI/SaaS FinOps simulators.</description>\n'
        '    <lastBuildDate>Wed, 16 Dec 2026 09:00:00 +0900</lastBuildDate>\n'
        + "\n".join(rss_items)
        + "\n  </channel>\n</rss>\n"
    )
    with open(os.path.join(DIST, "rss.xml"), "w", encoding="utf-8") as f:
        f.write(rss_xml)

    mode = "Step B (Full)" if (PSEO_FULL_INDEX and ADSENSE_ENABLED and AFFILIATES_ENABLED) else "Step A (Clean Review)"
    print(f"Built {len(urls)} indexed pages into dist/ [{mode}] + assets/rates.js + 404.html + sitemap.xml + llms.txt + rss.xml")


if __name__ == "__main__":
    main()
