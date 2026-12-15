// UtilKey Korean Finance, Tax & Wage Engine (2026 & 2027 Statutory Constants)
const KR_RATES = {
  2026: {
    year: 2026,
    minHourly: 10320,
    nhisRate: 0.0719,
    nhisEmpRate: 0.03595,
    ltcOfNhis: 0.1314,          // 2026: 13.14% of NHIS (0.9448% of income)
    pensionEmpRate: 0.045,
    empInsEmpRate: 0.009,
    extraIncomeThreshold: 20000000,
    finIncomeThreshold: 10000000,
    extraNhisMaxMonthly: 4591740,
    unempDailyMax: 68100,
    unempDailyMin8h: 66048,     // 10320 * 0.8 * 8
    earlyReempMonthlyCap: 3000000
  },
  2027: {
    year: 2027,
    minHourly: 10700,           // 2027 statutory minimum wage (+3.7%)
    nhisRate: 0.0719,           // 2027 frozen at 7.19%
    nhisEmpRate: 0.03595,
    ltcOfNhis: 0.1390,          // 2027: 13.90% of NHIS (0.9994% of income)
    pensionEmpRate: 0.045,
    empInsEmpRate: 0.009,
    extraIncomeThreshold: 20000000,
    finIncomeThreshold: 10000000,
    extraNhisMaxMonthly: 4591740,
    unempDailyMax: 68480,       // Floor >= cap alignment when min exceeds prior cap
    unempDailyMin8h: 68480,     // 10700 * 0.8 * 8
    earlyReempMonthlyCap: 3000000
  }
};

const KR_INCOME_BRACKETS = [
  { limit: 14000000, rate: 0.06, deduction: 0 },
  { limit: 50000000, rate: 0.15, deduction: 1260000 },
  { limit: 88000000, rate: 0.24, deduction: 5760000 },
  { limit: 150000000, rate: 0.35, deduction: 15440000 },
  { limit: 300000000, rate: 0.38, deduction: 19940000 },
  { limit: 500000000, rate: 0.40, deduction: 25940000 },
  { limit: 1000000000, rate: 0.42, deduction: 35940000 },
  { limit: Infinity, rate: 0.45, deduction: 65940000 }
];

const UNEMP_DAYS_TABLE = {
  under50: { lt1: 120, y1_3: 150, y3_5: 180, y5_10: 210, gte10: 240 },
  over50:  { lt1: 120, y1_3: 180, y3_5: 210, y5_10: 240, gte10: 270 }
};

function fmtKRW(n) {
  const num = Number.isFinite(n) ? Math.round(n) : 0;
  return num.toLocaleString("ko-KR") + "원";
}

function fmtMan(n) {
  const num = Number.isFinite(n) ? n : 0;
  if (Math.abs(num) >= 100000000) {
    return (num / 100000000).toFixed(2).replace(/\.00$/, "") + "억 원";
  }
  return Math.round(num / 10000).toLocaleString("ko-KR") + "만 원";
}

function calcProgressiveTax(taxableIncome) {
  const base = Math.max(0, taxableIncome);
  for (const b of KR_INCOME_BRACKETS) {
    if (base <= b.limit) {
      return {
        tax: Math.max(0, Math.round(base * b.rate - b.deduction)),
        rate: b.rate,
        deduction: b.deduction
      };
    }
  }
  return { tax: 0, rate: 0.06, deduction: 0 };
}

// 1. Side-job Health Insurance (2026 / 2027)
function calcHealthInsurance(monthlySalaryMan, annualSideNetMan, annualFinMan, year) {
  const c = KR_RATES[year] || KR_RATES[2027];
  const salaryWon = Math.max(0, monthlySalaryMan) * 10000;
  const sideWon = Math.max(0, annualSideNetMan) * 10000;
  const finWon = Math.max(0, annualFinMan) * 10000;
  const countedFin = finWon > c.finIncomeThreshold ? finWon : 0;
  const totalExtraAnnual = sideWon + countedFin;

  const baseNhisMonthly = Math.round(salaryWon * c.nhisEmpRate);
  const baseLtcMonthly = Math.round(baseNhisMonthly * c.ltcOfNhis);
  const baseTotalMonthly = baseNhisMonthly + baseLtcMonthly;

  const excessAnnual = Math.max(0, totalExtraAnnual - c.extraIncomeThreshold);
  const excessMonthlyBase = excessAnnual / 12;
  let extraNhisMonthly = excessAnnual > 0 ? Math.round(excessMonthlyBase * c.nhisRate) : 0;
  if (extraNhisMonthly > c.extraNhisMaxMonthly) extraNhisMonthly = c.extraNhisMaxMonthly;
  const extraLtcMonthly = Math.round(extraNhisMonthly * c.ltcOfNhis);
  const extraTotalMonthly = extraNhisMonthly + extraLtcMonthly;
  const extraTotalAnnual = extraTotalMonthly * 12;

  return {
    year: c.year,
    totalExtraAnnual,
    countedFin,
    excessAnnual,
    isTriggered: excessAnnual > 0,
    baseTotalMonthly,
    extraNhisMonthly,
    extraLtcMonthly,
    extraTotalMonthly,
    extraTotalAnnual,
    effectiveExtraRate: totalExtraAnnual > 0 ? (extraTotalAnnual / totalExtraAnnual) * 100 : 0
  };
}

