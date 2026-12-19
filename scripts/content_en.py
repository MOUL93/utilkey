"""Global Tier-1 English FinOps Calculators (AI API Cost & SaaS MRR/Churn) — SSOT: data/rates.json."""
import json
import os

_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
with open(os.path.join(_ROOT, "data", "rates.json"), encoding="utf-8") as _f:
    _RATES_DATA = json.load(_f)

_MODEL_FIT = {
    "gpt-6-luna": "Classification, extraction, high-volume routing",
    "claude-haiku-5.5": "Low-latency agent steps &amp; structured JSON",
    "deepseek-v4.1-offpeak": "UTC 16:30–00:30 batch coding &amp; large-scale jobs",
    "deepseek-v4.1-peak": "Standard-hours high-throughput generation",
    "deepseek-v4-pro-offpeak": "Off-peak 1M-context reasoning &amp; coding (50% off Peak)",
    "gemini-3.8-flash": "Fast multimodal &amp; RAG (*shifts to $1.50/$7.50 on Jan 1, 2027)",
    "deepseek-v4-pro-peak": "Peak-hours (UTC 01:00–04:00, 06:00–10:00) deep reasoning",
    "gemini-4-hydrogen": "Gemini 4 workhorse (same $1.50/$7.50 as 2027 Flash, 95% cache hit)",
    "gpt-6.2-sol": "Flagship production reasoning &amp; software engineering",
    "claude-sonnet-5.5": "Flagship coding agents, editing &amp; synthesis",
    "gemini-4-neon": "Fast frontier engineering &amp; reasoning (1M context, 95% implicit cache)",
    "gemini-4-carbon": "Frontier long-context multimodal &amp; research workflows",
    "claude-opus-5.5": "Complex architecture &amp; high-stakes writing",
    "gpt-6.2-astra": "Deepest multi-step reasoning &amp; verification",
}


def _fmt_price(v):
    if v < 0.01:
        return f"${v:.3f}"
    if v < 0.1 and round(v, 3) != round(v, 2):
        return f"${v:.3f}"
    return f"${v:.2f}"


def _build_llm_table_rows():
    rows = []
    for m in _RATES_DATA["llmModels"]:
        star = "*" if m.get("jan2027") else ""
        fit = _MODEL_FIT.get(m["id"], m.get("tier", "General"))
        rows.append(
            f"            <tr><td>{m['name']}{star}</td><td>{m['provider']}</td>"
            f"<td>{_fmt_price(m['inputPer1M'])}</td><td>{_fmt_price(m['cachedInPer1M'])}</td>"
            f"<td>{_fmt_price(m['outputPer1M'])}</td><td>{fit}</td></tr>"
        )
    return "\n".join(rows)


