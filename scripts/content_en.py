"""Global Tier-1 English High-RPM Calculators: AI API Cost, Creator Revenue, US Freelance Rate."""

EN_PAGES = [
    {
        "path": "en/ai-api-cost-calculator.html",
        "tag": "AI & Dev · High RPM",
        "tag_cls": "tag-blue",
        "card_title": "LLM & AI API Token Cost Calculator",
        "card_desc": "Compare monthly & annual API spend across OpenAI GPT, Claude, Gemini, and DeepSeek with prompt caching discounts.",
        "title": "LLM API Token Cost Calculator (OpenAI, Claude, Gemini, DeepSeek) | UtilKey",
        "desc": "Estimate monthly and annual LLM API costs across 7 popular models using daily requests, input/output tokens, and prompt caching hit rates.",
        "body": """    <nav class="breadcrumb"><a href="/">Home</a> / <a href="/en/">Global AI &amp; Creator</a> / <span>LLM API Cost Calculator</span></nav>
    <h1 class="page-title">LLM &amp; AI API Token Cost Calculator</h1>
    <p class="page-desc">Model your monthly and annual inference budget across OpenAI, Anthropic, Google Gemini, and DeepSeek. Includes prompt-caching discount modeling.</p>
    <div class="tool-grid">
      <div class="panel">
        <div class="field">
          <div class="field-head"><label for="ai-req">Daily API Requests</label><span id="ai-req-val" class="field-val">2,000 / day</span></div>
          <input id="ai-req" type="range" min="100" max="50000" step="100" value="2000" />
        </div>
        <div class="field">
          <div class="field-head"><label for="ai-in">Avg Input Tokens per Request</label><span id="ai-in-val" class="field-val">2,000 tokens</span></div>
          <input id="ai-in" type="range" min="100" max="32000" step="100" value="2000" />
        </div>
        <div class="field">
          <div class="field-head"><label for="ai-out">Avg Output Tokens per Request</label><span id="ai-out-val" class="field-val">500 tokens</span></div>
          <input id="ai-out" type="range" min="50" max="4000" step="50" value="500" />
        </div>
        <div class="field">
          <div class="field-head"><label for="ai-cache">Prompt Cache Hit Rate (Input)</label><span id="ai-cache-val" class="field-val">40%</span></div>
          <input id="ai-cache" type="range" min="0" max="90" step="5" value="40" />
        </div>
      </div>
      <div>
        <div class="kpi-grid">
          <div class="kpi"><div class="kpi-label">Lowest Monthly Cost</div><div id="ai-min" class="kpi-num c-emerald">-</div><div id="ai-min-name" class="kpi-sub">-</div></div>
          <div class="kpi"><div class="kpi-label">Frontier Tier Monthly</div><div id="ai-max" class="kpi-num c-rose">-</div><div id="ai-max-name" class="kpi-sub">-</div></div>
          <div class="kpi"><div class="kpi-label">Monthly Routing Savings</div><div id="ai-save" class="kpi-num c-blue">-</div><div id="ai-tokens" class="kpi-sub">-</div></div>
        </div>
        <div class="chart-box">
          <div class="chart-title">Estimated Monthly Spend by Model Tier (USD)</div>
          <div id="chart-ai" class="chart-svg-wrap"></div>
        </div>
      </div>
    </div>""",
        "article": """      <h2>Why Output Tokens Dominate Production LLM Bills</h2>
      <p>Across nearly every major AI API provider, <strong>output tokens cost 4x to 8x more per million tokens than input tokens</strong>. A chatbot that sends a 2,000-token system prompt and returns a 1,000-token essay often spends over 60% of its total invoice on generation rather than context. Bounding output length with structured JSON schemas and routing routine classification tasks to Flash/mini tiers typically cuts API spend by 70–85%.</p>
      <div class="table-wrap">
        <table>
          <thead><tr><th>Model Tier (Reference)</th><th>Input / 1M Tokens</th><th>Output / 1M Tokens</th><th>Best Production Fit</th></tr></thead>
          <tbody>
            <tr><td>GPT-4o mini / Gemini Flash</td><td>$0.15</td><td>$0.60</td><td>Classification, extraction, chat routing</td></tr>
            <tr><td>DeepSeek V3</td><td>$0.27</td><td>$1.10</td><td>High-volume coding &amp; batch summarization</td></tr>
            <tr><td>Claude Haiku</td><td>$0.80</td><td>$4.00</td><td>Fast low-latency agent steps</td></tr>
            <tr><td>Gemini Pro / GPT-4o</td><td>$1.25 – $2.50</td><td>$10.00</td><td>Complex multimodal &amp; reasoning workflows</td></tr>
            <tr><td>Claude Sonnet</td><td>$3.00</td><td>$15.00</td><td>Flagship software engineering &amp; writing</td></tr>
          </tbody>
        </table>
      </div>
      <p>Read our deep dive on <a href="/guides/llm-api-pricing-and-optimization" style="color:#1D4ED8;text-decoration:underline;">cutting LLM API costs with prompt caching and model routing</a>.</p>""",
        "faqs": [
            ("How many words is 1,000 tokens?", "In English prose, 1,000 tokens equals roughly 750 words. In Korean, Japanese, or dense source code, token counts per character are higher (roughly 400–600 Korean syllables per 1,000 tokens)."),
            ("How does prompt caching reduce input token costs?", "When repeated system prompts or large reference documents stay cached at the provider, cached input tokens are typically billed at 50% to 90% off standard input rates (modeled here at 75% average discount)."),
            ("Does this calculator account for batch API discounts?", "No—standard synchronous rates are shown. OpenAI, Anthropic, and Google also offer asynchronous Batch APIs with an additional 50% discount for non-real-time jobs."),
            ("Is my usage data sent to any server?", "Never. All token calculations run instantaneously in your browser."),
        ],
        "script": """  <script>
    (function(){
      function run(){
        var req = +document.getElementById('ai-req').value;
        var inTok = +document.getElementById('ai-in').value;
        var outTok = +document.getElementById('ai-out').value;
        var cache = +document.getElementById('ai-cache').value;
        document.getElementById('ai-req-val').textContent = req.toLocaleString('en-US') + ' / day';
        document.getElementById('ai-in-val').textContent = inTok.toLocaleString('en-US') + ' tokens';
        document.getElementById('ai-out-val').textContent = outTok.toLocaleString('en-US') + ' tokens';
        document.getElementById('ai-cache-val').textContent = cache + '%';
        var r = calcAiApiCost(req, inTok, outTok, cache);
        document.getElementById('ai-min').textContent = fmtUSD(r.cheapest.monthly);
        document.getElementById('ai-min-name').textContent = r.cheapest.name;
        document.getElementById('ai-max').textContent = fmtUSD(r.frontier.monthly);
        document.getElementById('ai-max-name').textContent = r.frontier.name;
        document.getElementById('ai-save').textContent = fmtUSD(r.potentialSavingsMonthly);
        document.getElementById('ai-tokens').textContent = r.totalInM.toFixed(1) + 'M in / ' + r.totalOutM.toFixed(1) + 'M out';
        var picked = [r.breakdown[0], r.breakdown[2], r.breakdown[3], r.breakdown[4], r.breakdown[6]];
        UtilCharts.renderBar('chart-ai', picked.map(function(m){
          return { label: m.provider, value: m.monthly, display: fmtUSD(m.monthly), color: m.color };
        }), { ariaLabel: 'Monthly LLM API cost comparison' });
      }
      ['ai-req','ai-in','ai-out','ai-cache'].forEach(function(id){ document.getElementById(id).addEventListener('input', run); });
      run();
    })();
  </script>""",
    },
    {
        "path": "en/creator-revenue-calculator.html",
        "tag": "Creator Economy",
        "tag_cls": "tag-emerald",
        "card_title": "YouTube, Newsletter & Creator Net Revenue Calculator",
        "card_desc": "Blend ad RPM, paid subscriptions (after platform & Stripe fees), and sponsorships to project real take-home income.",
        "title": "YouTube, Substack & Creator Net Revenue Calculator | UtilKey",
        "desc": "Calculate real monthly and annual creator take-home income from YouTube RPM, paid newsletters after Stripe/platform fees, and brand sponsorships.",
        "body": """    <nav class="breadcrumb"><a href="/">Home</a> / <a href="/en/">Global AI &amp; Creator</a> / <span>Creator Revenue Calculator</span></nav>
    <h1 class="page-title">Creator Net Revenue Calculator (Ads + Subs + Sponsors)</h1>
    <p class="page-desc">Stop guessing from gross vanity numbers. Combine ad RPM, paid subscriber churn/fees (Stripe 2.9% + $0.30 + platform cut), and sponsorship income.</p>
    <div class="tool-grid">
      <div class="panel">
        <div class="field">
          <div class="field-head"><label for="cr-views">Monthly Monetized Views (Thousands)</label><span id="cr-views-val" class="field-val">200K views</span></div>
          <input id="cr-views" type="range" min="10" max="2000" step="10" value="200" />
        </div>
        <div class="field">
          <div class="field-head"><label for="cr-rpm">Effective Ad RPM ($ per 1,000 views)</label><span id="cr-rpm-val" class="field-val">$6.50</span></div>
          <input id="cr-rpm" type="range" min="0.5" max="30" step="0.5" value="6.5" />
        </div>
        <div class="field-row" style="margin-bottom:16px;">
          <div>
            <label for="cr-subs" style="display:block;font-size:12px;font-weight:700;margin-bottom:6px;">Paid Subscribers</label>
            <input id="cr-subs" type="number" min="0" max="50000" step="10" value="250" />
          </div>
          <div>
            <label for="cr-price" style="display:block;font-size:12px;font-weight:700;margin-bottom:6px;">Monthly Sub Price ($)</label>
            <input id="cr-price" type="number" min="1" max="200" step="1" value="8" />
          </div>
        </div>
        <div class="field-row">
          <div>
            <label for="cr-spon" style="display:block;font-size:12px;font-weight:700;margin-bottom:6px;">Monthly Sponsors ($)</label>
            <input id="cr-spon" type="number" min="0" max="100000" step="100" value="1000" />
          </div>
          <div>
            <label for="cr-fee" style="display:block;font-size:12px;font-weight:700;margin-bottom:6px;">Platform Fee (%)</label>
            <select id="cr-fee"><option value="0">0% (Own Site / Beehiiv)</option><option value="5">5% (Ghost / Membership)</option><option value="10" selected>10% (Substack / Patreon)</option><option value="30">30% (YouTube Memberships)</option></select>
          </div>
        </div>
      </div>
      <div>
        <div class="kpi-grid">
          <div class="kpi"><div class="kpi-label">Monthly Net Revenue</div><div id="cr-mo" class="kpi-num c-emerald">-</div><div id="cr-fees" class="kpi-sub">-</div></div>
          <div class="kpi"><div class="kpi-label">Annualized Net Run-Rate</div><div id="cr-yr" class="kpi-num c-blue">-</div><div class="kpi-sub">Before income tax</div></div>
          <div class="kpi"><div class="kpi-label">AdSense / YouTube Share</div><div id="cr-ad" class="kpi-num c-indigo">-</div><div id="cr-ad-pct" class="kpi-sub">-</div></div>
        </div>
        <div class="chart-box">
          <div class="chart-title">Monthly Net Revenue Mix (USD)</div>
          <div id="chart-cr" class="chart-svg-wrap"></div>
        </div>
      </div>
    </div>""",
        "article": """      <h2>Why Creator RPM Varies by 15x Across Niches and Geographies</h2>
      <p>YouTube Shorts and general entertainment channels frequently earn <strong>$0.05 to $1.50 RPM</strong>, whereas long-form US finance, B2B software, and personal-tax channels routinely clear <strong>$12 to $28 RPM</strong>. Layering just 200 paid subscribers at $8/month or two mid-tier sponsorships often matches the revenue of 250,000+ ad-only views while insulating your business from algorithm swings.</p>""",
        "faqs": [
            ("What is the difference between CPM and RPM?", "CPM is what advertisers pay per 1,000 ad impressions before platform share. RPM is what you actually keep per 1,000 total views after YouTube's 45% cut (or AdSense's share)."),
            ("Why does Stripe take more than 2.9% on $5 subscriptions?", "Stripe charges 2.9% plus a fixed $0.30 per transaction. On a $5 monthly charge, that $0.30 alone equals 6%, making effective payment processing 8.9%—which is why annual plans dramatically improve margin."),
            ("Are platform fees included in this calculation?", "Yes. Select 0%, 5%, 10% (Substack/Patreon), or 30% (YouTube Channel Memberships) to deduct both the platform cut and Stripe processing fees automatically."),
            ("Does this estimate include self-employment or income taxes?", "No. Net revenue shown here is after platform and payment fees, before federal/state taxes. Use our US Freelance Rate Calculator to factor in tax reserves."),
        ],
        "script": """  <script>
    (function(){
      function run(){
        var v = +document.getElementById('cr-views').value;
        var rpm = +document.getElementById('cr-rpm').value;
        var subs = +document.getElementById('cr-subs').value || 0;
        var price = +document.getElementById('cr-price').value || 0;
        var spon = +document.getElementById('cr-spon').value || 0;
        var fee = +document.getElementById('cr-fee').value;
        document.getElementById('cr-views-val').textContent = v.toLocaleString('en-US') + 'K views';
        document.getElementById('cr-rpm-val').textContent = '$' + rpm.toFixed(2);
        var r = calcCreatorRevenue(v, rpm, subs, price, spon, fee);
        document.getElementById('cr-mo').textContent = fmtUSD(r.totalMonthlyNet);
        document.getElementById('cr-fees').textContent = 'Fees deducted: ' + fmtUSD(r.totalFees);
        document.getElementById('cr-yr').textContent = fmtUSD(r.totalAnnualNet);
        document.getElementById('cr-ad').textContent = fmtUSD(r.adGross);
        var adPct = r.totalMonthlyNet > 0 ? Math.round((r.adGross / r.totalMonthlyNet) * 100) : 0;
        document.getElementById('cr-ad-pct').textContent = adPct + '% of monthly net';
        UtilCharts.renderBar('chart-cr', [
          { label: 'Ad Revenue', value: r.adGross, display: fmtUSD(r.adGross), color: '#4338CA' },
          { label: 'Paid Subs (Net)', value: r.subNet, display: fmtUSD(r.subNet), color: '#047857' },
          { label: 'Sponsorships', value: r.sponsorNet, display: fmtUSD(r.sponsorNet), color: '#1D4ED8' }
        ], { ariaLabel: 'Monthly creator net revenue breakdown' });
      }
      ['cr-views','cr-rpm','cr-subs','cr-price','cr-spon','cr-fee'].forEach(function(id){
        document.getElementById(id).addEventListener('input', run);
        document.getElementById(id).addEventListener('change', run);
      });
      run();
    })();
  </script>""",
    },
    {
        "path": "en/freelance-rate-calculator.html",
        "tag": "US Freelance · High CPC",
        "tag_cls": "tag-amber",
        "card_title": "US Freelance Hourly Rate & Tax Calculator",
        "card_desc": "Reverse-engineer the exact hourly and day rate needed to hit your target take-home income after US self-employment taxes and non-billable time.",
        "title": "US Freelance Hourly Rate & Self-Employment Tax Calculator | UtilKey",
        "desc": "Calculate your required freelance hourly rate, day rate, and gross annual revenue after billable utilization, business overhead, and US self-employment taxes.",
        "body": """    <nav class="breadcrumb"><a href="/">Home</a> / <a href="/en/">Global AI &amp; Creator</a> / <span>US Freelance Rate Calculator</span></nav>
    <h1 class="page-title">US Freelance Hourly Rate &amp; Tax Calculator</h1>
    <p class="page-desc">Most solo consultants underprice by 35%+ because they divide desired salary by 2,080 hours. Factor in non-billable sales/admin hours, overhead, and self-employment taxes.</p>
    <div class="tool-grid">
      <div class="panel">
        <div class="field">
          <div class="field-head"><label for="fl-net">Target Annual Take-Home Pay (Net)</label><span id="fl-net-val" class="field-val">$100,000</span></div>
          <input id="fl-net" type="range" min="30000" max="300000" step="5000" value="100000" />
        </div>
        <div class="field">
          <div class="field-head"><label for="fl-exp">Annual Business Overhead (Software, Health, CPA)</label><span id="fl-exp-val" class="field-val">$12,000</span></div>
          <input id="fl-exp" type="range" min="0" max="60000" step="1000" value="12000" />
        </div>
        <div class="field">
          <div class="field-head"><label for="fl-hrs">Billable Hours per Week</label><span id="fl-hrs-val" class="field-val">28 hrs/wk</span></div>
          <input id="fl-hrs" type="range" min="10" max="45" step="1" value="28" />
        </div>
        <div class="field-row">
          <div>
            <label for="fl-wks" style="display:block;font-size:12px;font-weight:700;margin-bottom:6px;">Working Weeks / Year</label>
            <input id="fl-wks" type="number" min="20" max="52" step="1" value="46" />
          </div>
          <div>
            <label for="fl-tax" style="display:block;font-size:12px;font-weight:700;margin-bottom:6px;">Est. Combined Tax Rate (%)</label>
            <input id="fl-tax" type="number" min="10" max="50" step="1" value="30" />
          </div>
        </div>
      </div>
      <div>
        <div class="kpi-grid">
          <div class="kpi"><div class="kpi-label">Minimum Hourly Rate</div><div id="fl-hr" class="kpi-num c-blue">-</div><div id="fl-total-hrs" class="kpi-sub">-</div></div>
          <div class="kpi"><div class="kpi-label">Standard Day Rate (8h)</div><div id="fl-day" class="kpi-num c-emerald">-</div><div id="fl-mo" class="kpi-sub">-</div></div>
          <div class="kpi"><div class="kpi-label">Required Gross Revenue</div><div id="fl-gross" class="kpi-num c-amber">-</div><div id="fl-tax-amt" class="kpi-sub">-</div></div>
        </div>
        <div class="chart-box">
          <div class="chart-title">Where Your Gross Freelance Revenue Goes (Annual USD)</div>
          <div id="chart-fl-us" class="chart-svg-wrap"></div>
        </div>
      </div>
    </div>""",
        "article": """      <h2>The Utilization Trap: Why 25–30 Billable Hours Is Realistic</h2>
      <p>Full-time W-2 employees are paid for 2,080 hours/year including PTO, holidays, and meetings. Independent freelancers typically spend <strong>25% to 35% of their workweek on unpaid work</strong>—client discovery calls, proposals, invoicing, bookkeeping, and downtime between contracts. Assuming 28 billable hours across 46 weeks yields 1,288 billable hours per year—meaning your hourly rate must be roughly <strong>1.6x to 2.0x an equivalent W-2 hourly wage</strong> just to break even.</p>""",
        "faqs": [
            ("Why should US freelancers set aside ~30% for taxes?", "Self-employed individuals pay both employer and employee shares of Social Security & Medicare (15.3% self-employment tax on 92.35% of net profit) on top of federal and state income tax."),
            ("Should I bill hourly or use day/project rates?", "Use this hourly rate as your internal floor, then quote fixed project fees or day rates so faster execution rewards you rather than penalizing efficiency."),
            ("What expenses belong in annual overhead?", "Include self-paid health insurance premiums, software subscriptions, hardware depreciation, liability insurance, coworking/home-office allocation, and accounting fees."),
            ("How many weeks per year should I plan to work?", "Most sustainable solo practices plan 44 to 48 working weeks per year to allow for vacation, sick days, and federal holidays."),
        ],
        "script": """  <script>
    (function(){
      function run(){
        var net = +document.getElementById('fl-net').value;
        var exp = +document.getElementById('fl-exp').value;
        var hrs = +document.getElementById('fl-hrs').value;
        var wks = +document.getElementById('fl-wks').value || 46;
        var tax = +document.getElementById('fl-tax').value || 30;
        document.getElementById('fl-net-val').textContent = fmtUSD(net);
        document.getElementById('fl-exp-val').textContent = fmtUSD(exp);
        document.getElementById('fl-hrs-val').textContent = hrs + ' hrs/wk';
        var r = calcUsFreelanceRate(net, exp, hrs, wks, tax);
        document.getElementById('fl-hr').textContent = fmtUSD(r.hourlyRate) + '/hr';
        document.getElementById('fl-total-hrs').textContent = r.totalHours.toLocaleString('en-US') + ' billable hrs/yr';
        document.getElementById('fl-day').textContent = fmtUSD(r.dayRate);
        document.getElementById('fl-mo').textContent = fmtUSD(r.monthlyRevenue) + '/mo gross';
        document.getElementById('fl-gross').textContent = fmtUSD(r.requiredGrossRevenue);
        document.getElementById('fl-tax-amt').textContent = 'Tax reserve: ' + fmtUSD(r.estAnnualTaxes);
        UtilCharts.renderBar('chart-fl-us', [
          { label: 'Net Take-Home', value: r.netTarget, display: fmtUSD(r.netTarget), color: '#047857' },
          { label: 'Est. Taxes', value: r.estAnnualTaxes, display: fmtUSD(r.estAnnualTaxes), color: '#BE123C' },
          { label: 'Overhead', value: r.expenses, display: fmtUSD(r.expenses), color: '#D97706' }
        ], { ariaLabel: 'Annual freelance gross revenue allocation' });
      }
      ['fl-net','fl-exp','fl-hrs','fl-wks','fl-tax'].forEach(function(id){
        document.getElementById(id).addEventListener('input', run);
        document.getElementById(id).addEventListener('change', run);
      });
      run();
    })();
  </script>""",
    },
    {
        "path": "en/saas-mrr-churn-calculator.html",
        "tag": "B2B SaaS · High RPM",
        "tag_cls": "tag-indigo",
        "card_title": "SaaS MRR, Churn Ceiling & LTV:CAC Simulator",
        "card_desc": "Forecast 24-month MRR growth, discover your churn ceiling, and calculate LTV, CAC payback months, and annual NRR.",
        "title": "SaaS MRR Growth, Churn Ceiling & LTV:CAC Calculator | UtilKey",
        "desc": "Free interactive SaaS financial modeler for 24-month MRR projections, monthly churn ceiling, LTV:CAC ratio, CAC payback period, and Net Revenue Retention.",
        "body": """    <nav class="breadcrumb"><a href="/">Home</a> / <a href="/en/">Global AI &amp; Creator</a> / <span>SaaS MRR &amp; Churn Simulator</span></nav>
    <h1 class="page-title">SaaS MRR, Churn Ceiling &amp; LTV:CAC Simulator</h1>
    <p class="page-desc">Model how monthly logo churn and expansion revenue compound over 24 months, and see the exact MRR ceiling where churn cancels out new customer growth.</p>
    <div class="tool-grid">
      <div class="panel">
        <div class="field-row" style="margin-bottom:16px;">
          <div>
            <label for="sm-start" style="display:block;font-size:12px;font-weight:700;margin-bottom:6px;">Starting MRR ($)</label>
            <input id="sm-start" type="number" min="0" max="1000000" step="500" value="5000" />
          </div>
          <div>
            <label for="sm-add" style="display:block;font-size:12px;font-weight:700;margin-bottom:6px;">New MRR Added / Mo ($)</label>
            <input id="sm-add" type="number" min="100" max="500000" step="500" value="2500" />
          </div>
        </div>
        <div class="field">
          <div class="field-head"><label for="sm-churn">Monthly Revenue Churn (%)</label><span id="sm-churn-val" class="field-val">5.0%</span></div>
          <input id="sm-churn" type="range" min="0.5" max="20" step="0.5" value="5" />
        </div>
        <div class="field">
          <div class="field-head"><label for="sm-exp">Monthly Expansion MRR (%)</label><span id="sm-exp-val" class="field-val">1.5%</span></div>
          <input id="sm-exp" type="range" min="0" max="10" step="0.5" value="1.5" />
        </div>
        <div class="field-row">
          <div>
            <label for="sm-arpu" style="display:block;font-size:12px;font-weight:700;margin-bottom:6px;">Avg ARPU ($/mo)</label>
            <input id="sm-arpu" type="number" min="5" max="10000" step="5" value="49" />
          </div>
          <div>
            <label for="sm-cac" style="display:block;font-size:12px;font-weight:700;margin-bottom:6px;">Customer CAC ($)</label>
            <input id="sm-cac" type="number" min="1" max="50000" step="10" value="200" />
          </div>
        </div>
      </div>
      <div>
        <div class="kpi-grid">
          <div class="kpi"><div class="kpi-label">Month 24 Projected MRR</div><div id="sm-m24" class="kpi-num c-emerald">-</div><div id="sm-arr" class="kpi-sub">-</div></div>
          <div class="kpi"><div class="kpi-label">Natural MRR Ceiling</div><div id="sm-ceil" class="kpi-num c-indigo">-</div><div id="sm-nrr" class="kpi-sub">-</div></div>
          <div class="kpi"><div class="kpi-label">LTV : CAC Ratio</div><div id="sm-ratio" class="kpi-num c-blue">-</div><div id="sm-payback" class="kpi-sub">-</div></div>
        </div>
        <div class="chart-box">
          <div class="chart-title">24-Month Compounding MRR Trajectory (USD)</div>
          <div id="chart-sm" class="chart-svg-wrap"></div>
        </div>
      </div>
    </div>""",
        "article": """      <h2>Why Every SaaS Business Hits a Mathematical Churn Ceiling</h2>
      <p>If your product adds $2,500 in new MRR every month while losing 5% of existing MRR to net churn, growth automatically stalls at <code>$2,500 ÷ 0.05 = $50,000 MRR</code>. Cutting monthly churn from 5% to 2.5%—or adding 2% monthly seat expansion—instantly doubles your steady-state revenue ceiling without spending an extra dollar on ads.</p>
      <p>Explore unit economics benchmarks in our <a href="/guides/saas-churn-ltv-playbook" style="color:#1D4ED8;text-decoration:underline;">SaaS Churn Ceiling &amp; LTV:CAC Playbook</a>.</p>""",
        "faqs": [
            ("What is a healthy LTV:CAC ratio for SaaS?", "Investors and operators generally target 3:1 or higher with a CAC payback period under 12 months. Below 2:1 means paid acquisition is likely unprofitable after support and infrastructure overhead."),
            ("What happens when monthly expansion exceeds monthly churn?", "You achieve Net Negative Churn (Annual NRR > 100%). In that state there is no fixed MRR ceiling—existing cohorts grow on their own every month."),
            ("Does 5% monthly churn sound small?", "5% monthly churn compounds to 1 - (0.95)^12 = 46% annual revenue loss—meaning you have to replace nearly half your entire business every year just to stay flat."),
            ("How is simple LTV calculated here?", "LTV is modeled as ARPU divided by monthly churn rate (e.g., $49 ÷ 0.05 = $980). For gross-margin adjusted LTV, multiply by your gross margin percentage (typically 75–85% for SaaS)."),
        ],
        "script": """  <script>
    (function(){
      function run(){
        var start = +document.getElementById('sm-start').value || 0;
        var add = +document.getElementById('sm-add').value || 0;
        var ch = +document.getElementById('sm-churn').value;
        var exp = +document.getElementById('sm-exp').value;
        var arpu = +document.getElementById('sm-arpu').value || 49;
        var cac = +document.getElementById('sm-cac').value || 200;
        document.getElementById('sm-churn-val').textContent = ch.toFixed(1) + '%';
        document.getElementById('sm-exp-val').textContent = exp.toFixed(1) + '%';
        var r = calcSaasMrr(start, add, ch, exp, arpu, cac);
        document.getElementById('sm-m24').textContent = fmtUSD(r.mrr24);
        document.getElementById('sm-arr').textContent = 'ARR: ' + fmtUSD(r.arr24);
        document.getElementById('sm-ceil').textContent = Number.isFinite(r.mrrCeiling) ? fmtUSD(r.mrrCeiling) : 'Uncapped (NRR > 100%)';
        document.getElementById('sm-nrr').textContent = 'Annual NRR: ' + r.nrrAnnualPct + '%';
        var rEl = document.getElementById('sm-ratio');
        rEl.textContent = r.ltvCacRatio.toFixed(1) + 'x';
        rEl.className = 'kpi-num ' + (r.ltvCacRatio >= 3 ? 'c-emerald' : 'c-amber');
        document.getElementById('sm-payback').textContent = 'LTV ' + fmtUSD(r.ltv) + ' · Payback ' + r.paybackMonths.toFixed(1) + 'mo';
        var marks = [0, 4, 8, 12, 16, 20, 24];
        UtilCharts.renderLine('chart-sm', marks.map(function(m){ return 'M' + m; }), [
          { label: 'Projected MRR ($)', color: '#4338CA', fill: true, data: marks.map(function(m){ return r.series[m].mrr; }) }
        ], { ariaLabel: '24 month SaaS MRR projection' });
      }
      ['sm-start','sm-add','sm-churn','sm-exp','sm-arpu','sm-cac'].forEach(function(id){
        document.getElementById(id).addEventListener('input', run);
        document.getElementById(id).addEventListener('change', run);
      });
      run();
    })();
  </script>""",
    },
]