// 2. 3.3% Freelancer Comprehensive Income Tax Refund
function calcFreelancerTax(annualGrossMan, expenseRatePct, dependents, pensionDeductionMan) {
  const gross = Math.max(0, annualGrossMan) * 10000;
  const expRate = Math.min(95, Math.max(0, expenseRatePct)) / 100;
  const expenses = Math.round(gross * expRate);
  const netIncome = Math.max(0, gross - expenses);
  const personalDed = Math.max(1, Math.round(dependents)) * 1500000;
  const otherDed = Math.max(0, pensionDeductionMan) * 10000;
  const taxableBase = Math.max(0, netIncome - personalDed - otherDed);

  const prog = calcProgressiveTax(taxableBase);
  const nationalTax = Math.max(0, prog.tax - 70000);
  const localTax = Math.round(nationalTax * 0.1);
  const totalFinalTax = nationalTax + localTax;

  const prepaidTotal = Math.round(gross * 0.033);
  const diff = totalFinalTax - prepaidTotal;

  return {
    gross, expenses, netIncome, taxableBase,
    bracketRatePct: Math.round(prog.rate * 100),
    nationalTax, localTax, totalFinalTax, prepaidTotal, diff,
    isRefund: diff <= 0
  };
}

// 3. Simplified vs General VAT Comparison
function calcVatComparison(annualSalesMan, valueAddedRatePct, purchaseRatioPct) {
  const salesGross = Math.max(0, annualSalesMan) * 10000;
  const purchaseGross = Math.round(salesGross * (Math.min(100, Math.max(0, purchaseRatioPct)) / 100));
  const vaRate = valueAddedRatePct / 100;

  const generalOutputVat = Math.round((salesGross / 1.1) * 0.1);
  const generalInputVat = Math.round((purchaseGross / 1.1) * 0.1);
  const generalVat = generalOutputVat - generalInputVat;

  const isSimplifiedEligible = salesGross < 104000000;
  const isVatExempt = salesGross < 48000000;
  const rawSimplified = Math.round(salesGross * vaRate * 0.1 - purchaseGross * 0.005);
  const simplifiedVat = isVatExempt ? 0 : Math.max(0, rawSimplified);
  const savings = generalVat - simplifiedVat;

  return {
    salesGross, purchaseGross, isSimplifiedEligible, isVatExempt,
    generalVat, simplifiedVat, savings,
    betterOption: !isSimplifiedEligible ? "general_forced" : (simplifiedVat <= generalVat ? "simplified" : "general")
  };
}

// 4. Unemployment Benefit & Early Re-employment Bonus (2026 / 2027)
function calcUnemployment(ageGroup, tenureKey, avgMonthlyWageMan, reempElapsedDays, reempMonthlyWageMan, year) {
  const c = KR_RATES[year] || KR_RATES[2027];
  const totalDays = (UNEMP_DAYS_TABLE[ageGroup] && UNEMP_DAYS_TABLE[ageGroup][tenureKey]) || 180;
  const dailyAvgWage = (Math.max(0, avgMonthlyWageMan) * 10000) / 30;
  const rawDailyBenefit = Math.round(dailyAvgWage * 0.6);
  const dailyBenefit = Math.min(c.unempDailyMax, Math.max(c.unempDailyMin8h, rawDailyBenefit));
  const fullTotalBenefit = dailyBenefit * totalDays;

  const elapsed = Math.min(totalDays, Math.max(0, Math.round(reempElapsedDays)));
  const remainingDays = Math.max(0, totalDays - elapsed);
  const receivedBeforeReemp = dailyBenefit * elapsed;

  const halfConditionMet = remainingDays >= totalDays / 2;
  const wageConditionMet = (reempMonthlyWageMan * 10000) < c.earlyReempMonthlyCap;
  const earlyEligible = halfConditionMet && wageConditionMet && elapsed >= 14;
  const earlyBonus = earlyEligible ? Math.round((remainingDays / 2) * dailyBenefit) : 0;
  const totalWithEarly = receivedBeforeReemp + earlyBonus;

  return {
    year: c.year, totalDays, dailyBenefit,
    monthlyEquiv30: dailyBenefit * 30,
    fullTotalBenefit, elapsed, remainingDays, receivedBeforeReemp,
    halfConditionMet, wageConditionMet, earlyEligible, earlyBonus, totalWithEarly
  };
}

