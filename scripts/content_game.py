"""Game Probability & Economy Calculators (Korean + Global English Friendly)."""

GAME_PAGES = [
    {
        "path": "game/gacha-pity-calculator.html",
        "tag": "가챠 확률 · 원신/스타레일/명조",
        "tag_cls": "tag-indigo",
        "card_title": "가챠 천장·픽업 확률 & 과금 계산기 (Gacha Pity)",
        "card_desc": "원신·스타레일·명조·ZZZ·블루아카·니케 프리셋 지원! 현재 스택·확천 여부·보유 뽑기 수로 픽업 획득 확률과 필요 과금액을 정밀 마르코프 DP로 계산합니다.",
        "title": "가챠 천장·픽업 확률 & 과금 계산기 (원신·스타레일·명조·ZZZ) | UtilKey",
        "desc": "소프트 천장과 50:50 반천장 규칙을 반영한 정확한 가챠 누적 획득 확률 및 천장 부족분 과금액 계산기. Gacha Pity & Pull Probability Calculator.",
        "body": """    <nav class="breadcrumb"><a href="/">홈</a> / <a href="/game/">게임 확률 도구</a> / <span>가챠 천장·확률 계산기</span></nav>
    <h1 class="page-title">가챠 천장·픽업 확률 &amp; 과금 시뮬레이터 (Gacha Pity)</h1>
    <p class="page-desc">단순 근사치가 아닌 정확한 마르코프 확률 계산(Markov DP)으로 소프트 천장 구간과 50:50 반천장·확천장 상태를 반영해 보유 뽑기 내 픽업 성공 확률을 계산합니다.</p>
    <div class="tool-grid">
      <div class="panel">
        <div class="field">
          <label for="gp-preset" style="display:block;font-size:13px;font-weight:700;margin-bottom:6px;">게임 프리셋 (Game Preset)</label>
          <select id="gp-preset">
            <option value="genshin" selected>원신 / 붕괴:스타레일 / ZZZ (0.6%, 74 소프트, 90천장, 50:50)</option>
            <option value="wuwa">명조 Wuthering Waves (0.8%, 66 소프트, 80천장, 50:50)</option>
            <option value="blue">블루 아카이브 (픽업 0.7%, 200연 천장 교환)</option>
            <option value="nikke">승리의 여신: 니케 (픽업 2.0%, 200 골드마일리지)</option>
          </select>
        </div>
        <div class="field-row" style="margin-bottom:16px;">
          <div>
            <label for="gp-pity" style="display:block;font-size:12px;font-weight:700;margin-bottom:6px;">현재 누적 스택 (Current Pity)</label>
            <input id="gp-pity" type="number" min="0" max="199" value="20" />
          </div>
          <div>
            <label for="gp-guar" style="display:block;font-size:12px;font-weight:700;margin-bottom:6px;">픽뚫 확정 여부 (50:50)</label>
            <select id="gp-guar"><option value="no" selected>반천장 (50:50 상태)</option><option value="yes">확천장 (다음 5성 픽업 확정)</option></select>
          </div>
        </div>
        <div class="field">
          <div class="field-head"><label for="gp-pulls">보유 뽑기 횟수 (Available Pulls)</label><span id="gp-pulls-val" class="field-val">90회</span></div>
          <input id="gp-pulls" type="range" min="1" max="240" step="1" value="90" />
        </div>
        <div class="field">
          <div class="field-head"><label for="gp-cost">1뽑당 환산 현금 (원 · 깡트럭 기준)</label><span id="gp-cost-val" class="field-val">2,450원</span></div>
          <input id="gp-cost" type="number" min="0" max="20000" step="50" value="2450" />
        </div>
      </div>
      <div>
        <div class="kpi-grid">
          <div class="kpi"><div class="kpi-label">보유 뽑기 내 픽업 성공 확률</div><div id="gp-prob" class="kpi-num c-emerald">-</div><div id="gp-5075" class="kpi-sub">-</div></div>
          <div class="kpi"><div class="kpi-label">100% 확정 필요 뽑기 (최악)</div><div id="gp-max" class="kpi-num c-indigo">-</div><div id="gp-short" class="kpi-sub">-</div></div>
          <div class="kpi"><div class="kpi-label">확정 부족분 예상 과금액</div><div id="gp-cash" class="kpi-num c-rose">-</div><div id="gp-total-cash" class="kpi-sub">-</div></div>
        </div>
        <div class="chart-box">
          <div class="chart-title">뽑기 횟수별 픽업 캐릭터 획득 누적 확률 (%)</div>
          <div id="chart-gp" class="chart-svg-wrap"></div>
        </div>
      </div>
    </div>""",
        "article": """      <h2>소프트 천장(Soft Pity)을 반영해야 실제 확률이 보이는 이유</h2>
      <p>원신·붕괴: 스타레일·젠레스 존 제로의 기본 5성 확률은 0.6%로 표기되지만, <strong>74연차부터 매 뽑기마다 확률이 약 6%씩 급상승하는 소프트 천장</strong> 구간이 작동합니다(명조는 66연차부터 약 7%씩 상승). 따라서 실제 5성 획득의 대부분은 90연이 아니라 <strong>75~82연 구간</strong>에서 집중 발생합니다.</p>
      <p>자세한 소프트 천장·반천장 수학적 원리는 <a href="/guides/gacha-pity-math-explained" style="color:#1D4ED8;text-decoration:underline;">가챠 소프트 천장과 50:50 확률 원리 가이드</a>에서 확인하세요.</p>""",
        "faqs": [
            ("보유 뽑기 90회로 원신 반천장 픽업을 먹을 확률은 정확히 얼마인가요?", "0스택 반천장 기준 90회 이내 5성은 100% 나오지만 50:50을 뚫어야 하므로, 90회 시점 누적 픽업 성공 확률은 약 53~56%입니다(50:50 실패 후 남은 소수 뽑기에서 2차 조기 획득 포함)."),
            ("블루 아카이브와 니케는 왜 반천장 옵션이 영향이 없나요?", "블루 아카이브(200 모집 포인트)와 니케(200 골드 마일리지)는 50:50 픽뚫 후 확천장 구조가 아니라, 매 뽑기 독립 픽업 확률 + 200회 도달 시 확정 교환 구조이기 때문입니다."),
            ("1뽑당 현금 환산액은 어떻게 설정하면 되나요?", "월정액·패스만 구매하면 1뽑당 약 300~500원, 초회 2배 보너스는 약 1,200원, 일반 최고액 패키지(깡트럭) 기준은 약 2,400~2,600원 수준으로 입력하면 현실적인 과금 예산이 나옵니다."),
            ("입력한 스택이나 과금 정보는 저장되나요?", "아니요. 모든 확률 계산은 100% 브라우저에서 즉시 계산되며 서버로 전송되지 않습니다."),
        ],
        "script": """  <script>
    (function(){
      var presetEl = document.getElementById('gp-preset');
      var costEl = document.getElementById('gp-cost');
      presetEl.addEventListener('change', function(){
        var pr = GACHA_PRESETS[presetEl.value];
        if (pr) costEl.value = pr.costPerPullKrw;
      });
      function run(){
        var pk = presetEl.value;
        var pity = +document.getElementById('gp-pity').value || 0;
        var guar = document.getElementById('gp-guar').value === 'yes';
        var pulls = +document.getElementById('gp-pulls').value;
        var cost = +costEl.value || 0;
        document.getElementById('gp-pulls-val').textContent = pulls + '회';
        document.getElementById('gp-cost-val').textContent = cost.toLocaleString('ko-KR') + '원';
        var r = calcGachaPity(pk, pity, guar, pulls, cost);
        document.getElementById('gp-prob').textContent = r.probAtAvailablePct.toFixed(1) + '%';
        document.getElementById('gp-5075').textContent = '50%: ' + r.pullsFor50 + '회 · 90%: ' + r.pullsFor90 + '회';
        document.getElementById('gp-max').textContent = r.maxNeededFor100 + '회';
        document.getElementById('gp-short').textContent = r.shortfallFor100 > 0 ? ('확정까지 ' + r.shortfallFor100 + '회 부족') : '보유 뽑기로 확정 가능!';
        document.getElementById('gp-cash').textContent = r.estShortfallCostKrw.toLocaleString('ko-KR') + '원';
        document.getElementById('gp-total-cash').textContent = '전체 확정가 ' + r.estCostFor100Krw.toLocaleString('ko-KR') + '원';
        // Sample 7 evenly spaced points on curve
        var c = r.curve;
        var pts = [];
        var steps = Math.min(7, c.length);
        for (var i = 0; i < steps; i++) {
          var idx = Math.round((i * (c.length - 1)) / Math.max(1, steps - 1));
          pts.push(c[idx]);
        }
        UtilCharts.renderLine('chart-gp', pts.map(function(x){ return x.pull + '회'; }), [
          { label: '픽업 누적 확률(%)', color: '#4338CA', fill: true, data: pts.map(function(x){ return x.probPct; }) }
        ], { ariaLabel: '가챠 뽑기 횟수별 누적 확률' });
      }
      ['gp-preset','gp-pity','gp-guar','gp-pulls','gp-cost'].forEach(function(id){
        document.getElementById(id).addEventListener('input', run);
        document.getElementById(id).addEventListener('change', run);
      });
      run();
    })();
  </script>""",
    },
    {
        "path": "game/enhancement-probability.html",
        "tag": "RPG 강화 · 기댓값",
        "tag_cls": "tag-rose",
        "card_title": "RPG 강화·합성 확률 & 억까(상위 10%) 비용 계산기",
        "card_desc": "강화 성공률(%)과 시도 횟수를 입력하면 성공 확률, 평균 기댓값, 상위 10% 불운(억까) 시 필요한 시도 수와 총 재화 비용을 계산합니다.",
        "title": "RPG 게임 강화·합성 확률 & 기댓값 비용 계산기 | UtilKey",
        "desc": "메이플·로스트아크·던파·스팀 RPG 강화 확률(0.1%~90%) 기준 N회 시도 성공 확률, 기댓값, 90%·99% 안전 시도 횟수와 비용을 계산합니다.",
        "body": """    <nav class="breadcrumb"><a href="/">홈</a> / <a href="/game/">게임 확률 도구</a> / <span>강화·합성 확률 계산기</span></nav>
    <h1 class="page-title">RPG 강화·합성 확률 &amp; 기댓값 비용 계산기</h1>
    <p class="page-desc">성공 확률이 5%라고 해서 20번 누르면 무조건 붙는 게 아닙니다(20번 눌러도 실패 확률 35.8%!). 평균 기댓값과 '억까(상위 10% 불운)' 대비 안전 예산을 미리 확인하세요.</p>
    <div class="tool-grid">
      <div class="panel">
        <div class="field">
          <div class="field-head"><label for="ep-rate">1회 강화·합성 성공 확률 (%)</label><span id="ep-rate-val" class="field-val">5.0%</span></div>
          <input id="ep-rate" type="number" min="0.05" max="100" step="0.1" value="5" />
        </div>
        <div class="field">
          <div class="field-head"><label for="ep-n">목표 시도 횟수 (Attempts)</label><span id="ep-n-val" class="field-val">20회</span></div>
          <input id="ep-n" type="range" min="1" max="300" step="1" value="20" />
        </div>
        <div class="field">
          <div class="field-head"><label for="ep-cost">1회 시도 비용 (골드 / 원)</label><span id="ep-cost-val" class="field-val">10,000</span></div>
          <input id="ep-cost" type="number" min="0" max="100000000" step="1000" value="10000" />
        </div>
      </div>
      <div>
        <div class="kpi-grid">
          <div class="kpi"><div class="kpi-label">N회 내 최소 1회 성공 확률</div><div id="ep-prob" class="kpi-num c-emerald">-</div><div id="ep-fail" class="kpi-sub">-</div></div>
          <div class="kpi"><div class="kpi-label">평균 기댓값 시도 / 비용</div><div id="ep-exp" class="kpi-num c-blue">-</div><div id="ep-exp-cost" class="kpi-sub">-</div></div>
          <div class="kpi"><div class="kpi-label">상위 10% 억까 (90% 컷)</div><div id="ep-90" class="kpi-num c-rose">-</div><div id="ep-90-cost" class="kpi-sub">-</div></div>
        </div>
        <div class="chart-box">
          <div class="chart-title">확률 구간별 필요 시도 횟수 비교 (중앙값 50% vs 평균 vs 90% vs 99%)</div>
          <div id="chart-ep" class="chart-svg-wrap"></div>
        </div>
      </div>
    </div>""",
        "article": """      <h2>1/p 기댓값만 믿고 강화를 눌렀다가 파산하는 수학적 이유</h2>
      <p>성공 확률이 <em>p</em>인 독립 시행을 기댓값 횟수인 <em>1/p</em>번 시도했을 때, 최소 한 번이라도 성공할 확률은 <em>1 − (1 − p)<sup>1/p</sup></em>로 <strong>항상 약 63.2%</strong>에 불과합니다. 나머지 <strong>36.8%의 유저는 평균 비용을 다 쓰고도 실패</strong>합니다. 천장(장인의 기운 등)이 없는 강화에 도전할 때는 기댓값의 약 <strong>2.3배(90% 컷)</strong>를 안전 예산으로 잡아야 멘탈과 재화를 지킬 수 있습니다.</p>""",
        "faqs": [
            ("확률 1% 강화를 100번 누르면 성공 확률이 100% 아닌가요?", "아닙니다. 1% 독립 시행을 100번 시도하면 성공 확률은 1 - (0.99)^100 = 63.4%이며, 100명 중 약 36~37명은 100번 다 실패합니다."),
            ("90% 안전 컷(상위 10% 억까)은 어떻게 계산하나요?", "실패 확률이 10% 이하로 떨어지는 지점인 ln(0.1) / ln(1 - p)를 올림하여 구합니다. 보통 평균 기댓값(1/p)의 약 2.3배입니다."),
            ("강화 실패 시 확률이 조금씩 오르는 보정 시스템에도 쓸 수 있나요?", "보정이나 천장이 있는 게임은 이 계산기보다 실제 소모 비용이 적게 들므로, 본 결과를 '최악의 상한선(Worst Case)' 기준으로 참고하시면 좋습니다."),
            ("비용 단위는 골드, 메소, 현금 중 어떤 걸 넣어야 하나요?", "어떤 재화 단위든 상관없이 1회 소모 숫자만 넣으면 평균·90% 안전 필요 재화량이 동일 단위로 자동 계산됩니다."),
        ],
        "script": """  <script>
    (function(){
      function run(){
        var rate = +document.getElementById('ep-rate').value || 5;
        var n = +document.getElementById('ep-n').value;
        var cost = +document.getElementById('ep-cost').value || 0;
        document.getElementById('ep-rate-val').textContent = rate.toFixed(1) + '%';
        document.getElementById('ep-n-val').textContent = n + '회';
        document.getElementById('ep-cost-val').textContent = cost.toLocaleString('ko-KR');
        var r = calcEnhancementProb(rate, n, cost);
        document.getElementById('ep-prob').textContent = r.probSuccessPct.toFixed(1) + '%';
        document.getElementById('ep-fail').textContent = '전부 실패할 확률 ' + r.probFailPct.toFixed(1) + '%';
        document.getElementById('ep-exp').textContent = r.expectedTries + '회';
        document.getElementById('ep-exp-cost').textContent = '기대 비용 ' + r.expectedCost.toLocaleString('ko-KR');
        document.getElementById('ep-90').textContent = r.tries90 + '회';
        document.getElementById('ep-90-cost').textContent = '90% 컷 비용 ' + r.worst90Cost.toLocaleString('ko-KR');
        UtilCharts.renderBar('chart-ep', [
          { label: '중앙값 (50%)', value: r.tries50, display: r.tries50 + '회', color: '#047857' },
          { label: '평균 (63%)', value: r.expectedTries, display: r.expectedTries + '회', color: '#1D4ED8' },
          { label: '억까 컷 (90%)', value: r.tries90, display: r.tries90 + '회', color: '#D97706' },
          { label: '극악 컷 (99%)', value: r.tries99, display: r.tries99 + '회', color: '#BE123C' }
        ], { ariaLabel: '확률 구간별 필요 시도 횟수' });
      }
      ['ep-rate','ep-n','ep-cost'].forEach(function(id){
        document.getElementById(id).addEventListener('input', run);
        document.getElementById(id).addEventListener('change', run);
      });
      run();
    })();
  </script>""",
    },
]
