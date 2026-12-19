// UtilKey Global FinOps Calculators: AI API Cost & SaaS MRR/Churn (SSOT: data/rates.json -> /assets/rates.js)

const _UK_EN_RATES = (typeof globalThis !== "undefined" && globalThis.UTILKEY_RATES) || null;
const LLM_MODELS = (_UK_EN_RATES && _UK_EN_RATES.llmModels) ? _UK_EN_RATES.llmModels : [
  { id: "gpt-6-luna", name: "GPT-6 Luna", provider: "OpenAI", inputPer1M: 0.10, cachedInPer1M: 0.01, outputPer1M: 0.50, color: "#10B981", tier: "Ultra-Budget" },
  { id: "claude-haiku-5.5", name: "Claude Haiku 5.5", provider: "Anthropic", inputPer1M: 0.10, cachedInPer1M: 0.01, outputPer1M: 0.50, color: "#F59E0B", tier: "Ultra-Budget" },
  { id: "deepseek-v4.1-offpeak", name: "DeepSeek V4.1-Flash (Off-Peak)", provider: "DeepSeek", inputPer1M: 0.15, cachedInPer1M: 0.003, outputPer1M: 0.60, color: "#6366F1", tier: "Budget" },
  { id: "deepseek-v4.1-peak", name: "DeepSeek V4.1-Flash (Peak)", provider: "DeepSeek", inputPer1M: 0.30, cachedInPer1M: 0.03, outputPer1M: 1.20, color: "#4F46E5", tier: "Budget" },
  { id: "deepseek-v4-pro-offpeak", name: "DeepSeek V4 Pro (Off-Peak)", provider: "DeepSeek", inputPer1M: 0.66, cachedInPer1M: 0.022, outputPer1M: 1.98, color: "#7C3AED", tier: "Reasoning Value" },
  {
    id: "gemini-3.8-flash",
    name: "Gemini 3.8 Flash",
    provider: "Google",
    inputPer1M: 0.75,
    cachedInPer1M: 0.075,
    outputPer1M: 3.75,
    jan2027: { inputPer1M: 1.50, cachedInPer1M: 0.15, outputPer1M: 7.50 },
    color: "#3B82F6",
    tier: "Fast Workhorse"
  },
  { id: "deepseek-v4-pro-peak", name: "DeepSeek V4 Pro (Peak)", provider: "DeepSeek", inputPer1M: 1.32, cachedInPer1M: 0.044, outputPer1M: 3.96, color: "#6D28D9", tier: "Reasoning Value" },
  { id: "gemini-4-hydrogen", name: "Gemini 4 Hydrogen", provider: "Google", inputPer1M: 1.50, cachedInPer1M: 0.075, outputPer1M: 7.50, color: "#0284C7", tier: "Fast Workhorse" },
  { id: "gpt-6.2-sol", name: "GPT-6.2 Sol", provider: "OpenAI", inputPer1M: 2.00, cachedInPer1M: 0.10, outputPer1M: 10.00, color: "#0F172A", tier: "Flagship" },
  { id: "claude-sonnet-5.5", name: "Claude Sonnet 5.5", provider: "Anthropic", inputPer1M: 2.00, cachedInPer1M: 0.20, outputPer1M: 10.00, color: "#D97706", tier: "Flagship" },
  { id: "gemini-4-neon", name: "Gemini 4 Neon", provider: "Google", inputPer1M: 3.00, cachedInPer1M: 0.15, outputPer1M: 15.00, color: "#0EA5E9", tier: "Fast Frontier" },
  { id: "gemini-4-carbon", name: "Gemini 4 Carbon", provider: "Google", inputPer1M: 4.00, cachedInPer1M: 0.20, outputPer1M: 20.00, color: "#2563EB", tier: "Frontier" },
  { id: "claude-opus-5.5", name: "Claude Opus 5.5", provider: "Anthropic", inputPer1M: 4.00, cachedInPer1M: 0.40, outputPer1M: 20.00, color: "#B45309", tier: "Frontier" },
  { id: "gpt-6.2-astra", name: "GPT-6.2 Astra", provider: "OpenAI", inputPer1M: 8.00, cachedInPer1M: 0.40, outputPer1M: 40.00, color: "#DC2626", tier: "Max Reasoning" }
];