// 5. 2026 vs 2027 Minimum Wage & Weekly Holiday Allowance Net Pay
function calcMinimumWage(weeklyHours, hourlyOverride, includeInsurance, year) {
  const c = KR_RATES[year] || KR_RATES[2027];
  const hourly = hourlyOverride > 0 ? hourlyOverride : c.minHourly;
  const hrs = Math.min(52, Math.max(1, weeklyHours));
  const hasHolidayAllowance = hrs >= 15;
  const weeklyHolidayHours = hasHolidayAllowance ? Math.min(8, (hrs / 40) * 8) : 0;
  const paidWeeklyHours = hrs + weeklyHolidayHours;
  // Standard monthly factor: 365 / 7 / 12 ≈ 4.345238 (40h + 8h = 208.57 -> 209h statutory rounding)
  const monthlyHours = hrs === 40 ? 209 : Math.round(paidWeeklyHours * (365 / 7 / 12) * 10) / 10;
  const monthlyGross = Math.round(hourly * monthlyHours);
  const weeklyHolidayMonthly = Math.round(hourly * weeklyHolidayHours * (365 / 7 / 12));

  let totalDeduction = 0;
  if (includeInsurance) {
    const pension = Math.round(monthlyGross * c.pensionEmpRate);
    const nhis = Math.round(monthlyGross * c.nhisEmpRate);
    const ltc = Math.round(nhis * c.ltcOfNhis);
    const empIns = Math.round(monthlyGross * c.empInsEmpRate);
    // Simplified withholding income tax estimate for lower wage bands
    const estIncomeTax = monthlyGross > 2000000 ? Math.round((monthlyGross - 1500000) * 0.025) : 0;
    totalDeduction = pension + nhis + ltc + empIns + estIncomeTax;
  }
  const monthlyNet = Math.max(0, monthlyGross - totalDeduction);

  return {
    year: c.year, hourly, hrs, hasHolidayAllowance,
    weeklyHolidayHours: Math.round(weeklyHolidayHours * 10) / 10,
    monthlyHours, monthlyGross, weeklyHolidayMonthly, totalDeduction, monthlyNet
  };
}

// 6. Severance Lump-Sum vs IRP Annuity Tax Comparison (Korean Income Tax Act Art. 48)
function calcSeveranceVsIrp(severanceMan, yearsWorked, pensionYears) {
  const total = Math.max(0, severanceMan) * 10000;
  const yrs = Math.max(1, Math.round(yearsWorked));
  const pYrs = Math.max(10, Math.round(pensionYears));

  // Service-year deduction (2023+ raised brackets still in force 2026-2027)
  let serviceDed = 0;
  if (yrs <= 5) serviceDed = 1000000 * yrs;
  else if (yrs <= 10) serviceDed = 5000000 + 2000000 * (yrs - 5);
  else if (yrs <= 20) serviceDed = 15000000 + 2500000 * (yrs - 10);
  else serviceDed = 40000000 + 3000000 * (yrs - 20);

  const afterService = Math.max(0, total - serviceDed);
  const convertedSalary = Math.round((afterService * 12) / yrs);

  // Converted salary deduction
  let convDed = 0;
  if (convertedSalary <= 8000000) convDed = convertedSalary;
  else if (convertedSalary <= 70000000) convDed = 8000000 + Math.round((convertedSalary - 8000000) * 0.6);
  else if (convertedSalary <= 100000000) convDed = 45200000 + Math.round((convertedSalary - 70000000) * 0.55);
  else if (convertedSalary <= 300000000) convDed = 61700000 + Math.round((convertedSalary - 100000000) * 0.45);
  else convDed = 151700000 + Math.round((convertedSalary - 300000000) * 0.35);

  const taxableBase = Math.max(0, convertedSalary - convDed);
  const convertedTax = calcProgressiveTax(taxableBase).tax;
  const lumpNationalTax = Math.round((convertedTax / 12) * yrs);
  const lumpLocalTax = Math.round(lumpNationalTax * 0.1);
  const lumpTotalTax = lumpNationalTax + lumpLocalTax;
  const lumpNet = Math.max(0, total - lumpTotalTax);

  // IRP Pension: 30% tax reduction for years 1~10, 40% reduction from year 11+
  const yearsAt30 = Math.min(10, pYrs);
  const yearsAt40 = Math.max(0, pYrs - 10);
  const avgReduction = (yearsAt30 * 0.30 + yearsAt40 * 0.40) / pYrs;
  const irpTotalTax = Math.round(lumpTotalTax * (1 - avgReduction));
  const irpSavings = lumpTotalTax - irpTotalTax;
  const irpNet = Math.max(0, total - irpTotalTax);

  return {
    total, yrs, serviceDed, convertedSalary, taxableBase,
    lumpTotalTax, lumpNet, irpTotalTax, irpNet, irpSavings,
    effectiveTaxRatePct: total > 0 ? (lumpTotalTax / total) * 100 : 0,
    avgReductionPct: Math.round(avgReduction * 100)
  };
}

