"""Global Tier-1 English High-RPM Calculators: AI API Cost, Creator Revenue, US Freelance Rate."""

EN_PAGES = [
    {
        "path": "en/ai-api-cost-calculator.html",
        "tag": "AI & Dev · High RPM",
        "tag_cls": "tag-blue",
        "card_title": "LLM & AI API Token Cost Calculator",
        "card_desc": "Compare Dec 2026 & Jan 1, 2027 (Gemini 3.8 Flash 2x hike) API spend across GPT-6.2, Claude 5.5, Gemini 4, DeepSeek V4.1, and custom models with caching & 50% Batch discounts.",
        "title": "LLM API Token Cost Calculator (GPT-6.2, Claude 5.5, Gemini 4, DeepSeek V4.1) | UtilKey",
        "desc": "Estimate monthly and annual LLM API costs across 10 Dec 2026 models, simulate the Jan 1, 2027 Gemini 3.8 Flash 2x price hike, plus prompt caching, Batch API 50% OFF, and custom pricing.",
        "body": """    <nav class="breadcrumb"><a href="/">Home</a> / <a href="/en/">Global AI &amp; Creator</a> / <span>LLM API Cost Calculator</span></nav>
    <h1 class="page-title">LLM &amp; AI API Token Cost Calculator</h1>
    <div class="source-stamp"><span class="stamp-dot"></span><strong>Updated Dec 2026 Pricing</strong> · OpenAI GPT-6.2 · Claude 5.5 · Gemini 4 · DeepSeek V4.1 · Jan 1, 2027 Gemini Flash 2× Simulator</div>
    <details class="uk-guide-bar">
      <summary>New to AI APIs? 30-Sec Guide &amp; Where to Find Your Numbers</summary>
      <ul class="uk-guide-list">
        <li><strong>Tokens:</strong> 1,000 tokens ≈ 750 English words (~1.5 pages). Not sure yet? Click one of the workload presets below to start.</li>
        <li><strong>Cache Hit %:</strong> Check your OpenAI / Anthropic / Google AI Studio Usage Dashboard (leave at 0% if you do not reuse system prompts).</li>
        <li><strong>Batch API:</strong> Turn ON only for non-realtime async pipelines (evaluations, nightly ETL, bulk translation) for a flat 50% discount.</li>
      </ul>
    </details>
    <p class="page-desc">Model your monthly and annual inference budget across OpenAI, Anthropic, Google Gemini, DeepSeek, or your own custom $/1M rates—complete with prompt caching and asynchronous Batch API discounts.</p>
    <div class="preset-row">
      <button type="button" class="preset-chip ai-preset" data-req="1500" data-in="1500" data-out="400" data-cache="30" data-batch="0">Indie Chatbot (1.5K/day)</button>
      <button type="button" class="preset-chip ai-preset" data-req="5000" data-in="8000" data-out="1200" data-cache="75" data-batch="0">Coding Agent (High Cache)</button>
      <button type="button" class="preset-chip ai-preset" data-req="15000" data-in="4000" data-out="500" data-cache="60" data-batch="0">High-Volume RAG</button>
      <button type="button" class="preset-chip ai-preset" data-req="25000" data-in="3000" data-out="600" data-cache="50" data-batch="1">Nightly Batch Pipeline (50% OFF)</button>
    </div>
    <div class="tool-grid">
      <div class="panel">
        <div class="field">
          <div class="field-head"><label for="ai-req">Daily API Requests</label><span id="ai-req-val" class="field-val">2,000 / day</span></div>
          <input id="ai-req" type="range" min="100" max="50000" step="100" value="2000" />
        </div>
        <div class="field">
          <div class="field-head"><label for="ai-in">Avg Input Tokens per Request<button type="button" class="uk-tip" data-tip="Total prompt sent to the model (system instructions + conversation history + retrieved docs). 2,000 tokens is roughly 1,500 English words or 2-3 pages of code." aria-label="Explain input tokens">?</button></label><span id="ai-in-val" class="field-val">2,000 tokens</span></div>
          <input id="ai-in" type="range" min="100" max="32000" step="100" value="2000" />
        </div>
        <div class="field">
          <div class="field-head"><label for="ai-out">Avg Output Tokens per Request<button type="button" class="uk-tip" data-tip="Tokens generated in the reply (including hidden reasoning tokens on reasoning models). Output tokens cost 4x to 5x more than input tokens." aria-label="Explain output tokens">?</button></label><span id="ai-out-val" class="field-val">500 tokens</span></div>
          <input id="ai-out" type="range" min="50" max="4000" step="50" value="500" />
        </div>
        <div class="field">
          <div class="field-head"><label for="ai-cache">Prompt Cache Hit Rate (Input)<button type="button" class="uk-tip" data-tip="Share of input tokens served from provider prompt cache (repeated system prompts or docs). Cached input tokens cost 90% to 98% less." aria-label="Explain prompt cache hit rate">?</button></label><span id="ai-cache-val" class="field-val">40%</span></div>
          <input id="ai-cache" type="range" min="0" max="90" step="5" value="40" />
        </div>
        <div class="field" style="padding:12px 14px;background:#F8FAFC;border:1px solid #E5E7EB;border-radius:10px;margin-bottom:14px;">
          <label for="ai-batch" style="display:flex;align-items:center;gap:10px;cursor:pointer;font-size:13.5px;font-weight:700;color:#111827;">
            <input id="ai-batch" type="checkbox" style="width:17px;height:17px;accent-color:#0052FF;" />
            <span>Enable Async Batch API (50% OFF Input &amp; Output)<button type="button" class="uk-tip" data-tip="Queue non-urgent jobs for 24-hour asynchronous completion at 50% off both input and output tokens on OpenAI, Anthropic, and Google Gemini." aria-label="Explain Batch API">?</button></span>
          </label>
          <p style="font-size:12px;color:#6B7280;margin:4px 0 0 27px;">Applies 24-hour asynchronous batch discount offered by OpenAI, Anthropic, and Google Gemini.</p>
        </div>
        <div class="field" style="padding:12px 14px;background:#FFFBEB;border:1px solid #FDE68A;border-radius:10px;margin-bottom:14px;">
          <label for="ai-2027" style="display:flex;align-items:center;gap:10px;cursor:pointer;font-size:13.5px;font-weight:700;color:#92400E;">
            <input id="ai-2027" type="checkbox" style="width:17px;height:17px;accent-color:#D97706;" />
            <span>Simulate Jan 1, 2027 Gemini 3.8 Flash 2× Hike ($0.75/$3.75 → $1.50/$7.50)<button type="button" class="uk-tip" data-tip="Google's introductory Dec 2026 pricing for Gemini 3.8 Flash ($0.75 input / $0.075 cached / $3.75 output per 1M tokens) doubles to $1.50 / $0.15 / $7.50 on January 1, 2027. Toggle ON to preview post-hike monthly and annual spend." aria-label="Explain Jan 1, 2027 Gemini 3.8 Flash price hike">?</button></span>
          </label>
          <p id="ai-2027-note" style="font-size:12px;color:#92400E;margin:4px 0 0 27px;">Dec 2026 promo rate active ($0.75/$3.75). Toggle ON to preview the Jan 1, 2027 2× hike.</p>
        </div>
        <div style="border-top:1px solid #E5E7EB;padding-top:14px;">
          <div style="font-size:12.5px;font-weight:700;color:#374151;margin-bottom:8px;">Custom Model Rate (Optional · USD per 1M Tokens)</div>
          <div class="field-row">
            <div>
              <label for="ai-cust-in" style="display:block;font-size:12px;font-weight:600;color:#4B5563;margin-bottom:4px;">Custom Input ($/1M)</label>
              <input id="ai-cust-in" type="number" min="0" max="200" step="0.05" value="1.50" />
            </div>
            <div>
              <label for="ai-cust-out" style="display:block;font-size:12px;font-weight:600;color:#4B5563;margin-bottom:4px;">Custom Output ($/1M)</label>
              <input id="ai-cust-out" type="number" min="0" max="500" step="0.10" value="6.00" />
            </div>
          </div>
          <p style="font-size:11.5px;color:#6B7280;margin:6px 0 0;">Set both to 0 to hide the custom model row. Uses 75% cached-input discount by default.</p>
        </div>
      </div>
      <div>
        <div class="kpi-grid">
          <div class="kpi"><div class="kpi-label">Lowest Monthly Cost</div><div id="ai-min" class="kpi-num c-emerald">-</div><div id="ai-min-name" class="kpi-sub">-</div></div>
          <div class="kpi"><div class="kpi-label">Max Reasoning Monthly</div><div id="ai-max" class="kpi-num c-rose">-</div><div id="ai-max-name" class="kpi-sub">-</div></div>
          <div class="kpi"><div class="kpi-label">Monthly Routing Savings</div><div id="ai-save" class="kpi-num c-blue">-</div><div id="ai-tokens" class="kpi-sub">-</div></div>
        </div>
        <div class="chart-box">
          <div id="ai-chart-title" class="chart-title">Estimated Monthly Spend by Model Tier (USD)</div>
          <div id="chart-ai" class="chart-svg-wrap"></div>
        </div>
        <div id="ai-next" class="uk-next-action" hidden></div>
        <details class="receipt-box" open>
          <summary>Full 10-Model + Custom Pricing Breakdown (Monthly &amp; Annual)</summary>
          <div id="ai-receipt" class="receipt-body"></div>
        </details>
        <div class="share-bar">
          <span class="share-bar-note">Parameters sync automatically to the URL</span>
          <div class="share-actions">
            <button type="button" id="uk-copy-link" class="btn btn-secondary btn-sm">Copy Share Link</button>
            <button type="button" id="uk-copy-summary" class="btn btn-dark btn-sm">Copy Cost Summary</button>
          </div>
        </div>
        <div class="boundary-box">
          <div class="boundary-col boundary-ok"><strong>✓ Included in Formula</strong>Dec 2026 list rates, optional Jan 1, 2027 Gemini 3.8 Flash 2× hike toggle ($0.75/$3.75→$1.50/$7.50), provider-specific cached input rates, 30-day monthly volume, optional 50% Async Batch API discount, custom $/1M rates</div>
          <div class="boundary-col boundary-no"><strong>✕ Not Included</strong>Long-context (&gt;200K token) surcharges, context-caching hourly storage fees ($0.50→$1.00/1M·hr on Jan 1, 2027), web search/tool grounding fees, or regional VAT/sales tax</div>
        </div>
      </div>
    </div>""",
        "article": """      <h2>Why Output Tokens &amp; Prompt Caching Dominate 2026–2027 LLM Bills</h2>
      <p>Across OpenAI, Anthropic, Google, and DeepSeek, <strong>output tokens cost 4x to 5x more per million tokens than standard input tokens</strong>—and up to <strong>50x to 200x more than cached input tokens</strong>. A coding agent sending an 8,000-token repository context with 75% prompt cache hits often pays more for a 1,200-token reply than for the entire prompt context. Routing routine classification and summarization to Ultra-Budget models (GPT-6 Luna, Claude Haiku 5.5, DeepSeek V4.1-Flash) while reserving Frontier/Max Reasoning tiers for hard steps routinely cuts monthly spend by 80–95%.</p>
      <div class="table-wrap">
        <table>
          <thead><tr><th>Model (Dec 2026 Verified)</th><th>Provider</th><th>Input / 1M</th><th>Cached In / 1M</th><th>Output / 1M</th><th>Best Production Fit</th></tr></thead>
          <tbody>
            <tr><td>GPT-6 Luna</td><td>OpenAI</td><td>$0.10</td><td>$0.01</td><td>$0.50</td><td>Classification, extraction, high-volume routing</td></tr>
            <tr><td>Claude Haiku 5.5</td><td>Anthropic</td><td>$0.10</td><td>$0.01</td><td>$0.50</td><td>Low-latency agent steps &amp; structured JSON</td></tr>
            <tr><td>DeepSeek V4.1-Flash (Off-Peak)</td><td>DeepSeek</td><td>$0.15</td><td>$0.003</td><td>$0.60</td><td>UTC 16:30–00:30 batch coding &amp; large-scale jobs</td></tr>
            <tr><td>DeepSeek V4.1-Flash (Peak)</td><td>DeepSeek</td><td>$0.30</td><td>$0.03</td><td>$1.20</td><td>Standard-hours high-throughput generation</td></tr>
            <tr><td>Gemini 3.8 Flash*</td><td>Google</td><td>$0.75</td><td>$0.075</td><td>$3.75</td><td>Fast multimodal &amp; RAG (*shifts to $1.50/$7.50 on Jan 1, 2027)</td></tr>
            <tr><td>GPT-6.2 Sol</td><td>OpenAI</td><td>$2.00</td><td>$0.10</td><td>$10.00</td><td>Flagship production reasoning &amp; software engineering</td></tr>
            <tr><td>Claude Sonnet 5.5</td><td>Anthropic</td><td>$2.00</td><td>$0.20</td><td>$10.00</td><td>Flagship coding agents, editing &amp; synthesis</td></tr>
            <tr><td>Gemini 4 Carbon</td><td>Google</td><td>$4.00</td><td>$0.20</td><td>$20.00</td><td>Frontier long-context multimodal &amp; research workflows</td></tr>
            <tr><td>Claude Opus 5.5</td><td>Anthropic</td><td>$4.00</td><td>$0.40</td><td>$20.00</td><td>Complex architecture &amp; high-stakes writing</td></tr>
            <tr><td>GPT-6.2 Astra</td><td>OpenAI</td><td>$8.00</td><td>$0.40</td><td>$40.00</td><td>Deepest multi-step reasoning &amp; verification</td></tr>
          </tbody>
        </table>
      </div>
      <p>Read our deep dive on <a href="/guides/llm-api-pricing-and-optimization" style="color:#0052FF;text-decoration:underline;">cutting LLM API costs with prompt caching and model routing</a>.</p>""",
        "faqs": [
            ("How many words is 1,000 tokens?", "In English prose, 1,000 tokens equals roughly 750 words. In Korean, Japanese, or dense source code, token density is higher (roughly 400–600 Korean syllables per 1,000 tokens)."),
            ("How does prompt caching reduce input token costs?", "When repeated system prompts, tool schemas, or reference docs stay warm in the provider's cache, cached input tokens are billed at 90% to 98% off standard input rates (for example, $0.10 vs $2.00 on GPT-6.2 Sol, or $0.003 vs $0.15 on DeepSeek V4.1-Flash Off-Peak)."),
            ("How does the Batch API 50% OFF toggle work?", "OpenAI, Anthropic, and Google Gemini offer asynchronous Batch APIs that process queued jobs within 24 hours at 50% off both input and output token rates. Enable the checkbox above to compare batch-eligible pipelines like nightly ETL, evaluations, or bulk translation."),
            ("What changes for Gemini 3.8 Flash on January 1, 2027?", "Google's introductory Dec 2026 rate for Gemini 3.8 Flash ($0.75 input / $0.075 cached / $3.75 output per 1M tokens) is scheduled to double to $1.50 input / $0.15 cached / $7.50 output on January 1, 2027. Toggle ON the Jan 1, 2027 simulator switch above to preview the exact monthly and annual impact across the chart, receipt, and shareable URL (context-caching storage also steps up from $0.50 to $1.00 per 1M tokens/hr)."),
            ("Is my usage data sent to any server?", "Never. All token calculations run instantaneously in your browser."),
        ],
        "script": """  <script>
    (function(){
      var ids = ['ai-req','ai-in','ai-out','ai-cache','ai-batch','ai-2027','ai-cust-in','ai-cust-out'];
      var lastState = null;
      UtilShare.hydrate(ids);
      function run(){
        var req = +document.getElementById('ai-req').value;
        var inTok = +document.getElementById('ai-in').value;
        var outTok = +document.getElementById('ai-out').value;
        var cache = +document.getElementById('ai-cache').value;
        var useBatch = document.getElementById('ai-batch').checked;
        var useJan2027 = document.getElementById('ai-2027').checked;
        var custIn = +document.getElementById('ai-cust-in').value || 0;
        var custOut = +document.getElementById('ai-cust-out').value || 0;
        document.getElementById('ai-req-val').textContent = req.toLocaleString('en-US') + ' / day';
        document.getElementById('ai-in-val').textContent = inTok.toLocaleString('en-US') + ' tokens';
        document.getElementById('ai-out-val').textContent = outTok.toLocaleString('en-US') + ' tokens';
        document.getElementById('ai-cache-val').textContent = cache + '%';
        var customArg = (custIn > 0 || custOut > 0) ? { name: 'Custom ($' + custIn + '/$' + custOut + ')', inputPer1M: custIn, outputPer1M: custOut } : null;
        var r = calcAiApiCost(req, inTok, outTok, cache, useBatch, customArg, useJan2027);
        lastState = { req: req, inTok: inTok, outTok: outTok, cache: cache, useBatch: useBatch, useJan2027: useJan2027, r: r };
        document.getElementById('ai-min').textContent = fmtUSD(r.cheapest.monthly);
        document.getElementById('ai-min-name').textContent = r.cheapest.name + (useBatch ? ' (Batch -50%)' : '');
        document.getElementById('ai-max').textContent = fmtUSD(r.frontier.monthly);
        document.getElementById('ai-max-name').textContent = r.frontier.name + (useBatch ? ' (Batch -50%)' : '');
        document.getElementById('ai-save').textContent = fmtUSD(r.potentialSavingsMonthly);
        document.getElementById('ai-tokens').textContent = r.totalInM.toFixed(1) + 'M in / ' + r.totalOutM.toFixed(1) + 'M out per mo';

        if (r.flash2027Impact) {
          var fNote = document.getElementById('ai-2027-note');
          if (fNote) {
            fNote.textContent = useJan2027
              ? 'Jan 1, 2027 rate active ($1.50/$7.50 · 2x). Gemini 3.8 Flash rises by +' + fmtUSD(r.flash2027Impact.deltaMonthly) + '/mo (+' + fmtUSD(r.flash2027Impact.deltaAnnual) + '/yr) vs Dec 2026.'
              : 'Dec 2026 promo rate active ($0.75/$3.75). On Jan 1, 2027, Gemini 3.8 Flash rises by +' + fmtUSD(r.flash2027Impact.deltaMonthly) + '/mo (+' + fmtUSD(r.flash2027Impact.deltaAnnual) + '/yr).';
          }
        }
        var cTitle = document.getElementById('ai-chart-title');
        if (cTitle) {
          cTitle.textContent = useJan2027
            ? 'Estimated Monthly Spend by Model Tier (USD · Jan 1, 2027 Gemini 2× Active)'
            : 'Estimated Monthly Spend by Model Tier (USD · Dec 2026 Rates)';
        }

        var chartIds = ['gpt-6-luna','deepseek-v4.1-offpeak','gemini-3.8-flash','gpt-6.2-sol','gemini-4-carbon','gpt-6.2-astra'];
        var picked = r.breakdown.filter(function(m){ return chartIds.indexOf(m.id) !== -1; });
        if (r.custom) picked.push(r.custom);
        UtilCharts.renderBar('chart-ai', picked.map(function(m){
          var lbl = m.rateChanged ? (m.name + " (Jan '27 2x)") : m.name.replace(' (Off-Peak)', ' OP');
          return { label: lbl, value: m.monthly, display: fmtUSD(m.monthly), color: m.rateChanged ? '#D97706' : m.color };
        }), { ariaLabel: 'Monthly LLM API cost comparison' });

        var rows = r.breakdown.slice();
        if (r.custom) rows.push(r.custom);
        rows.sort(function(a, b){ return a.monthly - b.monthly; });
        var html = rows.map(function(m){
          var badge = m.id === 'custom-model' ? ' [Custom]' : (' · ' + m.provider + (m.rateChanged ? ' [Jan 1, 2027 2×]' : ''));
          var deltaTag = (m.rateChanged && r.flash2027Impact) ? (' (+' + fmtUSD(r.flash2027Impact.deltaMonthly) + '/mo)') : '';
          var rowStyle = m.rateChanged ? ' style="background:#FFFBEB;border-radius:6px;padding:6px 8px;margin:2px -8px;"' : '';
          return '<div class="receipt-row"' + rowStyle + '><span>' + m.name + badge + ' ($' + m.inputPer1M.toFixed(2) + '/$' + m.outputPer1M.toFixed(2) + ')</span><strong>' + fmtUSD(m.monthly) + '/mo · ' + fmtUSD(m.annual) + '/yr' + deltaTag + '</strong></div>';
        }).join('');
        var modeLabel = (useBatch ? 'Batch 50% OFF' : 'Standard Sync') + ' · ' + (useJan2027 ? 'Jan 1, 2027 Gemini 2×' : 'Dec 2026 Rates');
        html += '<div class="receipt-row receipt-total"><span>Monthly Volume (' + modeLabel + ')</span><strong>' + r.reqMonth.toLocaleString('en-US') + ' reqs · ' + r.totalInM.toFixed(1) + 'M in / ' + r.totalOutM.toFixed(1) + 'M out</strong></div>';
        document.getElementById('ai-receipt').innerHTML = html;
        if (cache < 30 && r.totalInM >= 5) {
          var withCache = calcAiApiCost(req, inTok, outTok, 50, useBatch, null, useJan2027);
          var solNow = r.breakdown.find(function(x){ return x.id === 'gpt-6.2-sol'; });
          var solC = withCache.breakdown.find(function(x){ return x.id === 'gpt-6.2-sol'; });
          var cacheSave = solNow && solC ? (solNow.monthly - solC.monthly) : 0;
          UtilGuide.setNextAction('ai-next', {
            tone: 'info',
            text: '<strong>Quick Win:</strong> Enabling 50% Prompt Caching cuts Flagship (GPT-6.2 Sol) spend by <strong>' + fmtUSD(cacheSave) + '/mo</strong> with zero quality drop.',
            ctaLabel: 'Apply 50% Cache Hit',
            onCtaClick: function(){ document.getElementById('ai-cache').value = 50; run(); }
          });
        } else if (!useBatch && r.frontier.monthly >= 250) {
          UtilGuide.setNextAction('ai-next', {
            tone: 'warn',
            text: '<strong>High Monthly Spend:</strong> If part of your workload is offline (evals, summaries, ETL), Async Batch API cuts costs by a flat 50%.',
            ctaLabel: 'Preview Batch 50% OFF',
            onCtaClick: function(){ document.getElementById('ai-batch').checked = true; run(); }
          });
        } else if (useJan2027 && r.flash2027Impact) {
          UtilGuide.setNextAction('ai-next', {
            tone: 'warn',
            text: '<strong>Jan 1, 2027 Hike Simulated:</strong> Gemini 3.8 Flash jumps by <strong>+' + fmtUSD(r.flash2027Impact.deltaMonthly) + '/mo</strong> (+' + fmtUSD(r.flash2027Impact.deltaAnnual) + '/yr). Compare DeepSeek V4.1-Flash or boost prompt caching to offset the 2× step-up.',
            ctaLabel: 'Read Optimization Guide →',
            ctaHref: '/guides/llm-api-pricing-and-optimization'
          });
        } else {
          UtilGuide.setNextAction('ai-next', {
            tone: 'good',
            text: '<strong>Optimized Stack:</strong> Routing 80% of traffic to Ultra-Budget tiers saves up to ' + fmtUSD(r.potentialSavingsMonthly) + '/mo vs Max Reasoning.',
            ctaLabel: 'Read Optimization Guide →',
            ctaHref: '/guides/llm-api-pricing-and-optimization'
          });
        }
        UtilShare.sync(ids);
      }
      ids.forEach(function(id){
        var el = document.getElementById(id);
        el.addEventListener(el.type === 'checkbox' ? 'change' : 'input', run);
      });
      document.querySelectorAll('.ai-preset').forEach(function(b){
        b.addEventListener('click', function(){
          document.getElementById('ai-req').value = b.dataset.req;
          document.getElementById('ai-in').value = b.dataset.in;
          document.getElementById('ai-out').value = b.dataset.out;
          document.getElementById('ai-cache').value = b.dataset.cache;
          document.getElementById('ai-batch').checked = b.dataset.batch === '1';
          run();
        });
      });
      UtilShare.bindBar({
        onBeforeCopy: function(){ UtilShare.sync(ids); },
        getSummary: function(){
          if (!lastState) return '';
          var s = lastState, r = s.r;
          var flashRow = r.breakdown.find(function(x){ return x.id === 'gemini-3.8-flash'; });
          var flashLine = (s.useJan2027 && flashRow && r.flash2027Impact)
            ? ('\\n- Gemini 3.8 Flash (Jan 1, 2027 2x): ' + fmtUSD(flashRow.monthly) + '/mo (' + fmtUSD(flashRow.annual) + '/yr, +' + fmtUSD(r.flash2027Impact.deltaMonthly) + '/mo vs Dec 2026)')
            : '';
          var customLine = r.custom ? ('\\n- ' + r.custom.name + ': ' + fmtUSD(r.custom.monthly) + '/mo (' + fmtUSD(r.custom.annual) + '/yr)') : '';
          var headerTag = s.useJan2027 ? '[UtilKey Jan 2027 Projected LLM API Cost Estimate]' : '[UtilKey Dec 2026 LLM API Cost Estimate]';
          return headerTag + '\\n' +
            'Workload: ' + s.req.toLocaleString('en-US') + ' req/day, ' + s.inTok + ' in / ' + s.outTok + ' out tokens, ' + s.cache + '% cache' + (s.useBatch ? ', Batch API 50% OFF' : '') + (s.useJan2027 ? ', Gemini 3.8 Flash Jan 2027 2x' : '') + '\\n' +
            '- Lowest (' + r.cheapest.name + '): ' + fmtUSD(r.cheapest.monthly) + '/mo (' + fmtUSD(r.cheapest.annual) + '/yr)\\n' +
            '- Max Reasoning (' + r.frontier.name + '): ' + fmtUSD(r.frontier.monthly) + '/mo (' + fmtUSD(r.frontier.annual) + '/yr)' + flashLine + customLine;
        }
      });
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
          { label: 'Sponsorships', value: r.sponsorNet, display: fmtUSD(r.sponsorNet), color: '#0052FF' }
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
    <details class="uk-guide-bar">
      <summary>New to SaaS Metrics? 30-Sec Guide &amp; Where to Find Your Numbers</summary>
      <ul class="uk-guide-list">
        <li><strong>MRR &amp; Churn %:</strong> Export directly from Stripe Billing Analytics, Paddle, or ChartMogul (pre-launch? Keep the $5K default to test scenarios).</li>
        <li><strong>ARPU &amp; CAC:</strong> ARPU = Monthly Revenue ÷ Active Customers; CAC = Monthly Sales &amp; Ad Spend ÷ New Customers Added.</li>
        <li><strong>Healthy Target:</strong> Aim for LTV:CAC ≥ 3.0x and CAC payback under 12 months.</li>
      </ul>
    </details>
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
          <div class="field-head"><label for="sm-churn">Monthly Revenue Churn (%)<button type="button" class="uk-tip" data-tip="% of existing MRR lost to cancellations or downgrades each month. Even 5% monthly churn compounds to 46% annual revenue loss." aria-label="Explain monthly churn">?</button></label><span id="sm-churn-val" class="field-val">5.0%</span></div>
          <input id="sm-churn" type="range" min="0.5" max="20" step="0.5" value="5" />
        </div>
        <div class="field">
          <div class="field-head"><label for="sm-exp">Monthly Expansion MRR (%)<button type="button" class="uk-tip" data-tip="Extra revenue from existing customers upgrading plans or adding seats. When Expansion exceeds Churn, you reach Net Negative Churn." aria-label="Explain expansion MRR">?</button></label><span id="sm-exp-val" class="field-val">1.5%</span></div>
          <input id="sm-exp" type="range" min="0" max="10" step="0.5" value="1.5" />
        </div>
        <div class="field-row">
          <div>
            <label for="sm-arpu" style="display:block;font-size:12px;font-weight:700;margin-bottom:6px;">Avg ARPU ($/mo)<button type="button" class="uk-tip" data-tip="Average Revenue Per User per month (Total MRR divided by active paying accounts)." aria-label="Explain ARPU">?</button></label>
            <input id="sm-arpu" type="number" min="5" max="10000" step="5" value="49" />
          </div>
          <div>
            <label for="sm-cac" style="display:block;font-size:12px;font-weight:700;margin-bottom:6px;">Customer CAC ($)<button type="button" class="uk-tip" data-tip="Customer Acquisition Cost: total marketing + sales spend divided by new paying customers acquired in the same period." aria-label="Explain CAC">?</button></label>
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
        <div id="sm-next" class="uk-next-action" hidden></div>
      </div>
    </div>""",
        "article": """      <h2>Why Every SaaS Business Hits a Mathematical Churn Ceiling</h2>
      <p>If your product adds $2,500 in new MRR every month while losing 5% of existing MRR to net churn, growth automatically stalls at <code>$2,500 ÷ 0.05 = $50,000 MRR</code>. Cutting monthly churn from 5% to 2.5%—or adding 2% monthly seat expansion—instantly doubles your steady-state revenue ceiling without spending an extra dollar on ads.</p>
      <p>Explore unit economics benchmarks in our <a href="/guides/saas-churn-ltv-playbook" style="color:#0052FF;text-decoration:underline;">SaaS Churn Ceiling &amp; LTV:CAC Playbook</a>.</p>""",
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
        if (ch >= 5) {
          var halfCh = Math.max(0.5, +(ch / 2).toFixed(1));
          UtilGuide.setNextAction('sm-next', {
            tone: 'warn',
            text: '<strong>Churn Ceiling Alert:</strong> At ' + ch.toFixed(1) + '% monthly churn, growth stalls near ' + (Number.isFinite(r.mrrCeiling) ? fmtUSD(r.mrrCeiling) : 'high scale') + '. See what happens if you cut churn in half.',
            ctaLabel: 'Simulate ' + halfCh + '% Churn',
            onCtaClick: function(){ document.getElementById('sm-churn').value = halfCh; run(); }
          });
        } else if (r.ltvCacRatio < 3) {
          UtilGuide.setNextAction('sm-next', {
            tone: 'warn',
            text: '<strong>Unit Economics Warning:</strong> LTV:CAC is ' + r.ltvCacRatio.toFixed(1) + 'x (below 3.0x target). Raise ARPU via annual plans or trim paid CAC before scaling ads.',
            ctaLabel: 'Read LTV:CAC Playbook →',
            ctaHref: '/guides/saas-churn-ltv-playbook'
          });
        } else {
          UtilGuide.setNextAction('sm-next', {
            tone: 'good',
            text: '<strong>Healthy SaaS Engine:</strong> LTV:CAC is ' + r.ltvCacRatio.toFixed(1) + 'x with ' + r.paybackMonths.toFixed(1) + '-month payback. Focus on expansion MRR to lift NRR above 100%.',
            ctaLabel: 'Read SaaS Playbook →',
            ctaHref: '/guides/saas-churn-ltv-playbook'
          });
        }
      }
      ['sm-start','sm-add','sm-churn','sm-exp','sm-arpu','sm-cac'].forEach(function(id){
        document.getElementById(id).addEventListener('input', run);
        document.getElementById(id).addEventListener('change', run);
      });
      run();
    })();
  </script>""",
    },
    {
        "path": "en/us-mortgage-extra-payment.html",
        "tag": "US Finance · Top CPC",
        "tag_cls": "tag-emerald",
        "card_title": "US Mortgage & Extra Principal Payoff Calculator",
        "card_desc": "See how much total interest and how many years you shave off a 15- or 30-year US mortgage by adding extra monthly principal payments.",
        "title": "US Mortgage & Extra Payment Payoff Calculator | UtilKey",
        "desc": "Calculate monthly mortgage P&I payment, total interest saved, and years eliminated by making extra monthly principal payments on a US home loan.",
        "body": """    <nav class="breadcrumb"><a href="/">Home</a> / <a href="/en/">Global AI &amp; SaaS</a> / <span>US Mortgage Payoff Calculator</span></nav>
    <h1 class="page-title">US Mortgage &amp; Extra Principal Payoff Calculator</h1>
    <details class="uk-guide-bar">
      <summary>First Time Calculating? 30-Sec Guide &amp; Where to Find Your Numbers</summary>
      <ul class="uk-guide-list">
        <li><strong>Loan Amount &amp; APR:</strong> Check Page 1 of your Closing Disclosure or your lender portal's current Principal Balance and Note Rate.</li>
        <li><strong>P&amp;I Only:</strong> Results reflect Principal &amp; Interest (excluding property tax &amp; homeowners insurance escrow).</li>
        <li><strong>Servicer Tip:</strong> When making extra payments, always select <strong>"Apply to Principal Only"</strong> so the lender does not just pre-pay next month's interest.</li>
      </ul>
    </details>
    <p class="page-desc">On a 30-year fixed mortgage, early payments are heavily front-loaded with interest. Adding even $200–$400/month toward principal can save tens of thousands of dollars and eliminate years of debt.</p>
    <div class="tool-grid">
      <div class="panel">
        <div class="field">
          <div class="field-head"><label for="mg-loan">Mortgage Loan Amount</label><span id="mg-loan-val" class="field-val">$400,000</span></div>
          <input id="mg-loan" type="range" min="50000" max="1500000" step="10000" value="400000" />
        </div>
        <div class="field-row" style="margin-bottom:16px;">
          <div>
            <label for="mg-rate" style="display:block;font-size:12px;font-weight:700;margin-bottom:6px;">Annual Interest Rate (%)</label>
            <input id="mg-rate" type="number" min="1" max="12" step="0.1" value="6.5" />
          </div>
          <div>
            <label for="mg-term" style="display:block;font-size:12px;font-weight:700;margin-bottom:6px;">Loan Term</label>
            <select id="mg-term"><option value="30" selected>30 Years</option><option value="20">20 Years</option><option value="15">15 Years</option></select>
          </div>
        </div>
        <div class="field">
          <div class="field-head"><label for="mg-extra">Extra Monthly Principal Payment<button type="button" class="uk-tip" data-tip="Additional dollars paid straight toward loan principal every month on top of your required P&I payment. Every extra dollar earns a guaranteed risk-free return equal to your mortgage APR." aria-label="Explain extra monthly principal">?</button></label><span id="mg-extra-val" class="field-val">$300 / mo</span></div>
          <input id="mg-extra" type="range" min="0" max="3000" step="50" value="300" />
        </div>
      </div>
      <div>
        <div class="kpi-grid">
          <div class="kpi"><div class="kpi-label">Base Monthly P&amp;I</div><div id="mg-pmt" class="kpi-num c-blue">-</div><div id="mg-payoff" class="kpi-sub">-</div></div>
          <div class="kpi"><div class="kpi-label">Total Interest Saved</div><div id="mg-save" class="kpi-num c-emerald">-</div><div id="mg-base-int" class="kpi-sub">-</div></div>
          <div class="kpi"><div class="kpi-label">Time Shaved Off Loan</div><div id="mg-time" class="kpi-num c-indigo">-</div><div class="kpi-sub">Debt-free faster</div></div>
        </div>
        <div class="chart-box">
          <div class="chart-title">Total Lifetime Interest: Standard vs Extra Payment (USD)</div>
          <div id="chart-mg" class="chart-svg-wrap"></div>
        </div>
        <div id="mg-next" class="uk-next-action" hidden></div>
      </div>
    </div>""",
        "article": """      <h2>Why Extra Principal Payments Work Like a Guaranteed Risk-Free Return</h2>
      <p>Every extra dollar paid directly toward mortgage principal immediately stops accruing interest at your mortgage APR for every remaining month of the loan. On a $400,000 mortgage at 6.5% over 30 years, adding just <strong>$300/month</strong> saves over <strong>$120,000 in lifetime interest</strong> and pays off the home more than 6 years early. Read our full <a href="/guides/us-mortgage-extra-payment-strategy" style="color:#0052FF;text-decoration:underline;">US Mortgage Extra Principal vs Investing Guide</a>.</p>""",
        "faqs": [
            ("Do I need to tell my lender to apply extra payments to principal?", "Yes. Always verify in your servicer's portal that extra payments are marked 'Principal Only' rather than advancing next month's scheduled payment."),
            ("Does this calculator include property tax and homeowners insurance (escrow)?", "This calculator models Principal & Interest (P&I) so you can see pure amortization savings clearly. Add your local property tax and insurance separately to estimate full PITI."),
            ("Is paying extra principal better than investing in an S&P 500 index fund?", "Paying off a 6.5%–7% mortgage delivers a guaranteed, tax-free equivalent return of 6.5%–7%. If your mortgage rate is under 4%, long-term investing historically beats prepayment."),
            ("Are there prepayment penalties on standard US residential mortgages?", "Almost all standard conforming Fannie Mae / Freddie Mac and FHA mortgages carry zero prepayment penalty, though you should always confirm in your Closing Disclosure."),
        ],
        "script": """  <script>
    (function(){
      function run(){
        var loan = +document.getElementById('mg-loan').value;
        var rate = +document.getElementById('mg-rate').value || 6.5;
        var term = +document.getElementById('mg-term').value;
        var extra = +document.getElementById('mg-extra').value;
        document.getElementById('mg-loan-val').textContent = fmtUSD(loan);
        document.getElementById('mg-extra-val').textContent = fmtUSD(extra) + ' / mo';
        var r = calcUsMortgage(loan, rate, term, extra);
        document.getElementById('mg-pmt').textContent = fmtUSD(r.basePmt);
        document.getElementById('mg-payoff').textContent = 'New payoff: ' + r.payoffYears + ' yrs';
        document.getElementById('mg-save').textContent = fmtUSD(r.interestSaved);
        document.getElementById('mg-base-int').textContent = 'Base interest: ' + fmtUSD(r.baseTotalInterest);
        document.getElementById('mg-time').textContent = r.yearsSaved + ' yrs (' + r.monthsSaved + ' mo)';
        UtilCharts.renderBar('chart-mg', [
          { label: 'Standard Interest', value: r.baseTotalInterest, display: fmtUSD(r.baseTotalInterest), color: '#94A3B8' },
          { label: 'With Extra Principal', value: r.totalInterestExtra, display: fmtUSD(r.totalInterestExtra), color: '#047857' }
        ], { ariaLabel: 'Lifetime mortgage interest comparison' });
        if (extra === 0) {
          UtilGuide.setNextAction('mg-next', {
            tone: 'info',
            text: '<strong>See the Impact:</strong> Adding even $250/month toward principal immediately cuts years and tens of thousands in interest.',
            ctaLabel: 'Try +$250/mo Principal',
            onCtaClick: function(){ document.getElementById('mg-extra').value = 250; run(); }
          });
        } else {
          UtilGuide.setNextAction('mg-next', {
            tone: 'good',
            text: '<strong>Next Step:</strong> Paying +' + fmtUSD(extra) + '/mo saves <strong>' + fmtUSD(r.interestSaved) + '</strong> (' + r.yearsSaved + ' yrs faster). Confirm your servicer applies it to <strong>Principal Only</strong>.',
            ctaLabel: 'Extra Principal vs Investing →',
            ctaHref: '/guides/us-mortgage-extra-payment-strategy'
          });
        }
      }
      ['mg-loan','mg-rate','mg-term','mg-extra'].forEach(function(id){
        document.getElementById(id).addEventListener('input', run);
        document.getElementById(id).addEventListener('change', run);
      });
      run();
    })();
  </script>""",
    },
    {
        "path": "en/compound-interest-fire.html",
        "tag": "FIRE & Investing",
        "tag_cls": "tag-blue",
        "card_title": "Compound Interest & FIRE Retirement Calculator",
        "card_desc": "Project long-term portfolio growth, compare contributions vs compound earnings, and calculate your exact 4% rule FIRE independence year.",
        "title": "Compound Interest & FIRE (4% Rule) Retirement Calculator | UtilKey",
        "desc": "Interactive compound interest and Financial Independence (FIRE) calculator with 4% safe withdrawal target, annual contribution curve, and monthly passive income.",
        "body": """    <nav class="breadcrumb"><a href="/">Home</a> / <a href="/en/">Global AI &amp; SaaS</a> / <span>Compound Interest &amp; FIRE Calculator</span></nav>
    <h1 class="page-title">Compound Interest &amp; FIRE Retirement Calculator</h1>
    <p class="page-desc">Visualize how consistent monthly investing compounds over decades and find the exact year your portfolio crosses the 25x Annual Expenses (4% Rule) Financial Independence threshold.</p>
    <div class="tool-grid">
      <div class="panel">
        <div class="field-row" style="margin-bottom:16px;">
          <div>
            <label for="fi-init" style="display:block;font-size:12px;font-weight:700;margin-bottom:6px;">Starting Portfolio ($)</label>
            <input id="fi-init" type="number" min="0" max="5000000" step="5000" value="30000" />
          </div>
          <div>
            <label for="fi-mo" style="display:block;font-size:12px;font-weight:700;margin-bottom:6px;">Monthly Investment ($)</label>
            <input id="fi-mo" type="number" min="0" max="50000" step="100" value="1500" />
          </div>
        </div>
        <div class="field">
          <div class="field-head"><label for="fi-ret">Expected Annual Return (Real or Nominal %)</label><span id="fi-ret-val" class="field-val">7.5%</span></div>
          <input id="fi-ret" type="range" min="1" max="15" step="0.5" value="7.5" />
        </div>
        <div class="field">
          <div class="field-head"><label for="fi-yrs">Investment Horizon</label><span id="fi-yrs-val" class="field-val">25 years</span></div>
          <input id="fi-yrs" type="range" min="5" max="45" step="1" value="25" />
        </div>
        <div class="field">
          <div class="field-head"><label for="fi-spend">Target Annual Retirement Spending ($)</label><span id="fi-spend-val" class="field-val">$60,000 / yr</span></div>
          <input id="fi-spend" type="range" min="20000" max="200000" step="5000" value="60000" />
        </div>
      </div>
      <div>
        <div class="kpi-grid">
          <div class="kpi"><div class="kpi-label">Projected Final Balance</div><div id="fi-final" class="kpi-num c-emerald">-</div><div id="fi-gain" class="kpi-sub">-</div></div>
          <div class="kpi"><div class="kpi-label">4% Safe Monthly Income</div><div id="fi-safe" class="kpi-num c-blue">-</div><div id="fi-target" class="kpi-sub">-</div></div>
          <div class="kpi"><div class="kpi-label">FIRE Independence Year</div><div id="fi-yr" class="kpi-num c-indigo">-</div><div class="kpi-sub">25x annual expenses rule</div></div>
        </div>
        <div class="chart-box">
          <div class="chart-title">Portfolio Growth vs Total Cash Contributed ($K)</div>
          <div id="chart-fi" class="chart-svg-wrap"></div>
        </div>
      </div>
    </div>""",
        "article": """      <h2>How the 4% Safe Withdrawal Rule Defines Your FIRE Number</h2>
      <p>Derived from the Trinity Study, the <strong>4% Rule</strong> estimates that withdrawing 4% of a diversified stock-and-bond portfolio in Year 1 (adjusted for inflation thereafter) has historically sustained a 30-year retirement. That means your <strong>FIRE target equals 25× your annual living expenses</strong> (e.g., $60,000/yr × 25 = $1,500,000). Using an inflation-adjusted ("real") return assumption of 6.5%–7.5% keeps future projections in today's purchasing power.</p>""",
        "faqs": [
            ("Should I use 7% or 10% for expected annual return?", "US equities have averaged roughly 10% nominally before inflation and ~7% in real (inflation-adjusted) terms. Using 7% lets you read final balances in today's dollars."),
            ("What if I want to retire early for 40–50 years instead of 30?", "Many early retirees use a more conservative 3.5% withdrawal rate (28.6x annual expenses) for horizons longer than 30 years."),
            ("How is compound interest compounded in this calculator?", "Returns are compounded monthly alongside your monthly contributions, mirroring automated monthly ETF or 401(k) investing."),
            ("Does this include capital gains taxes?", "No—projections are pre-tax. Utilizing tax-advantaged accounts like Roth IRA, 401(k), or HSA minimizes tax drag on compounding."),
        ],
        "script": """  <script>
    (function(){
      function run(){
        var init = +document.getElementById('fi-init').value || 0;
        var mo = +document.getElementById('fi-mo').value || 0;
        var ret = +document.getElementById('fi-ret').value;
        var yrs = +document.getElementById('fi-yrs').value;
        var spend = +document.getElementById('fi-spend').value;
        document.getElementById('fi-ret-val').textContent = ret.toFixed(1) + '%';
        document.getElementById('fi-yrs-val').textContent = yrs + ' years';
        document.getElementById('fi-spend-val').textContent = fmtUSD(spend) + ' / yr';
        var r = calcCompoundFire(init, mo, ret, yrs, spend);
        document.getElementById('fi-final').textContent = fmtUSD(r.finalBal);
        document.getElementById('fi-gain').textContent = 'Compound gains: ' + fmtUSD(r.totalInterest);
        document.getElementById('fi-safe').textContent = fmtUSD(r.safeMonthlyIncome) + '/mo';
        document.getElementById('fi-target').textContent = 'FIRE target: ' + fmtUSD(r.fireTarget);
        document.getElementById('fi-yr').textContent = r.fireYear !== null ? ('Year ' + r.fireYear) : ('>' + yrs + ' yrs');
        var pts = [];
        var steps = Math.min(7, r.milestones.length);
        for (var i = 0; i < steps; i++) {
          var idx = Math.round((i * (r.milestones.length - 1)) / Math.max(1, steps - 1));
          pts.push(r.milestones[idx]);
        }
        UtilCharts.renderLine('chart-fi', pts.map(function(x){ return 'Y' + x.year; }), [
          { label: 'Total Balance ($K)', color: '#047857', fill: true, data: pts.map(function(x){ return Math.round(x.balance/1000); }) },
          { label: 'Contributed ($K)', color: '#94A3B8', data: pts.map(function(x){ return Math.round(x.contributed/1000); }) }
        ], { ariaLabel: 'Compound interest portfolio growth' });
      }
      ['fi-init','fi-mo','fi-ret','fi-yrs','fi-spend'].forEach(function(id){
        document.getElementById(id).addEventListener('input', run);
        document.getElementById(id).addEventListener('change', run);
      });
      run();
    })();
  </script>""",
    },
]