function fmtUSD(n) {
  const num = Number.isFinite(n) ? n : 0;
  if (Math.abs(num) >= 100) return "$" + Math.round(num).toLocaleString("en-US");
  return "$" + num.toFixed(2);
}

// 1. LLM API Monthly Cost Calculator (with Prompt Caching, Batch API 50% OFF, Jan 1 2027 Gemini Hike Toggle, and Custom Model)
function calcAiApiCost(dailyRequests, avgInputTokens, avgOutputTokens, cacheHitPct, useBatchApi, customModel, useJan2027Rates) {
  const reqMonth = Math.max(0, dailyRequests) * 30;
  const totalInM = (reqMonth * Math.max(0, avgInputTokens)) / 1e6;
  const totalOutM = (reqMonth * Math.max(0, avgOutputTokens)) / 1e6;
  const cacheRate = Math.min(90, Math.max(0, cacheHitPct)) / 100;
  const batchFactor = useBatchApi ? 0.5 : 1.0;
  const apply2027 = !!useJan2027Rates;

  function calcMonthlyForRates(inputPer1M, cachedInPer1M, outputPer1M) {
    const cachedRate = (typeof cachedInPer1M === "number") ? cachedInPer1M : (inputPer1M * 0.25);
    const inputCost = (totalInM * (1 - cacheRate) * inputPer1M + totalInM * cacheRate * cachedRate) * batchFactor;
    const outputCost = totalOutM * outputPer1M * batchFactor;
    return { cachedRate: cachedRate, inputCost: inputCost, outputCost: outputCost, monthly: inputCost + outputCost };
  }

  function calcModel(m) {
    const rateChanged = !!(apply2027 && m.jan2027);
    const active = rateChanged ? m.jan2027 : m;
    const calc = calcMonthlyForRates(active.inputPer1M, active.cachedInPer1M, active.outputPer1M);
    return {
      id: m.id,
      name: m.name,
      provider: m.provider,
      tier: m.tier || "Custom",
      inputPer1M: active.inputPer1M,
      cachedInPer1M: calc.cachedRate,
      outputPer1M: active.outputPer1M,
      color: m.color,
      rateChanged: rateChanged,
      inputCost: calc.inputCost,
      outputCost: calc.outputCost,
      monthly: calc.monthly,
      annual: calc.monthly * 12
    };
  }

  const breakdown = LLM_MODELS.map(calcModel);

  const flashDef = LLM_MODELS.find(function (m) { return m.id === "gemini-3.8-flash"; });
  let flash2027Impact = null;
  if (flashDef && flashDef.jan2027) {
    const decCalc = calcMonthlyForRates(flashDef.inputPer1M, flashDef.cachedInPer1M, flashDef.outputPer1M);
    const janCalc = calcMonthlyForRates(flashDef.jan2027.inputPer1M, flashDef.jan2027.cachedInPer1M, flashDef.jan2027.outputPer1M);
    const deltaMonthly = Math.max(0, janCalc.monthly - decCalc.monthly);
    flash2027Impact = {
      currentMonthly: decCalc.monthly,
      post2027Monthly: janCalc.monthly,
      deltaMonthly: deltaMonthly,
      deltaAnnual: deltaMonthly * 12
    };
  }

  let custom = null;
  if (customModel && (Number(customModel.inputPer1M) > 0 || Number(customModel.outputPer1M) > 0)) {
    const cIn = Math.max(0, Number(customModel.inputPer1M) || 0);
    const cOut = Math.max(0, Number(customModel.outputPer1M) || 0);
    custom = calcModel({
      id: "custom-model",
      name: customModel.name || "Custom Model",
      provider: "Custom",
      tier: "Custom",
      inputPer1M: cIn,
      cachedInPer1M: cIn * 0.25,
      outputPer1M: cOut,
      color: "#7C3AED"
    });
  }

  const cheapest = breakdown.reduce(function (a, b) { return a.monthly < b.monthly ? a : b; });
  const frontier = breakdown.reduce(function (a, b) { return a.monthly > b.monthly ? a : b; });
  return {
    reqMonth: reqMonth,
    totalInM: totalInM,
    totalOutM: totalOutM,
    useBatchApi: !!useBatchApi,
    useJan2027Rates: apply2027,
    flash2027Impact: flash2027Impact,
    breakdown: breakdown,
    custom: custom,
    cheapest: cheapest,
    frontier: frontier,
    potentialSavingsMonthly: Math.max(0, frontier.monthly - cheapest.monthly)
  };
}

