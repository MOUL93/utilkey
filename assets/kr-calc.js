// UtilKey Korean Finance, Tax & Wage Engine (2026 & 2027 Statutory Constants)
const KR_RATES = {
  2026: {
    year: 2026,
    minHourly: 10320,
    nhisRate: 0.0719,
    nhisEmpRate: 0.03595,
    ltcOfNhis: 0.1314,          // 2026: 13.14% of NHIS (0.9448% of income)
    pensionEmpRate: 0.0475,     // 2026: 9.5% total -> 4.75% employee share
    pensionCap: 6590000,        // 2026.07~2027.06 standard monthly income cap
    pensionFloor: 410000,       // 2026.07~2027.06 standard monthly income floor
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
    pensionEmpRate: 0.05,       // 2027: 10.0% total -> 5.0% employee share
    pensionCap: 6590000,        // 2026.07~2027.06 standard monthly income cap
    pensionFloor: 410000,       // 2026.07~2027.06 standard monthly income floor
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

// Helper: Estimate property tax base (과세표준) from market price (시세 × 70% 공시가 × 60% 공정시장가액비율 ≈ 42%)
function estimatePropertyTaxBaseMan(marketPriceMan) {
  return Math.round(Math.max(0, marketPriceMan) * 0.70 * 0.60);
}

// Helper: Korean mortgage stamp duty (인지세 본인 50% 부담액, 원)
function estimateStampDutyHalfWon(balanceMan) {
  const won = Math.max(0, balanceMan) * 10000;
  if (won <= 50000000) return 0;
  if (won <= 100000000) return 35000;
  if (won <= 1000000000) return 75000;
  return 175000;
}

// 8. Regional NHIS vs Voluntary Continuation (36 months) after Resignation (2026 / 2027)
function calcRegionalVsVoluntary(prevMonthlySalaryMan, postAnnualIncomeMan, propertyTaxBaseMan, year, jeonseDepositMan) {
  const c = KR_RATES[year] || KR_RATES[2027];
  // Voluntary continuation: same employee-share NHIS + LTC as last 12-month avg salary
  const volNhis = Math.round(Math.max(0, prevMonthlySalaryMan) * 10000 * c.nhisEmpRate);
  const volLtc = Math.round(volNhis * c.ltcOfNhis);
  const volMonthly = volNhis + volLtc;

  // Regional NHIS (2024+ reform: car score abolished, 100M KRW basic property deduction, jeonse deposit 30% assessed)
  const monthlyIncome = (Math.max(0, postAnnualIncomeMan) * 10000) / 12;
  const regIncomeNhis = Math.round(monthlyIncome * c.nhisRate);
  const jeonseAssessedMan = Math.round(Math.max(0, jeonseDepositMan || 0) * 0.30);
  const totalPropBaseMan = Math.max(0, propertyTaxBaseMan) + jeonseAssessedMan;
  const netPropMan = Math.max(0, totalPropBaseMan - 10000);
  let propPoints = 0;
  if (netPropMan > 0) {
    // Simplified tiered NHIS property score curve matching official 60-grade table
    propPoints = Math.min(2500, Math.round(Math.pow(netPropMan / 100, 0.72) * 26));
  }
  const regPropNhis = Math.round(propPoints * 211.5); // 211.5 KRW per point (2026-2027 frozen statutory rate)
  const regNhis = Math.max(20160, regIncomeNhis + regPropNhis);
  const regLtc = Math.round(regNhis * c.ltcOfNhis);
  const regMonthly = regNhis + regLtc;

  const monthlySavings = regMonthly - volMonthly; // positive = voluntary cheaper
  return {
    year: c.year,
    volNhis, volLtc, volMonthly,
    regNhis, regLtc, regMonthly,
    regIncomeNhis, regPropNhis,
    jeonseAssessedMan, totalPropBaseMan, netPropMan, propPoints,
    monthlySavings,
    savings36m: monthlySavings * 36,
    betterOption: volMonthly < regMonthly ? "voluntary" : "regional"
  };
}

// 9. Loan Refinance Break-Even Calculator (Mortgage / Credit Loan, 3 Repayment Types + Extra Costs)
function calcLoanRefinance(balanceMan, currentRatePct, newRatePct, remainMonths, prepaymentFeePct, repaymentType, extraSwitchCostMan) {
  const P = Math.max(100, balanceMan) * 10000;
  const n = Math.max(6, Math.round(remainMonths));
  const r1 = Math.max(0.1, currentRatePct) / 100 / 12;
  const r2 = Math.max(0.1, newRatePct) / 100 / 12;
  const mode = repaymentType || "equal_pmt";

  function calcSchedule(principal, r, months, type) {
    if (type === "equal_principal") {
      const totalInterest = Math.round(principal * r * (months + 1) / 2);
      const firstPmt = Math.round(principal / months + principal * r);
      const avgPmt = Math.round((principal + totalInterest) / months);
      return { pmt: avgPmt, firstPmt, totalInterest };
    }
    if (type === "bullet") {
      const monthlyInt = Math.round(principal * r);
      return { pmt: monthlyInt, firstPmt: monthlyInt, totalInterest: monthlyInt * months };
    }
    const f = Math.pow(1 + r, months);
    const pmt = Math.round((principal * r * f) / (f - 1));
    return { pmt, firstPmt: pmt, totalInterest: Math.max(0, pmt * months - principal) };
  }

  const oldS = calcSchedule(P, r1, n, mode);
  const newS = calcSchedule(P, r2, n, mode);
  const pmtOld = oldS.pmt;
  const pmtNew = newS.pmt;
  const monthlySaving = pmtOld - pmtNew;
  const totalInterestOld = oldS.totalInterest;
  const totalInterestNew = newS.totalInterest;
  const grossInterestSaving = totalInterestOld - totalInterestNew;
  const switchFee = Math.round(P * (Math.max(0, prepaymentFeePct) / 100));
  const extraSwitchCost = Math.round(Math.max(0, extraSwitchCostMan || 0) * 10000);
  const totalSwitchCost = switchFee + extraSwitchCost;
  const netSaving = grossInterestSaving - totalSwitchCost;
  const avgMonthlyIntSaving = grossInterestSaving / n;
  const breakEvenMonths = avgMonthlyIntSaving > 0 ? Math.ceil(totalSwitchCost / avgMonthlyIntSaving) : Infinity;

  return {
    repaymentType: mode,
    pmtOld, pmtNew,
    firstPmtOld: oldS.firstPmt, firstPmtNew: newS.firstPmt,
    monthlySaving,
    totalInterestOld, totalInterestNew,
    grossInterestSaving, switchFee, extraSwitchCost, totalSwitchCost, netSaving,
    breakEvenMonths,
    isWorthIt: netSaving > 0
  };
}

// 10. Annual Salary Net Pay Calculator (2026 vs 2027)
function calcSalaryNetPay(annualSalaryMan, nonTaxMonthlyMan, dependents, year) {
  const c = KR_RATES[year] || KR_RATES[2027];
  const monthlyGross = Math.round((Math.max(1200, annualSalaryMan) * 10000) / 12);
  const nonTax = Math.min(monthlyGross, Math.max(0, nonTaxMonthlyMan) * 10000);
  const taxableMonthly = Math.max(0, monthlyGross - nonTax);

  // National Pension cap 6.59M / floor 0.41M monthly base (2026.07~2027.06; 4.75% -> 5.0%)
  const pensionBase = Math.min(c.pensionCap, Math.max(c.pensionFloor, taxableMonthly));
  const pension = Math.round(pensionBase * c.pensionEmpRate);
  const nhis = Math.round(taxableMonthly * c.nhisEmpRate);
  const ltc = Math.round(nhis * c.ltcOfNhis);
  const empIns = Math.round(taxableMonthly * c.empInsEmpRate);

  // Approximate earned income tax withholding via annual earned-income deduction
  const annualTaxable = taxableMonthly * 12;
  let earnedDed = 0;
  if (annualTaxable <= 5000000) earnedDed = annualTaxable * 0.7;
  else if (annualTaxable <= 15000000) earnedDed = 3500000 + (annualTaxable - 5000000) * 0.4;
  else if (annualTaxable <= 45000000) earnedDed = 7500000 + (annualTaxable - 15000000) * 0.15;
  else if (annualTaxable <= 100000000) earnedDed = 12000000 + (annualTaxable - 45000000) * 0.05;
  else earnedDed = Math.min(20000000, 14750000 + (annualTaxable - 100000000) * 0.02);

  const personalDed = Math.max(1, Math.round(dependents)) * 1500000;
  const annualSocial = (pension + nhis + ltc + empIns) * 12;
  const taxBase = Math.max(0, annualTaxable - earnedDed - personalDed - annualSocial);
  const annualCalcTax = calcProgressiveTax(taxBase).tax;
  // Simplified earned income tax credit
  const earnedCredit = Math.min(660000, annualCalcTax <= 1300000 ? annualCalcTax * 0.55 : 715000 + (annualCalcTax - 1300000) * 0.3);
  const annualIncomeTax = Math.max(0, annualCalcTax - earnedCredit);
  const incomeTax = Math.round(annualIncomeTax / 12);
  const localTax = Math.round(incomeTax * 0.1);

  const totalDeduction = pension + nhis + ltc + empIns + incomeTax + localTax;
  const monthlyNet = Math.max(0, monthlyGross - totalDeduction);

  return {
    year: c.year,
    monthlyGross,
    pension, nhis, ltc, empIns, incomeTax, localTax,
    totalDeduction,
    monthlyNet,
    annualNet: monthlyNet * 12,
    effectiveDedPct: monthlyGross > 0 ? (totalDeduction / monthlyGross) * 100 : 0
  };
}

// 11. Real Estate Acquisition Tax & Brokerage Fee Calculator (KR Housing)
function calcAcquisitionTax(priceMan, houseCount, isOver85Sqm, isFirstHome, isRegulatedArea) {
  const price = Math.max(1000, priceMan) * 10000;
  let baseRate = 0.01;
  let eduRate = 0.001;
  let ruralRate = isOver85Sqm ? 0.002 : 0;

  if (houseCount === 1 || (houseCount === 2 && !isRegulatedArea)) {
    if (price <= 600000000) baseRate = 0.01;
    else if (price < 900000000) {
      // Exact statutory linear formula: (price(억) * 2/3 - 3) %
      const eok = price / 100000000;
      baseRate = ((eok * 2) / 3 - 3) / 100;
    } else {
      baseRate = 0.03;
    }
    eduRate = baseRate * 0.1;
  } else if (houseCount === 2 && isRegulatedArea) {
    baseRate = 0.08;
    eduRate = 0.004;
    ruralRate = isOver85Sqm ? 0.01 : 0.006;
  } else {
    // 3+ houses (non-regulated 8%, regulated 12%)
    baseRate = isRegulatedArea ? 0.12 : 0.08;
    eduRate = 0.004;
    ruralRate = isOver85Sqm ? 0.01 : 0.006;
  }

  let acqTax = Math.round(price * baseRate);
  let firstHomeRelief = 0;
  if (isFirstHome && houseCount === 1 && price <= 1200000000) {
    firstHomeRelief = Math.min(2000000, acqTax);
    acqTax = Math.max(0, acqTax - firstHomeRelief);
  }
  const eduTax = Math.round(price * eduRate);
  const ruralTax = Math.round(price * ruralRate);
  const totalTax = acqTax + eduTax + ruralTax;

  // Statutory housing sale brokerage fee cap (Korea)
  let brokerRate = 0.004, brokerCap = Infinity;
  if (price < 50000000) { brokerRate = 0.006; brokerCap = 250000; }
  else if (price < 200000000) { brokerRate = 0.005; brokerCap = 800000; }
  else if (price < 900000000) { brokerRate = 0.004; }
  else if (price < 1200000000) { brokerRate = 0.005; }
  else if (price < 1500000000) { brokerRate = 0.006; }
  else { brokerRate = 0.007; }
  const brokerageFee = Math.min(brokerCap, Math.round(price * brokerRate));
  const brokerageWithVat = Math.round(brokerageFee * 1.1);

  return {
    price,
    baseRatePct: +(baseRate * 100).toFixed(2),
    acqTax, eduTax, ruralTax, firstHomeRelief, totalTax,
    brokerRatePct: +(brokerRate * 100).toFixed(2),
    brokerageFee, brokerageWithVat,
    totalClosingCost: totalTax + brokerageWithVat
  };
}

// 12. Korean Housing Subscription Score (청약 가점제 84점 만점)
function calcSubscriptionScore(homelessYears, dependents, accountYears, spouseAccountYears) {
  // Homeless period: 0 -> 0, <1 -> 2, 1~2 -> 4 ... >=15 -> 32
  const hy = Math.max(0, Math.round(homelessYears));
  const homelessPts = hy === 0 ? 0 : Math.min(32, hy * 2 + 2);
  // Dependents: 0 -> 5, 1 -> 10 ... >=6 -> 35
  const dep = Math.max(0, Math.round(dependents));
  const depPts = Math.min(35, dep * 5 + 5);
  // Subscription account: <0.5 -> 1, <1 -> 2, 1~2 -> 3 ... >=15 -> 17
  const ay = Math.max(0, Math.round(accountYears));
  const accPts = ay === 0 ? 1 : Math.min(17, ay + 2);
  // Spouse account bonus (2024+ reform: up to 50% of spouse period, max 3 pts, capped at 17 total)
  const sy = Math.max(0, Math.round(spouseAccountYears));
  const spouseBonus = sy >= 2 ? 3 : (sy === 1 ? 2 : 0);
  const finalAccPts = Math.min(17, accPts + spouseBonus);
  const total = homelessPts + depPts + finalAccPts;

  let tier = "경쟁력 보완 필요 (추첨제 병행 추천)";
  if (total >= 70) tier = "최상위권 (서울 주요 단지 안정권)";
  else if (total >= 60) tier = "상위권 (수도권 인기 단지 유력)";
  else if (total >= 50) tier = "중상위권 (수도권 외곽·지방 인기 단지)";

  return { homelessPts, depPts, accPts: finalAccPts, spouseBonus, total, tier };
}

// 13. NHIS Dependent Eligibility Diagnostic & Regional Conversion Estimator (2026-2027)
function calcNhisDependent(opts) {
  const o = opts || {};
  const year = o.year || 2027;
  const wagePensionOtherMan = Math.max(0, +o.wagePensionOtherMan || 0);
  const finIncomeMan = Math.max(0, +o.finIncomeMan || 0);
  const bizIncomeMan = Math.max(0, +o.bizIncomeMan || 0);
  const hasBizReg = !!o.hasBizReg;
  const hasHousingRent = !!o.hasHousingRent;
  const propTaxBaseMan = Math.max(0, +o.propTaxBaseMan || 0);
  const jeonseDepositMan = Math.max(0, +o.jeonseDepositMan || 0);

  // Financial income > 10M KRW -> FULL amount counted; <= 10M -> 0 counted
  const countedFinMan = finIncomeMan > 1000 ? finIncomeMan : 0;
  const totalIncomeMan = wagePensionOtherMan + countedFinMan + bizIncomeMan;

  const reasons = [];
  const warnings = [];
  let incomeLimitMan = 2000;

  if (propTaxBaseMan > 90000) {
    reasons.push("재산세 과세표준이 9억 원을 초과하여 소득과 무관하게 피부양자에서 탈락합니다.");
    incomeLimitMan = 0;
  } else if (propTaxBaseMan > 54000) {
    incomeLimitMan = 1000;
    if (totalIncomeMan > 1000) {
      reasons.push("재산세 과세표준 5.4억~9억 구간에서는 합산 연소득 1,000만 원 초과 시 탈락합니다.");
    } else {
      warnings.push("재산세 과표 5.4억~9억 구간이므로 연소득 1,000만 원을 넘기지 않도록 관리해야 합니다.");
    }
  } else if (totalIncomeMan > 2000) {
    reasons.push("연간 합산 소득(" + totalIncomeMan.toLocaleString() + "만 원)이 2,000만 원을 초과하여 탈락합니다.");
  }

  if (hasHousingRent && bizIncomeMan > 0) {
    reasons.push("주택임대소득이 발생하면 사업자등록 여부와 무관하게 피부양자 자격이 상실됩니다.");
  } else if (hasBizReg && bizIncomeMan > 0) {
    reasons.push("사업자등록 보유 상태에서 연간 사업소득금액이 1원 이상 발생하여 즉시 탈락합니다.");
  } else if (!hasBizReg && bizIncomeMan > 500) {
    reasons.push("사업자 미등록 프리랜서 사업소득금액(" + bizIncomeMan.toLocaleString() + "만 원)이 500만 원을 초과하여 탈락합니다.");
  }

  if (finIncomeMan > 800 && finIncomeMan <= 1000) {
    warnings.push("이자·배당 금융소득이 1,000만 원을 1원이라도 넘으면 전액(1,001만 원 전체)이 합산 소득에 포함됩니다.");
  }
  if (totalIncomeMan > 0 && incomeLimitMan > 0 && totalIncomeMan >= incomeLimitMan * 0.85 && totalIncomeMan <= incomeLimitMan) {
    warnings.push("소득 상한(" + incomeLimitMan.toLocaleString() + "만 원)의 85% 이상에 근접해 있어 추가 이자·배당·연금 인상에 주의해야 합니다.");
  }

  const eligible = reasons.length === 0;
  const regSim = calcRegionalVsVoluntary(0, totalIncomeMan, propTaxBaseMan, year, jeonseDepositMan);

  return {
    year: regSim.year,
    eligible,
    reasons,
    warnings,
    countedFinMan,
    totalIncomeMan,
    incomeLimitMan,
    propTaxBaseMan,
    jeonseAssessedMan: regSim.jeonseAssessedMan,
    totalPropBaseMan: regSim.totalPropBaseMan,
    estRegionalNhis: regSim.regNhis,
    estRegionalLtc: regSim.regLtc,
    estRegionalMonthly: regSim.regMonthly,
    estRegionalAnnual: regSim.regMonthly * 12,
    regIncomeNhis: regSim.regIncomeNhis,
    regPropNhis: regSim.regPropNhis
  };
}

// 14. Stress DSR Stage 3 Mortgage Maximum Loan Limit Calculator (2025-2026 FSC Rules)
function calcStressDsr(opts) {
  const o = opts || {};
  const annualIncomeWon = Math.max(1000, +o.annualIncomeMan || 6000) * 10000;
  const existingAnnualDebtWon = Math.max(0, +o.existingAnnualDebtMan || 0) * 10000;
  const region = o.region || "metro";          // metro (1.50%), metro_strict (3.00%), non_metro (0.75%)
  const rateType = o.rateType || "mixed_5y";   // variable (100%), mixed_5y (80%), periodic_5y (40%), fixed (0%)
  const baseRatePct = Math.max(1.0, Math.min(15.0, +o.baseRatePct || 4.2));
  const termYears = Math.max(5, Math.min(40, Math.round(+o.termYears || 30)));
  const bankTier = o.bankTier || "tier1";      // tier1 (40%), tier2 (50%)

  const REGION_STRESS = { metro: 1.50, metro_strict: 3.00, non_metro: 0.75 };
  const TYPE_MULT = { variable: 1.00, mixed_5y: 0.80, periodic_5y: 0.40, fixed: 0.00 };

  const baseStressPct = REGION_STRESS[region] != null ? REGION_STRESS[region] : 1.50;
  const typeMult = TYPE_MULT[rateType] != null ? TYPE_MULT[rateType] : 0.80;
  const appliedStressPct = +(baseStressPct * typeMult).toFixed(2);
  const effectiveStressRatePct = +(baseRatePct + appliedStressPct).toFixed(2);
  const dsrCapPct = bankTier === "tier2" ? 50 : 40;

  const annualDsrBudgetWon = Math.round(annualIncomeWon * (dsrCapPct / 100));
  const remainAnnualBudgetWon = Math.max(0, annualDsrBudgetWon - existingAnnualDebtWon);
  const remainMonthlyBudgetWon = remainAnnualBudgetWon / 12;
  const months = termYears * 12;

  function maxPrincipalFromMonthly(monthlyBudget, annualRatePct, n) {
    if (monthlyBudget <= 0) return 0;
    const r = annualRatePct / 100 / 12;
    if (r <= 0) return Math.round(monthlyBudget * n);
    return Math.round(monthlyBudget * (1 - Math.pow(1 + r, -n)) / r);
  }
  function monthlyPmt(principal, annualRatePct, n) {
    if (principal <= 0) return 0;
    const r = annualRatePct / 100 / 12;
    const f = Math.pow(1 + r, n);
    return Math.round((principal * r * f) / (f - 1));
  }

  const maxLoanNoStress = maxPrincipalFromMonthly(remainMonthlyBudgetWon, baseRatePct, months);
  const maxLoanWithStress = maxPrincipalFromMonthly(remainMonthlyBudgetWon, effectiveStressRatePct, months);
  const loanReduction = Math.max(0, maxLoanNoStress - maxLoanWithStress);
  const reductionPct = maxLoanNoStress > 0 ? (loanReduction / maxLoanNoStress) * 100 : 0;

  // Compare all 4 rate types under same user profile for side-by-side chart
  const byType = {
    variable: maxPrincipalFromMonthly(remainMonthlyBudgetWon, baseRatePct + baseStressPct * 1.0, months),
    mixed_5y: maxPrincipalFromMonthly(remainMonthlyBudgetWon, baseRatePct + baseStressPct * 0.8, months),
    periodic_5y: maxPrincipalFromMonthly(remainMonthlyBudgetWon, baseRatePct + baseStressPct * 0.4, months),
    fixed: maxLoanNoStress
  };

  return {
    annualIncomeWon, existingAnnualDebtWon,
    region, rateType, baseRatePct, termYears, bankTier,
    baseStressPct, typeMultPct: Math.round(typeMult * 100),
    appliedStressPct, effectiveStressRatePct, dsrCapPct,
    annualDsrBudgetWon, remainAnnualBudgetWon,
    maxLoanNoStress, maxLoanWithStress, loanReduction,
    reductionPct: +reductionPct.toFixed(1),
    monthlyPmtActual: monthlyPmt(maxLoanWithStress, baseRatePct, months),
    monthlyPmtStressed: Math.round(remainMonthlyBudgetWon),
    byType
  };
}

if (typeof module !== "undefined" && module.exports) {
  module.exports = {
    KR_RATES, fmtKRW, fmtMan, calcProgressiveTax,
    estimatePropertyTaxBaseMan, estimateStampDutyHalfWon,
    calcHealthInsurance, calcFreelancerTax, calcVatComparison,
    calcUnemployment, calcMinimumWage, calcSeveranceVsIrp, calcYearEndCard,
    calcRegionalVsVoluntary, calcLoanRefinance, calcSalaryNetPay,
    calcAcquisitionTax, calcSubscriptionScore,
    calcNhisDependent, calcStressDsr
  };
}
