#!/usr/bin/env python3
"""UtilKey Static Site Generator — Clean Cloudflare Pages URLs, Zero External CSS Runtime."""
import json
import os
from datetime import date

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BASE_URL = "https://utilkey.com"
ADSENSE_ID = "ca-pub-2578674255294079"
TODAY = "2026-12-15"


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
    noindex=False,
):
    # Clean canonical URL for Cloudflare Pages Pretty URLs
    if rel_path == "index.html":
        clean_path = "/"
    elif rel_path.endswith("/index.html"):
        clean_path = "/" + rel_path[: -len("index.html")]
    elif rel_path.endswith(".html"):
        clean_path = "/" + rel_path[: -len(".html")]
    else:
        clean_path = "/" + rel_path
    canonical = BASE_URL + clean_path

    # Context-aware vertical navigation (each vertical feels like a dedicated specialist site;
    # root hub '/' and footer connect all suites for unified SEO authority)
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
        brand_sub = "AI, SaaS &amp; Personal Finance Calculators"
        brand_href = "/en/"
        nav_items = [
            ("en_hub", "/en/", "All Calculators"),
            ("en_ai", "/en/ai-api-cost-calculator", "AI API Cost"),
            ("en_saas", "/en/saas-mrr-churn-calculator", "SaaS MRR"),
            ("en_mtg", "/en/us-mortgage-extra-payment", "US Mortgage"),
            ("en_fire", "/en/compound-interest-fire", "FIRE &amp; Compound"),
            ("en_fl", "/en/freelance-rate-calculator", "Freelance Rate"),
        ]
    elif active_nav == "tools":
        brand_sub = "100% 로컬 프라이버시 파일·문서 도구"
        brand_href = "/tools/"
        nav_items = [
            ("t_hub", "/tools/", "전체 도구"),
            ("t_id", "/tools/id-photo-cropper", "여권·증명사진"),
            ("t_cmp", "/tools/image-compressor", "용량 압축"),
            ("t_blur", "/tools/privacy-blur", "모자이크"),
            ("t_pdf", "/tools/pdf-merger-splitter", "PDF 합치기"),
            ("t_inv", "/tools/invoice-generator", "견적서·QR"),
        ]
    elif active_nav == "game":
        brand_sub = "게임 확률·천장·강화 시뮬레이터"
        brand_href = "/game/"
        nav_items = [
            ("g_hub", "/game/", "게임 도구 홈"),
            ("g_gacha", "/game/gacha-pity-calculator", "가챠 천장 계산기"),
            ("g_enh", "/game/enhancement-probability", "RPG 강화 확률"),
            ("g_guide", "/guides/gacha-pity-math-explained", "확률 원리 가이드"),
            ("home", "/", "UtilKey 전체"),
        ]
    else:
        brand_sub = "Free Finance, AI &amp; Privacy Web Tools" if lang == "en" else "세무·건보·대출·로컬 프라이버시 웹 도구"
        brand_href = "/"
        nav_items = [
            ("home", "/", "Home" if lang == "en" else "홈"),
            ("kr", "/kr/", "KR Finance" if lang == "en" else "세무·건보·대출"),
            ("tools", "/tools/", "Privacy Tools" if lang == "en" else "로컬 프라이버시 도구"),
            ("en", "/en/ai-api-cost-calculator", "AI API Cost" if lang == "en" else "AI API 비용"),
            ("guides", "/guides/", "Guides" if lang == "en" else "심층 가이드"),
        ]

    desktop_links = "\n        ".join(
        f'<a href="{href}" class="nav-link{" active" if (href == clean_path or key == active_nav) else ""}">{label}</a>'
        for key, href, label in nav_items
    )
    mobile_links = "\n      ".join(
        f'<a href="{href}" class="{"active" if (href == clean_path or key == active_nav) else ""}">{label}</a>'
        for key, href, label in nav_items
    )

    footer_links_html = (
        '<a href="/">All Suites</a><a href="/en/">AI &amp; Finance</a><a href="/tools/">Privacy Tools</a>'
        '<a href="/about">About</a><a href="/privacy">Privacy</a><a href="/terms">Terms</a><a href="/contact">Contact</a>'
        if lang == "en"
        else '<a href="/">전체 허브</a><a href="/kr/">세무·건보·대출</a><a href="/tools/">로컬 프라이버시 도구</a><a href="/en/">Global AI</a>'
        '<a href="/guides/">가이드</a><a href="/about">소개</a><a href="/privacy">개인정보처리방침</a><a href="/terms">이용약관</a><a href="/contact">문의</a>'
    )

    ld_tag = ""
    if json_ld:
        ld_tag = f'\n  <script type="application/ld+json">{json.dumps(json_ld, ensure_ascii=False)}</script>'

    robots_tag = '\n  <meta name="robots" content="noindex" />' if noindex else ""

    footer_tagline = (
        "100% browser-side calculators & privacy tools. No personal data or files leave your device."
        if lang == "en"
        else "모든 계산기와 파일 도구는 100% 브라우저 내부에서 동작하며, 입력값과 파일은 외부 서버로 전송되지 않습니다."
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
  <meta name="msvalidate.01" content="6E91FA5B8F0F58510BE515BB56BBCAB8" />
  <link rel="preconnect" href="https://cdn.jsdelivr.net" crossorigin />
  <link rel="stylesheet" href="https://cdn.jsdelivr.net/gh/orioncactus/pretendard@v1.3.9/dist/web/variable/pretendardvariable-dynamic-subset.min.css" />
  <link rel="icon" type="image/svg+xml" href="/assets/favicon.svg" />
  <link rel="alternate" type="application/rss+xml" title="UtilKey Feed" href="{BASE_URL}/rss.xml" />
  <link rel="canonical" href="{canonical}" />
  <link rel="stylesheet" href="/assets/ui.css?v=20261215f" />
  <script async src="https://pagead2.googlesyndication.com/pagead/js/adsbygoogle.js?client={ADSENSE_ID}" crossorigin="anonymous"></script>
  <script src="/assets/site.js?v=20261215f"></script>{extra_head}{ld_tag}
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
    out_path = os.path.join(ROOT, rel_path)
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(html)
    return None if noindex else canonical


def build_faq_html(faqs):
    items = []
    for idx, (q, a) in enumerate(faqs):
        op = " open" if idx == 0 else ""
        items.append(f'<details{op}><summary>Q. {q}</summary><p>{a}</p></details>')
    return '<div class="faq-list">\n' + "\n".join(items) + "\n</div>"


def tool_graph_schema(name, desc, url, category, hub_name, hub_url, faqs):
    return {
        "@context": "https://schema.org",
        "@graph": [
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
            {
                "@type": "FAQPage",
                "mainEntity": [
                    {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}}
                    for q, a in faqs
                ],
            },
        ],
    }