// 2. Creator Net Revenue Calculator (YouTube + Paid Subs / Sponsors)
function calcCreatorRevenue(monthlyViewsK, rpmUsd, paidSubs, subPriceUsd, sponsorMonthlyUsd, platformFeePct) {
  const adGross = (Math.max(0, monthlyViewsK) * 1000 / 1000) * Math.max(0, rpmUsd);
  const subGross = Math.max(0, paidSubs) * Math.max(0, subPriceUsd);
  const feeRate = Math.min(45, Math.max(0, platformFeePct)) / 100;
  const stripeFee = paidSubs > 0 ? (subGross * 0.029 + paidSubs * 0.30) : 0;
  const platformFee = subGross * feeRate;
  const subNet = Math.max(0, subGross - platformFee - stripeFee);
  const sponsorNet = Math.max(0, sponsorMonthlyUsd);

  const totalMonthlyNet = adGross + subNet + sponsorNet;
  return {
    adGross: adGross,
    subGross: subGross,
    subNet: subNet,
    sponsorNet: sponsorNet,
    totalFees: platformFee + stripeFee,
    totalMonthlyNet: totalMonthlyNet,
    totalAnnualNet: totalMonthlyNet * 12
  };
}

// 3. US Freelance Hourly Rate & Self-Employment Tax Calculator
function calcUsFreelanceRate(targetAnnualNetUsd, annualExpensesUsd, billableHoursPerWeek, workingWeeksPerYear, effectiveTaxRatePct) {
  const netTarget = Math.max(10000, targetAnnualNetUsd);
  const expenses = Math.max(0, annualExpensesUsd);
  const totalHours = Math.max(100, billableHoursPerWeek * workingWeeksPerYear);
  const taxRate = Math.min(55, Math.max(5, effectiveTaxRatePct)) / 100;
  // US SE tax (~14.13% effective after 92.35% factor) + federal/state income tax represented by effectiveTaxRatePct
  const requiredProfit = netTarget / (1 - taxRate);
  const requiredGrossRevenue = requiredProfit + expenses;
  const estAnnualTaxes = requiredProfit - netTarget;
  const hourlyRate = requiredGrossRevenue / totalHours;
  const dayRate = hourlyRate * 8;
  const monthlyRevenue = requiredGrossRevenue / 12;

  return {
    totalHours: totalHours,
    requiredGrossRevenue: requiredGrossRevenue,
    estAnnualTaxes: estAnnualTaxes,
    expenses: expenses,
    netTarget: netTarget,
    hourlyRate: hourlyRate,
    dayRate: dayRate,
    monthlyRevenue: monthlyRevenue
  };
}

// 4. SaaS MRR, Churn & LTV Growth Simulator
function calcSaasMrr(startMrrUsd, newMrrMonthlyUsd, monthlyChurnPct, expansionPct, arpuUsd, cacUsd) {
  const start = Math.max(0, startMrrUsd);
  const add = Math.max(0, newMrrMonthlyUsd);
  const churn = Math.min(40, Math.max(0.1, monthlyChurnPct)) / 100;
  const exp = Math.min(30, Math.max(0, expansionPct)) / 100;
  const arpu = Math.max(1, arpuUsd);
  const cac = Math.max(1, cacUsd);

  const series = [];
  let mrr = start;
  for (let m = 0; m <= 24; m++) {
    series.push({ month: m, mrr: Math.round(mrr) });
    mrr = Math.max(0, mrr * (1 - churn + exp) + add);
  }

  const netChurn = churn - exp;
  const mrrCeiling = netChurn > 0 ? Math.round(add / netChurn) : Infinity;
  const ltv = Math.round(arpu / churn);
  const ltvCacRatio = ltv / cac;
  const paybackMonths = cac / arpu;
  const nrrAnnualPct = Math.round(Math.pow(1 - churn + exp, 12) * 100);

  return {
    mrr12: series[12].mrr,
    mrr24: series[24].mrr,
    arr24: series[24].mrr * 12,
    mrrCeiling: mrrCeiling,
    ltv: ltv,
    ltvCacRatio: ltvCacRatio,
    paybackMonths: paybackMonths,
    nrrAnnualPct: nrrAnnualPct,
    series: series
  };
}