EN_PAGES = [
    {
        "path": "en/ai-api-cost-calculator.html",
        "tag": "AI FinOps",
        "tag_cls": "tag-blue",
        "affiliate_key": "en_ai",
        "card_title": "LLM & AI API Token Cost Calculator",
        "card_desc": "Compare Dec 2026 & Jan 1, 2027 (Gemini 3.8 Flash 2x hike) API spend across GPT-6.2, Claude 5.5, Gemini 4 Hydrogen/Neon/Carbon, DeepSeek V4 Pro/V4.1, and custom models with caching & 50% Batch discounts.",
        "title": "LLM API Token Cost Calculator (GPT-6.2, Claude 5.5, Gemini 4, DeepSeek V4 Pro) | UtilKey",
        "desc": f"Estimate monthly and annual LLM API costs across {len(_RATES_DATA['llmModels'])} Dec 2026 models including Gemini 4 Hydrogen/Neon and DeepSeek V4 Pro, simulate the Jan 1, 2027 Gemini 3.8 Flash 2x hike, plus caching and Batch 50% OFF.",
        "body": f"""    <nav class="breadcrumb"><a href="/">Home</a> / <a href="/en/">AI &amp; SaaS FinOps</a> / <span>LLM API Cost Calculator</span></nav>
    <h1 class="page-title">LLM &amp; AI API Token Cost Calculator</h1>
    <div class="source-stamp"><span class="stamp-dot"></span><strong>Updated Dec 2026 Pricing ({len(_RATES_DATA['llmModels'])} Models)</strong> · GPT-6.2 · Claude 5.5 · Gemini 4 Hydrogen/Neon/Carbon · DeepSeek V4 Pro/V4.1 · Jan 1, 2027 Flash 2× Simulator</div>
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
          <summary>Full {len(_RATES_DATA['llmModels'])}-Model + Custom Pricing Breakdown (Monthly &amp; Annual)</summary>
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
        "article": f"""      <h2>Why Output Tokens &amp; Prompt Caching Dominate 2026–2027 LLM Bills</h2>
      <p>Across OpenAI, Anthropic, Google, and DeepSeek, <strong>output tokens cost 4x to 5x more per million tokens than standard input tokens</strong>—and up to <strong>50x to 200x more than cached input tokens</strong>. A coding agent sending an 8,000-token repository context with 75% prompt cache hits often pays more for a 1,200-token reply than for the entire prompt context. Routing routine classification and summarization to Ultra-Budget models while reserving Frontier/Max Reasoning tiers for hard steps routinely cuts monthly spend by 80–95%.</p>
      <div class="table-wrap">
        <table>
          <thead><tr><th>Model (Dec 2026 Verified)</th><th>Provider</th><th>Input / 1M</th><th>Cached In / 1M</th><th>Output / 1M</th><th>Best Production Fit</th></tr></thead>
          <tbody>
{_build_llm_table_rows()}
          </tbody>
        </table>
      </div>
      <p>Verify live list rates directly on <a href="https://openai.com/api/pricing/" target="_blank" rel="noopener noreferrer" style="color:#0052FF;text-decoration:underline;">OpenAI API Pricing</a>, <a href="https://www.anthropic.com/pricing" target="_blank" rel="noopener noreferrer" style="color:#0052FF;text-decoration:underline;">Anthropic Pricing</a>, <a href="https://ai.google.dev/gemini-api/docs/pricing" target="_blank" rel="noopener noreferrer" style="color:#0052FF;text-decoration:underline;">Google Gemini API Pricing</a>, and <a href="https://api-docs.deepseek.com/quick_start/pricing" target="_blank" rel="noopener noreferrer" style="color:#0052FF;text-decoration:underline;">DeepSeek API Pricing</a>. Read our deep dive on <a href="/guides/llm-api-pricing-and-optimization" style="color:#0052FF;text-decoration:underline;">cutting LLM API costs with prompt caching and model routing</a>.</p>""",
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

        var chartIds = ['gpt-6-luna','deepseek-v4.1-offpeak','deepseek-v4-pro-offpeak','gemini-3.8-flash','gemini-4-hydrogen','gpt-6.2-sol','gemini-4-neon','gemini-4-carbon','gpt-6.2-astra'];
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
            text: '<strong>Jan 1, 2027 Hike Simulated:</strong> Gemini 3.8 Flash jumps by <strong>+' + fmtUSD(r.flash2027Impact.deltaMonthly) + '/mo</strong> (+' + fmtUSD(r.flash2027Impact.deltaAnnual) + '/yr). Compare Gemini 4 Hydrogen ($1.50/$7.50, 95% cache hit) or DeepSeek V4 Pro Off-Peak ($0.66/$1.98) to offset the 2× step-up.',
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
        "path": "en/saas-mrr-churn-calculator.html",
        "tag": "B2B SaaS FinOps",
        "tag_cls": "tag-indigo",
        "affiliate_key": "en_saas",
        "card_title": "SaaS MRR, Churn Ceiling & LTV:CAC Simulator",
        "card_desc": "Forecast 24-month MRR growth, discover your churn ceiling, and calculate LTV, CAC payback months, and annual NRR.",
        "title": "SaaS MRR Growth, Churn Ceiling & LTV:CAC Calculator | UtilKey",
        "desc": "Free interactive SaaS financial modeler for 24-month MRR projections, monthly churn ceiling, LTV:CAC ratio, CAC payback period, and Net Revenue Retention.",
        "body": """    <nav class="breadcrumb"><a href="/">Home</a> / <a href="/en/">AI &amp; SaaS FinOps</a> / <span>SaaS MRR &amp; Churn Simulator</span></nav>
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
      var ids = ['sm-start','sm-add','sm-churn','sm-exp','sm-arpu','sm-cac'];
      UtilShare.hydrate(ids);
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
        UtilShare.sync(ids);
      }
      ids.forEach(function(id){
        document.getElementById(id).addEventListener('input', run);
        document.getElementById(id).addEventListener('change', run);
      });
      run();
    })();
  </script>""",
    },
]
