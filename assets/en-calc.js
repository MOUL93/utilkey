// UtilKey Global English Calculators: AI API Cost, Creator Revenue, US Freelance Rate

const LLM_MODELS = [
  { id: "gpt-4o-mini", name: "GPT-4o mini / Flash tier", provider: "OpenAI", inputPer1M: 0.15, outputPer1M: 0.60, color: "#10B981" },
  { id: "gemini-flash", name: "Gemini 2.5 Flash", provider: "Google", inputPer1M: 0.15, outputPer1M: 0.60, color: "#3B82F6" },
  { id: "deepseek-v3", name: "DeepSeek V3 / Chat", provider: "DeepSeek", inputPer1M: 0.27, outputPer1M: 1.10, color: "#6366F1" },
  { id: "claude-haiku", name: "Claude 3.5 Haiku", provider: "Anthropic", inputPer1M: 0.80, outputPer1M: 4.00, color: "#F59E0B" },
  { id: "gemini-pro", name: "Gemini 2.5 Pro", provider: "Google", inputPer1M: 1.25, outputPer1M: 10.00, color: "#2563EB" },
  { id: "gpt-4o", name: "GPT-4o / Standard Pro", provider: "OpenAI", inputPer1M: 2.50, outputPer1M: 10.00, color: "#0F172A" },
  { id: "claude-sonnet", name: "Claude Sonnet 4", provider: "Anthropic", inputPer1M: 3.00, outputPer1M: 15.00, color: "#D97706" }
];

function fmtUSD(n) {
  const num = Number.isFinite(n) ? n : 0;
  if (Math.abs(num) >= 100) return "$" + Math.round(num).toLocaleString("en-US");
  return "$" + num.toFixed(2);
}

// 1. LLM API Monthly Cost Calculator
function calcAiApiCost(dailyRequests, avgInputTokens, avgOutputTokens, cacheHitPct) {
  const reqMonth = Math.max(0, dailyRequests) * 30;
  const totalInM = (reqMonth * Math.max(0, avgInputTokens)) / 1e6;
  const totalOutM = (reqMonth * Math.max(0, avgOutputTokens)) / 1e6;
  const cacheRate = Math.min(90, Math.max(0, cacheHitPct)) / 100;
  // Prompt caching typically discounts cached input tokens by ~75%
  const effectiveInFactor = 1 - cacheRate * 0.75;

  const breakdown = LLM_MODELS.map(function (m) {
    const inputCost = totalInM * effectiveInFactor * m.inputPer1M;
    const outputCost = totalOutM * m.outputPer1M;
    const monthly = inputCost + outputCost;
    return {
      id: m.id,
      name: m.name,
      provider: m.provider,
      color: m.color,
      inputCost: inputCost,
      outputCost: outputCost,
      monthly: monthly,
      annual: monthly * 12
    };
  });

  const cheapest = breakdown.reduce(function (a, b) { return a.monthly < b.monthly ? a : b; });
  const frontier = breakdown[breakdown.length - 1];
  return {
    reqMonth: reqMonth,
    totalInM: totalInM,
    totalOutM: totalOutM,
    breakdown: breakdown,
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