// 7. Year-End Card & Pension Tax Refund Simulator (2026-2027)
function calcYearEndCard(annualSalaryMan, creditCardMan, debitCashMan, marketTransitMan, childrenCount, pensionIrpMan) {
  const salary = Math.max(1000, annualSalaryMan) * 10000;
  const threshold = Math.round(salary * 0.25);
  const cc = Math.max(0, creditCardMan) * 10000;
  const dc = Math.max(0, debitCashMan) * 10000;
  const mt = Math.max(0, marketTransitMan) * 10000;

  // Threshold consumes lowest deduction rate first (Credit 15% -> Debit 30% -> Market/Transit 40%)
  let rem = threshold;
  const ccAfter = Math.max(0, cc - rem); rem = Math.max(0, rem - cc);
  const dcAfter = Math.max(0, dc - rem); rem = Math.max(0, rem - dc);
  const mtAfter = Math.max(0, mt - rem);

  const basicDedRaw = Math.round(ccAfter * 0.15 + dcAfter * 0.30);
  const extraDedRaw = Math.round(mtAfter * 0.40);

  // Basic limit: <= 70M: 3.0M (+0.5M per child up to 2 children -> max 4.0M), > 70M: 2.5M (+0.25M per child -> max 3.0M)
  const kids = Math.min(2, Math.max(0, Math.round(childrenCount)));
  const basicCap = salary <= 70000000 ? (3000000 + kids * 500000) : (2500000 + kids * 250000);
  const extraCap = salary <= 70000000 ? 3000000 : 2000000;

  const cardDeduction = Math.min(basicCap, basicDedRaw) + Math.min(extraCap, extraDedRaw);

  // Marginal rate estimation based on simplified taxable base (~60% of salary after wage deduction)
  const approxTaxable = Math.max(0, Math.round(salary * 0.58) - 1500000);
  const marginalRate = calcProgressiveTax(approxTaxable).rate;
  const cardTaxSaving = Math.round(cardDeduction * marginalRate * 1.1); // including 10% local tax

  // Pension/IRP tax credit: up to 9M contribution (16.5% if <= 55M, 13.2% if > 55M incl. local tax)
  const pensionContrib = Math.min(9000000, Math.max(0, pensionIrpMan) * 10000);
  const pensionCreditRate = salary <= 55000000 ? 0.165 : 0.132;
  const pensionTaxSaving = Math.round(pensionContrib * pensionCreditRate);

  return {
    threshold, basicCap, cardDeduction,
    marginalRatePct: Math.round(marginalRate * 100),
    cardTaxSaving, pensionTaxSaving,
    totalEstSaving: cardTaxSaving + pensionTaxSaving
  };
}

if (typeof module !== "undefined" && module.exports) {
  module.exports = {
    KR_RATES, fmtKRW, fmtMan, calcProgressiveTax,
    calcHealthInsurance, calcFreelancerTax, calcVatComparison,
    calcUnemployment, calcMinimumWage, calcSeveranceVsIrp, calcYearEndCard
  };
}