// 5. US Mortgage & Extra Principal Payment Calculator
function calcUsMortgage(loanAmountUsd, annualRatePct, termYears, extraMonthlyUsd) {
  const P = Math.max(10000, loanAmountUsd);
  const r = Math.max(0.1, annualRatePct) / 100 / 12;
  const n = Math.max(5, Math.round(termYears)) * 12;
  const extra = Math.max(0, extraMonthlyUsd);

  const f = Math.pow(1 + r, n);
  const basePmt = (P * r * f) / (f - 1);
  const baseTotalInterest = Math.max(0, basePmt * n - P);

  let bal = P;
  let monthsWithExtra = 0;
  let totalInterestExtra = 0;
  while (bal > 0.01 && monthsWithExtra < n) {
    const interest = bal * r;
    let principal = (basePmt - interest) + extra;
    if (principal > bal) principal = bal;
    bal -= principal;
    totalInterestExtra += interest;
    monthsWithExtra++;
  }

  return {
    basePmt: Math.round(basePmt),
    baseTotalInterest: Math.round(baseTotalInterest),
    totalInterestExtra: Math.round(totalInterestExtra),
    interestSaved: Math.max(0, Math.round(baseTotalInterest - totalInterestExtra)),
    monthsSaved: Math.max(0, n - monthsWithExtra),
    yearsSaved: +((Math.max(0, n - monthsWithExtra)) / 12).toFixed(1),
    payoffYears: +(monthsWithExtra / 12).toFixed(1)
  };
}

// 6. Compound Interest & FIRE Retirement Calculator
function calcCompoundFire(initialUsd, monthlyContribUsd, annualReturnPct, years, annualSpendingUsd) {
  const init = Math.max(0, initialUsd);
  const mo = Math.max(0, monthlyContribUsd);
  const r = Math.max(0, annualReturnPct) / 100 / 12;
  const yrs = Math.min(50, Math.max(1, Math.round(years)));
  const fireTarget = Math.max(10000, annualSpendingUsd) * 25; // 4% safe withdrawal rule

  let bal = init;
  let contributed = init;
  let fireYear = bal >= fireTarget ? 0 : null;
  const milestones = [{ year: 0, balance: Math.round(bal), contributed: Math.round(contributed) }];

  for (let y = 1; y <= yrs; y++) {
    for (let m = 0; m < 12; m++) {
      bal = bal * (1 + r) + mo;
      contributed += mo;
    }
    if (fireYear === null && bal >= fireTarget) fireYear = y;
    milestones.push({ year: y, balance: Math.round(bal), contributed: Math.round(contributed) });
  }

  const finalBal = Math.round(bal);
  const totalInterest = Math.max(0, finalBal - Math.round(contributed));
  const safeMonthlyIncome = Math.round((finalBal * 0.04) / 12);

  return {
    finalBal: finalBal,
    totalContributed: Math.round(contributed),
    totalInterest: totalInterest,
    fireTarget: fireTarget,
    fireYear: fireYear,
    safeMonthlyIncome: safeMonthlyIncome,
    milestones: milestones
  };
}

if (typeof module !== "undefined" && module.exports) {
  module.exports = {
    LLM_MODELS, fmtUSD, calcAiApiCost, calcCreatorRevenue,
    calcUsFreelanceRate, calcSaasMrr, calcUsMortgage, calcCompoundFire
  };
}