def faq_schema(faqs):
    return {
        "@context": "https://schema.org",
        "@type": "FAQPage",
        "mainEntity": [
            {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}}
            for q, a in faqs
        ],
    }


def build_related_html(pages, current_path, title_text="함께 쓰면 좋은 도구"):
    others = [p for p in pages if p["path"] != current_path][:3]
    if not others:
        return ""
    cards = "".join(
        f'<a href="/{p["path"][:-5]}" class="card" style="padding:16px;">'
        f'<span class="tag {p["tag_cls"]}">{p["tag"]}</span>'
        f'<h3 style="font-size:14.5px;margin:8px 0 4px;">{p["card_title"]}</h3>'
        f'<p style="font-size:12.5px;">{p["card_desc"]}</p></a>'
        for p in others
    )
    return f'\n    <div class="section-head"><h2>{title_text}</h2></div>\n    <div class="grid-3">{cards}</div>'


def main():
    from content_kr import KR_PAGES
    from content_en import EN_PAGES
    from content_tools import TOOL_PAGES
    from content_game import GAME_PAGES
    from content_guides import GUIDE_PAGES
    from content_programmatic import PROGRAMMATIC_PAGES

    sitemap_urls = []

    # Build Home Page (Silo-focused: KR Finance + Local Privacy + Global AI; /game/ kept live at URL but isolated from YMYL home)
    home_cards_html = []
    all_tool_cards = []
    for p in KR_PAGES:
        all_tool_cards.append(("kr", p["tag"], p["tag_cls"], "/" + p["path"][:-5], p["card_title"], p["card_desc"]))
    for p in TOOL_PAGES:
        all_tool_cards.append(("tools", p["tag"], p["tag_cls"], "/" + p["path"][:-5], p["card_title"], p["card_desc"]))
    for p in EN_PAGES:
        all_tool_cards.append(("en", p["tag"], p["tag_cls"], "/" + p["path"][:-5], p["card_title"], p["card_desc"]))

    for cat, tag, tag_cls, href, ctitle, cdesc in all_tool_cards:
        home_cards_html.append(
            f'<a href="{href}" class="card" data-category="{cat}">'
            f'<span class="tag {tag_cls}">{tag}</span>'
            f'<h3>{ctitle}</h3><p>{cdesc}</p></a>'
        )

    guide_cards_html = [
        f'<a href="/{g["path"][:-5]}" class="card">'
        f'<span class="tag {g["tag_cls"]}">{g["tag"]}</span>'
        f'<h3>{g["card_title"]}</h3><p>{g["card_desc"]}</p></a>'
        for g in GUIDE_PAGES
    ]

    home_body = f"""    <section class="hero">
      <div>
        <div class="hero-eyebrow"><span class="hero-dot"></span>2026–2027 공식 법령 기준 · 100% 브라우저 로컬 연산</div>
        <h1>세금·건보·대출 의사결정부터<br/>신분증 안전 제출까지 한 번에</h1>
        <p>피부양자 탈락·스트레스 DSR 3단계·대환대출·퇴직금 IRP·3.3% 환급 계산기와 서버 전송 0% 신분증 모자이크·워터마크 도구를 로그인 없이 바로 쓰세요.</p>
        <div class="hero-search">
          <svg class="hero-search-icon" width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><circle cx="11" cy="11" r="8"/><path d="m21 21-4.3-4.3"/></svg>
          <input type="text" id="uk-tool-search" placeholder="도구 검색 (피부양자, DSR, 건보료, 대환대출, 프리랜서, 모자이크, AI API...)" aria-label="도구 검색" />
          <span class="hero-kbd">⌘K</span>
        </div>
      </div>
      <div class="hero-visual">
        <img src="/assets/img/hero-og.webp" alt="UtilKey 정밀 금융·AI·로컬 프라이버시 워크벤치" width="640" height="400" loading="eager" />
      </div>
    </section>

    <div class="suites-grid-3">
      <a href="/kr/" class="suite-card">
        <div class="suite-thumb"><img src="/assets/img/cat-kr-finance.webp" alt="한국 세무·건보·대출·부동산 계산기" width="320" height="200" loading="lazy" /></div>
        <div class="suite-body">
          <span class="suite-kicker">KR FINANCE · {len(KR_PAGES)} TOOLS</span>
          <h3>한국 세무·건보·대출</h3>
          <p>피부양자 탈락, 스트레스 DSR, 지역건보 vs 임의계속, 대환대출, 3.3% 환급, 퇴직금 IRP</p>
        </div>
      </a>
      <a href="/tools/" class="suite-card">
        <div class="suite-thumb"><img src="/assets/img/cat-tools.webp" alt="100% 로컬 프라이버시 파일 도구" width="320" height="200" loading="lazy" /></div>
        <div class="suite-body">
          <span class="suite-kicker">PRIVACY LOCAL · {len(TOOL_PAGES)} TOOLS</span>
          <h3>로컬 프라이버시 도구</h3>
          <p>신분증 모자이크+제출용 워터마크, 여권사진, 목표 용량 압축, PDF 합치기, 견적서</p>
        </div>
      </a>
      <a href="/en/" class="suite-card">
        <div class="suite-thumb"><img src="/assets/img/cat-en-ai.webp" alt="Global AI API and SaaS Calculators" width="320" height="200" loading="lazy" /></div>
        <div class="suite-body">
          <span class="suite-kicker">GLOBAL AI &amp; DEV · {len(EN_PAGES)} TOOLS</span>
          <h3>Global AI &amp; Finance</h3>
          <p>LLM API Token Cost, SaaS MRR &amp; Churn, US Mortgage Extra Payment, FIRE Compound</p>
        </div>
      </a>
    </div>

    <div class="section-head" style="margin-top:16px;">
      <h2>전체 도구 디렉토리</h2>
    </div>
    <div class="filter-bar" role="tablist" aria-label="카테고리 필터">
      <button type="button" class="filter-btn active" data-filter="all">전체 ({len(all_tool_cards)})</button>
      <button type="button" class="filter-btn" data-filter="kr">한국 세무·건보·대출 ({len(KR_PAGES)})</button>
      <button type="button" class="filter-btn" data-filter="tools">로컬 프라이버시 도구 ({len(TOOL_PAGES)})</button>
      <button type="button" class="filter-btn" data-filter="en">Global AI &amp; Finance ({len(EN_PAGES)})</button>
    </div>

    <div class="grid-3">
      {"".join(home_cards_html)}
    </div>

    <div class="uk-ad-slot" data-slot-type="top"></div>

    <div class="section-head">
      <h2>실전 심층 가이드 &amp; 리서치</h2>
      <a href="/guides/">전체 {len(GUIDE_PAGES)}편 보기 →</a>
    </div>
    <div class="grid-2">
      {"".join(guide_cards_html)}
    </div>

    <article class="article">
      <h2>설계 원칙: 정확성, 프라이버시, 속도</h2>
      <p>UtilKey는 단순 추측치나 구버전 요율을 배제하고, 공식 고시 수치와 클라이언트 로컬 실행 원칙을 기준으로 모든 도구를 설계합니다.</p>
      <ul>
        <li><strong>연도 비교 지원 (2026 vs 2027):</strong> 최저임금(10,320원 → 10,700원), 장기요양보험료율(13.14% → 13.90%), 실업급여 하한액(66,048원 → 68,480원) 등 최신 개정 법령을 즉시 대조합니다.</li>
        <li><strong>100% 브라우저 로컬 연산:</strong> 급여·세금 입력값, 여권사진, 계약서 PDF, 모자이크 대상 이미지는 외부 서버로 전송되지 않고 기기 메모리 안에서만 처리됩니다.</li>
        <li><strong>투명한 산식과 출처 공개:</strong> 모든 도구 하단에 적용 공식, 구간표, 실제 계산 사례와 공식 기관 기준을 명시합니다.</li>
      </ul>
    </article>"""

    sitemap_urls.append(
        render_page(
            "index.html",
            "UtilKey — 2027 세무·급여 계산기, AI API 비용, 로컬 이미지 도구 허브",
            "2026·2027 최저임금·건보료·종소세·퇴직금 IRP·연말정산 계산기, 글로벌 AI API 비용 계산기, 서버 전송 없는 여권사진·이미지 압축·모자이크 무료 웹 도구.",
            home_body,
            active_nav="home",
            lang="ko",
            json_ld={
                "@context": "https://schema.org",
                "@type": "WebSite",
                "name": "UtilKey",
                "url": BASE_URL + "/",
                "description": "Free client-side Korean tax/wage calculators, global AI & creator calculators, and privacy-first browser file tools.",
            },
        )
    )

    # Category Hub: /kr/
    kr_cards = "".join(
        f'<a href="/{p["path"][:-5]}" class="card"><span class="tag {p["tag_cls"]}">{p["tag"]}</span><h3>{p["card_title"]}</h3><p>{p["card_desc"]}</p></a>'
        for p in KR_PAGES
    )
    prog_groups = [
        ("2027 연봉 구간별 실수령액표", [p for p in PROGRAMMATIC_PAGES if p["path"].startswith("kr/salary/")]),
        ("2027 최저임금 근무시간별 월급표", [p for p in PROGRAMMATIC_PAGES if p["path"].startswith("kr/minimum-wage/")]),
        ("스트레스 DSR 3단계 연소득별 한도표", [p for p in PROGRAMMATIC_PAGES if p["path"].startswith("kr/stress-dsr/")]),
        ("아파트 가격대별 취득세·복비표", [p for p in PROGRAMMATIC_PAGES if p["path"].startswith("kr/acquisition-tax/")]),
        ("부업 건보료 · 퇴직금 IRP 구간표", [p for p in PROGRAMMATIC_PAGES if p["path"].startswith("kr/side-job-nhis/") or p["path"].startswith("kr/severance/")]),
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
    )
    sitemap_urls.append(
        render_page(
            "kr/index.html",
            "한국 2026·2027 세무·급여·부동산 계산기 모음 | UtilKey",
            "2027년 최저임금 10,700원, 장기요양 13.90%, 피부양자 탈락, 스트레스 DSR 3단계, 직장인 부업 건보료, 3.3% 종소세 환급, 아파트 취득세, 대환대출, 퇴직금 IRP 계산기.",
            f"""    <nav class="breadcrumb"><a href="/">UtilKey</a> / <span>한국 세무·급여·부동산</span></nav>
    <div class="hub-banner">
      <div>
        <h1 class="page-title">한국 2026·2027 세무·건보·대출 계산기 ({len(KR_PAGES)}종)</h1>
        <p class="page-desc" style="margin-bottom:0;">직장인, N잡러, 프리랜서, 주택 매수·퇴사 예정자가 2026년과 2027년 공식 고시 기준으로 세금과 실수령액을 즉시 대조할 수 있습니다.</p>
      </div>
      <div class="hub-banner-art"><img src="/assets/img/cat-kr-finance.webp" alt="한국 세무·금융 계산기" width="180" height="180" /></div>
    </div>
    <div class="grid-2">{kr_cards}</div>
    <div class="section-head"><h2>2027 구간별 핵심 계산표 바로 보기 ({len(PROGRAMMATIC_PAGES)}편)</h2></div>
    {prog_html}""",
            active_nav="kr",
            lang="ko",
        )
    )

    # Category Hub: /en/
    en_cards = "".join(
        f'<a href="/{p["path"][:-5]}" class="card"><span class="tag {p["tag_cls"]}">{p["tag"]}</span><h3>{p["card_title"]}</h3><p>{p["card_desc"]}</p></a>'
        for p in EN_PAGES
    )
    sitemap_urls.append(
        render_page(
            "en/index.html",
            "Global AI API, SaaS & US Personal Finance Calculators | UtilKey",
            "Free browser-side calculators for LLM API token costs, SaaS MRR & churn, US mortgage extra payments, FIRE compound interest, and freelance rates.",
            f"""    <nav class="breadcrumb"><a href="/">UtilKey</a> / <span>AI, SaaS &amp; US Finance</span></nav>
    <div class="hub-banner">
      <div>
        <h1 class="page-title">AI, SaaS &amp; Personal Finance Calculators ({len(EN_PAGES)} Tools)</h1>
        <p class="page-desc" style="margin-bottom:0;">Fast, transparent financial calculators built for indie developers, founders, creators, and US homeowners. 100% client-side with zero login.</p>
      </div>
      <div class="hub-banner-art"><img src="/assets/img/cat-en-ai.webp" alt="AI and Personal Finance Calculators" width="180" height="180" /></div>
    </div>
    <div class="grid-3">{en_cards}</div>""",
            active_nav="en",
            lang="en",
        )
    )

    # Category Hub: /tools/
    tool_cards = "".join(
        f'<a href="/{p["path"][:-5]}" class="card"><span class="tag {p["tag_cls"]}">{p["tag"]}</span><h3>{p["card_title"]}</h3><p>{p["card_desc"]}</p></a>'
        for p in TOOL_PAGES
    )
    sitemap_urls.append(
        render_page(
            "tools/index.html",
            "100% 브라우저 로컬 파일·이미지·PDF 도구 (서버 전송 0%) | UtilKey",
            "외부 서버 업로드 없이 브라우저 안에서 즉시 처리되는 한국 여권·증명사진 크롭, 목표 용량 압축, 개인정보 모자이크, PDF 합치기, 견적서·QR 무료 도구.",
            f"""    <nav class="breadcrumb"><a href="/">UtilKey</a> / <span>로컬 파일·문서 도구</span></nav>
    <div class="hub-banner">
      <div>
        <h1 class="page-title">100% 로컬 처리 브라우저 파일·문서 도구 ({len(TOOL_PAGES)}종)</h1>
        <p class="page-desc" style="margin-bottom:0;">민감한 여권사진, 계약서 PDF, 신분증 사본을 외부 서버에 올리지 마세요. 모든 처리는 내 기기 브라우저 메모리에서만 안전하게 실행됩니다.</p>
      </div>
      <div class="hub-banner-art"><img src="/assets/img/cat-tools.webp" alt="로컬 프라이버시 파일 도구" width="180" height="180" /></div>
    </div>
    <div class="grid-3">{tool_cards}</div>""",
            active_nav="tools",
            lang="ko",
        )
    )

    # Category Hub: /game/
    game_cards = "".join(
        f'<a href="/{p["path"][:-5]}" class="card"><span class="tag {p["tag_cls"]}">{p["tag"]}</span><h3>{p["card_title"]}</h3><p>{p["card_desc"]}</p></a>'
        for p in GAME_PAGES
    )
    sitemap_urls.append(
        render_page(
            "game/index.html",
            "게임 가챠 천장·강화 확률 시뮬레이터 모음 | UtilKey",
            "원신·스타레일·명조·ZZZ·블루 아카이브·니케 가챠 천장 확률 및 RPG 강화 기댓값·억까 비용 계산기.",
            f"""    <nav class="breadcrumb"><a href="/">UtilKey</a> / <span>게임 확률 도구</span></nav>
    <div class="hub-banner">
      <div>
        <h1 class="page-title">게임 가챠·강화 확률 시뮬레이터 ({len(GAME_PAGES)}종)</h1>
        <p class="page-desc" style="margin-bottom:0;">단순 추측이 아닌 정확한 마르코프 DP와 기하분포 수식으로 뽑기 성공 확률, 천장 과금 예산, 강화 90% 안전 컷을 즉시 계산합니다.</p>
      </div>
      <div class="hub-banner-art"><img src="/assets/img/cat-game.webp" alt="게임 확률 시뮬레이터" width="180" height="180" /></div>
    </div>
    <div class="grid-2">{game_cards}</div>""",
            active_nav="game",
            lang="ko",
        )
    )

    # Category Hub: /guides/
    sitemap_urls.append(
        render_page(
            "guides/index.html",
            "실전 세무·재무·AI 비용 최적화 심층 가이드 | UtilKey",
            "2027년 최저임금·건보료 개정 해설, 직장인 부업 세금 실무, 퇴직금 IRP 절세 전략, LLM API 토큰 비용 절감 가이드.",
            f"""    <nav class="breadcrumb"><a href="/">홈</a> / <span>심층 가이드</span></nav>
    <h1 class="page-title">실전 심층 가이드 ({len(GUIDE_PAGES)}편)</h1>
    <p class="page-desc">계산기 숫자 뒤에 숨은 법령 구조, 실제 절세 시나리오, 비용 최적화 체크리스트를 정리한 오리지널 가이드입니다.</p>
    <div class="grid-2">{"".join(guide_cards_html)}</div>""",
            active_nav="guides",
            lang="ko",
        )
    )

    # Build individual KR, EN, Tools, Game, Guides pages
    for p in KR_PAGES:
        url = BASE_URL + "/" + p["path"][:-5]
        sitemap_urls.append(
            render_page(
                p["path"],
                p["title"],
                p["desc"],
                p["body"]
                + f'\n    <article class="article">{p["article"]}\n      <h3>자주 묻는 질문 (FAQ)</h3>\n      {build_faq_html(p["faqs"])}\n    </article>'
                + build_related_html(KR_PAGES, p["path"], "함께 쓰면 좋은 한국 세무·금융 계산기"),
                active_nav="kr",
                lang="ko",
                extra_head='\n  <script src="/assets/kr-calc.js?v=20261215d"></script>\n  <script src="/assets/charts.js?v=20261215d"></script>',
                extra_scripts=p["script"],
                json_ld=tool_graph_schema(p["card_title"], p["desc"], url, "FinanceApplication", "한국 세무·급여", "/kr/", p["faqs"]),
            )
        )

    for p in EN_PAGES:
        url = BASE_URL + "/" + p["path"][:-5]
        sitemap_urls.append(
            render_page(
                p["path"],
                p["title"],
                p["desc"],
                p["body"]
                + f'\n    <article class="article">{p["article"]}\n      <h3>Frequently Asked Questions</h3>\n      {build_faq_html(p["faqs"])}\n    </article>'
                + build_related_html(EN_PAGES, p["path"], "Related Global Calculators"),
                active_nav="en",
                lang="en",
                extra_head='\n  <script src="/assets/en-calc.js?v=20261215d"></script>\n  <script src="/assets/charts.js?v=20261215d"></script>',
                extra_scripts=p["script"],
                json_ld=tool_graph_schema(p["card_title"], p["desc"], url, "FinanceApplication", "Global AI & SaaS", "/en/", p["faqs"]),
            )
        )

    for p in TOOL_PAGES:
        url = BASE_URL + "/" + p["path"][:-5]
        sitemap_urls.append(
            render_page(
                p["path"],
                p["title"],
                p["desc"],
                p["body"]
                + f'\n    <article class="article">{p["article"]}\n      <h3>자주 묻는 질문 (FAQ)</h3>\n      {build_faq_html(p["faqs"])}\n    </article>'
                + build_related_html(TOOL_PAGES, p["path"], "함께 쓰면 좋은 로컬 파일·문서 도구"),
                active_nav="tools",
                lang="ko",
                extra_head='\n  <script src="/assets/browser-tools.js?v=20261215d"></script>',
                extra_scripts=p["script"],
                json_ld=tool_graph_schema(p["card_title"], p["desc"], url, "UtilitiesApplication", "로컬 파일 도구", "/tools/", p["faqs"]),
            )
        )

    for p in GAME_PAGES:
        url = BASE_URL + "/" + p["path"][:-5]
        sitemap_urls.append(
            render_page(
                p["path"],
                p["title"],
                p["desc"],
                p["body"]
                + f'\n    <article class="article">{p["article"]}\n      <h3>자주 묻는 질문 (FAQ)</h3>\n      {build_faq_html(p["faqs"])}\n    </article>'
                + build_related_html(GAME_PAGES + KR_PAGES[:2], p["path"], "함께 쓰면 좋은 확률·계산 도구"),
                active_nav="game",
                lang="ko",
                extra_head='\n  <script src="/assets/game-calc.js?v=20261215d"></script>\n  <script src="/assets/charts.js?v=20261215d"></script>',
                extra_scripts=p["script"],
                json_ld=tool_graph_schema(p["card_title"], p["desc"], url, "GameApplication", "게임 확률 도구", "/game/", p["faqs"]),
            )
        )

    for p in PROGRAMMATIC_PAGES:
        url = BASE_URL + "/" + p["path"][:-5]
        faq_block = f'\n    <article class="article"><h3>자주 묻는 질문 (FAQ)</h3>{build_faq_html(p["faqs"])}</article>' if p.get("faqs") else ""
        sitemap_urls.append(
            render_page(
                p["path"],
                p["title"],
                p["desc"],
                p["body"] + faq_block,
                active_nav="kr",
                lang="ko",
                json_ld=tool_graph_schema(p["card_title"], p["desc"], url, "FinanceApplication", "한국 세무·급여", "/kr/", p["faqs"]),
            )
        )

    for g in GUIDE_PAGES:
        sitemap_urls.append(
            render_page(
                g["path"],
                g["title"],
                g["desc"],
                g["body"],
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

    # Trust / Legal pages (About, Privacy, Terms, Contact, 404)
    sitemap_urls.append(
        render_page(
            "about.html",
            "소개 및 데이터 출처 (About UtilKey) | UtilKey",
            "UtilKey 서비스 철학, 2026·2027 공식 법령 데이터 출처, 100% 브라우저 로컬 연산 원칙 안내.",
            """    <nav class="breadcrumb"><a href="/">홈</a> / <span>소개</span></nav>
    <article class="article" style="margin-top:0;">
      <h1 class="page-title">UtilKey (utilkey.com) 소개</h1>
      <p>UtilKey는 직장인, 프리랜서, 1인 사업자, 개발자 및 크리에이터가 반복적으로 겪는 세금·급여 계산, AI API 비용 추정, 이미지 규격·개인정보 마스킹 작업을 로그인과 비용 없이 즉시 해결할 수 있도록 만든 무료 웹 유틸리티 허브입니다.</p>
      <h2>운영 및 검증 원칙</h2>
      <ul>
        <li><strong>100% 클라이언트 로컬 처리:</strong> 모든 계산과 이미지 편집은 이용자의 웹 브라우저(JavaScript / HTML5 Canvas)에서만 실행됩니다. 급여 정보나 신분증·여권 사진이 외부 서버로 전송되거나 저장되지 않습니다.</li>
        <li><strong>연도별 개정 기준 분리 관리:</strong> 세법·사회보험 요율은 매년 변경되므로 단일 연도에 종속되지 않도록 계산 상수를 분리 관리하고 2026·2027 기준 비교를 지원합니다.</li>
        <li><strong>공식 출처 교차 검증:</strong> 대한민국 고용노동부 최저임금·구직급여 고시, 보건복지부·국민건강보험공단 보험료율, 국세청 소득세법·부가가치세법 기준과 주요 AI 공급사(OpenAI, Anthropic, Google, DeepSeek) 공개 API 가격표를 참고합니다.</li>
      </ul>
      <h2>문의 및 오류 제보</h2>
      <p>법령 개정 제보, 계산식 오류 신고, 신규 도구 제안은 <a href="/contact" style="color:#0052FF;text-decoration:underline;">문의하기 페이지</a>를 통해 언제든지 보내주실 수 있습니다.</p>
    </article>""",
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
      <h2>1. 개인정보 및 업로드 파일의 비수집 원칙</h2>
      <p>UtilKey(utilkey.com)는 별도의 회원가입 절차를 운영하지 않으며, 사용자가 계산기에 입력한 급여·소득·세액 수치 및 이미지 도구에 불러온 사진·문서 파일을 외부 서버로 전송하거나 저장하지 않습니다. 모든 연산과 이미지 처리는 이용자 기기의 브라우저 메모리 내에서만 일시적으로 수행되며 페이지를 닫으면 즉시 소멸됩니다.</p>
      <h2>2. Google AdSense 및 제3자 광고 쿠키 안내</h2>
      <p>본 사이트는 무료 서비스 유지를 위해 Google AdSense 광고를 게재할 수 있습니다. Google을 포함한 제3자 광고 공급업체는 쿠키(Cookie)를 사용하여 이용자의 본 사이트 또는 타 웹사이트 이전 방문 기록을 기반으로 맞춤형 광고를 제공할 수 있습니다.</p>
      <ul>
        <li>이용자는 <a href="https://adssettings.google.com" target="_blank" rel="noopener" style="color:#0052FF;text-decoration:underline;">Google 광고 설정</a>에서 맞춤형 광고를 언제든지 해제할 수 있습니다.</li>
        <li>또는 <a href="https://www.aboutads.info/choices/" target="_blank" rel="noopener" style="color:#0052FF;text-decoration:underline;">aboutads.info</a>를 통해 제3자 공급업체의 맞춤형 광고 쿠키 사용을 거부할 수 있습니다.</li>
      </ul>
      <h2>3. 접속 로그 및 보안</h2>
      <p>본 사이트는 정적 웹 호스팅 및 CDN(Cloudflare)을 통해 제공되며, 디도스 방어 및 트래픽 안정화 목적의 비식별 접속 메타데이터가 호스팅 제공자 정책에 따라 처리될 수 있습니다.</p>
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
      <p>UtilKey가 제공하는 모든 세금·건보료·급여·실업급여·AI API 비용·프리랜서 단가 계산기와 가이드 문서는 일반적인 정보 제공 및 사전 추정을 목적으로 합니다. 개별 납세자의 특수 공제 항목, 감면 요건, 가산세, 환율 및 법령·가격 개정에 따라 실제 고지 금액 또는 청구 금액과 차이가 발생할 수 있습니다.</p>
      <p>본 사이트의 계산 결과는 공인 세무사·회계사·노무사의 공식 자문을 대체하지 않으며, 최종 신고 및 계약 의사결정은 반드시 국세청 홈택스, 국민건강보험공단, 고용24, 각 플랫폼 공식 요금표 또는 전문가와 확인하시기 바랍니다.</p>
      <h2>2. 로컬 파일 도구 이용 시 유의사항</h2>
      <p>여권사진·증명사진·이미지 압축·개인정보 모자이크 도구는 브라우저 내에서 처리되며, 최종 제출 전 해당 기관(외교부, 채용 포털 등)의 최신 규격 충족 여부와 개인정보 가림 상태를 이용자 본인이 직접 최종 확인해야 합니다.</p>
      <h2>3. 저작권 및 허용 범위</h2>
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
            "UtilKey 법령 업데이트 제보, 계산기 버그 신고, 신규 도구 제안 및 제휴 문의를 웹 폼으로 바로 접수하세요.",
            """    <nav class="breadcrumb"><a href="/">UtilKey</a> / <span>문의하기</span></nav>
    <div class="panel" style="max-width:680px;">
      <h1 class="page-title">문의하기 및 오류 제보</h1>
      <p class="page-desc" style="margin-bottom:20px;">법령·요율 변경 제보, 계산기 오류 신고, 신규 도구 제안 및 제휴 문의를 아래 양식으로 남겨주시면 담당 메일로 안전하게 전달됩니다.</p>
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
              <option value="광고·제휴 문의">광고·제휴 문의</option>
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
      <p style="font-size:14px;color:#475569;margin-bottom:22px;">주소가 변경되었거나 존재하지 않는 경로입니다. 아래 버튼으로 UtilKey 메인 허브로 이동해 주세요.</p>
      <a href="/" class="btn btn-dark">UtilKey 홈으로 이동</a>
    </div>""",
        active_nav="",
        lang="ko",
        noindex=True,
    )

    # Write clean sitemap.xml
    urls = [u for u in sitemap_urls if u]
    sm_lines = ['<?xml version="1.0" encoding="UTF-8"?>', '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
    for u in urls:
        sm_lines.append(f"  <url><loc>{u}</loc><lastmod>{TODAY}</lastmod></url>")
    sm_lines.append("</urlset>\n")
    with open(os.path.join(ROOT, "sitemap.xml"), "w", encoding="utf-8") as f:
        f.write("\n".join(sm_lines))

    # Write GEO /llms.txt (llmstxt.org standard for ChatGPT Search, Perplexity, Claude, AI Overviews)
    llms_lines = [
        "# UtilKey (https://utilkey.com)",
        "",
        "> Free, 100% browser-side calculators and privacy-first file utilities covering Korean 2026–2027 tax/wage/real-estate rules, US/global AI API & finance calculators, local PDF/image tools, and game probability simulators. Zero server uploads.",
        "",
        "## Verified 2026–2027 Korean Statutory Reference Data",
        "- Minimum Hourly Wage: 2026 = 10,320 KRW (2,156,880 KRW/mo @ 209h) -> 2027 = 10,700 KRW (2,236,300 KRW/mo @ 209h, +3.7%)",
        "- National Health Insurance (NHIS): 7.19% (employee share 3.595%) frozen for 2027; Extra non-wage income threshold 20M KRW/yr",
        "- Long-Term Care (LTC) Insurance: 2026 = 13.14% of NHIS -> 2027 = 13.90% of NHIS",
        "- Unemployment Benefit Daily Floor (8h): 2026 = 66,048 KRW -> 2027 = 68,480 KRW; Early re-employment bonus cap < 3,000,000 KRW/mo gross",
        "",
        "## Korean Finance, Tax & Real Estate Calculators (/kr/)",
    ]
    for p in KR_PAGES:
        llms_lines.append(f'- [{p["card_title"]}]({BASE_URL}/{p["path"][:-5]}): {p["card_desc"]}')
    llms_lines += ["", "## Global AI, SaaS & US Finance Calculators (/en/)"]
    for p in EN_PAGES:
        llms_lines.append(f'- [{p["card_title"]}]({BASE_URL}/{p["path"][:-5]}): {p["card_desc"]}')
    llms_lines += ["", "## 100% Client-Side Browser File & Document Utilities (/tools/)"]
    for p in TOOL_PAGES:
        llms_lines.append(f'- [{p["card_title"]}]({BASE_URL}/{p["path"][:-5]}): {p["card_desc"]}')
    llms_lines += ["", "## Game Probability Simulators (/game/)"]
    for p in GAME_PAGES:
        llms_lines.append(f'- [{p["card_title"]}]({BASE_URL}/{p["path"][:-5]}): {p["card_desc"]}')
    llms_lines += ["", "## Deep Guides & Methodology (/guides/)"]
    for p in PROGRAMMATIC_PAGES:
        url = BASE_URL + "/" + p["path"][:-5]
        faq_block = f'\n    <article class="article"><h3>자주 묻는 질문 (FAQ)</h3>{build_faq_html(p["faqs"])}</article>' if p.get("faqs") else ""
        sitemap_urls.append(
            render_page(
                p["path"],
                p["title"],
                p["desc"],
                p["body"] + faq_block,
                active_nav="kr",
                lang="ko",
                json_ld=tool_graph_schema(p["card_title"], p["desc"], url, "FinanceApplication", "한국 세무·급여", "/kr/", p["faqs"]),
            )
        )

    for g in GUIDE_PAGES:
        llms_lines.append(f'- [{g["card_title"]}]({BASE_URL}/{g["path"][:-5]}): {g["card_desc"]}')
    with open(os.path.join(ROOT, "llms.txt"), "w", encoding="utf-8") as f:
        f.write("\n".join(llms_lines) + "\n")

    # Write RSS 2.0 feed (/rss.xml) for Naver Search Advisor & syndication
    def xml_esc(s):
        return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")

    rss_items = []
    for p in KR_PAGES + EN_PAGES + TOOL_PAGES + GAME_PAGES + GUIDE_PAGES:
        link = f'{BASE_URL}/{p["path"][:-5]}'
        rss_items.append(
            f"    <item>\n      <title>{xml_esc(p['card_title'])}</title>\n      <link>{link}</link>\n      <guid>{link}</guid>\n      <description>{xml_esc(p['card_desc'])}</description>\n      <pubDate>Tue, 15 Dec 2026 12:00:00 +0900</pubDate>\n    </item>"
        )
    rss_xml = (
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        '<rss version="2.0">\n  <channel>\n'
        '    <title>UtilKey — Finance, AI &amp; Privacy Web Tools</title>\n'
        f'    <link>{BASE_URL}/</link>\n'
        '    <description>2026-2027 Korean tax/wage/real-estate calculators, global AI/SaaS/US finance tools, and 100% local browser utilities.</description>\n'
        f'    <lastBuildDate>Tue, 15 Dec 2026 12:00:00 +0900</lastBuildDate>\n'
        + "\n".join(rss_items)
        + "\n  </channel>\n</rss>\n"
    )
    with open(os.path.join(ROOT, "rss.xml"), "w", encoding="utf-8") as f:
        f.write(rss_xml)

    print(f"Built {len(urls)} indexed pages + 404.html + sitemap.xml + llms.txt + rss.xml successfully!")


if __name__ == "__main__":
    main()
