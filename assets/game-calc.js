// UtilKey Game Probability Engines: Gacha Pity Simulator & RPG Enhancement Cost Calculator

const GACHA_PRESETS = {
  genshin: { name: "원신 / 스타레일 / ZZZ (0.6%, 74연 소프트, 90천장, 50:50)", baseRate: 0.006, softStart: 74, softStep: 0.06, hardPity: 90, featuredShare: 0.50, hasGuarantee: true, costPerPullKrw: 2450 },
  wuwa:    { name: "명조 Wuthering Waves (0.8%, 66연 소프트, 80천장, 50:50)", baseRate: 0.008, softStart: 66, softStep: 0.07, hardPity: 80, featuredShare: 0.50, hasGuarantee: true, costPerPullKrw: 2400 },
  blue:    { name: "블루 아카이브 (픽업 0.7%, 200연 천장 교환)", baseRate: 0.007, softStart: 201, softStep: 0, hardPity: 200, featuredShare: 1.0, hasGuarantee: false, costPerPullKrw: 2400 },
  nikke:   { name: "승리의 여신: 니케 (픽업 2.0%, 200 골드마일리지)", baseRate: 0.02, softStart: 201, softStep: 0, hardPity: 200, featuredShare: 1.0, hasGuarantee: false, costPerPullKrw: 2600 },
  custom:  { name: "직접 입력 (Custom)", baseRate: 0.01, softStart: 70, softStep: 0.05, hardPity: 100, featuredShare: 0.5, hasGuarantee: true, costPerPullKrw: 2500 }
};

function singlePullRate(pityCountNext, preset) {
  if (pityCountNext >= preset.hardPity) return 1.0;
  if (pityCountNext >= preset.softStart && preset.softStep > 0) {
    return Math.min(1.0, preset.baseRate + (pityCountNext - preset.softStart + 1) * preset.softStep);
  }
  return preset.baseRate;
}

// Exact Markov DP for probability of getting >= 1 featured unit within N pulls
function calcGachaPity(presetKey, currentPity, isGuaranteed, availablePulls, costPerPullKrw) {
  const p = GACHA_PRESETS[presetKey] || GACHA_PRESETS.genshin;
  const maxPity = p.hardPity;
  const pulls = Math.min(400, Math.max(1, Math.round(availablePulls)));
  const startPity = Math.min(maxPity - 1, Math.max(0, Math.round(currentPity)));
  const unitCost = Math.max(0, costPerPullKrw != null ? costPerPullKrw : p.costPerPullKrw);

  // State: (pity 0..maxPity-1, guaranteed 0|1) -> probability of NOT having featured yet
  let dp0 = new Float64Array(maxPity); // 50:50 state
  let dp1 = new Float64Array(maxPity); // guaranteed state
  if (isGuaranteed || !p.hasGuarantee) dp1[startPity] = 1.0;
  else dp0[startPity] = 1.0;

  let probGotFeatured = 0.0;
  const curve = [];
  let pullsFor50 = null, pullsFor75 = null, pullsFor90 = null;

  // Hard cap pulls to guarantee featured
  const maxNeededFor100 = p.hasGuarantee
    ? (isGuaranteed ? (maxPity - startPity) : (maxPity - startPity + maxPity))
    : (maxPity - startPity);

  const simMax = Math.max(pulls, maxNeededFor100);
  let probAtAvailable = 0.0;

  for (let step = 1; step <= simMax; step++) {
    const next0 = new Float64Array(maxPity);
    const next1 = new Float64Array(maxPity);

    for (let k = 0; k < maxPity; k++) {
      const rate = singlePullRate(k + 1, p);
      // From non-guaranteed state
      if (dp0[k] > 0) {
        const win5 = dp0[k] * rate;
        const miss5 = dp0[k] * (1 - rate);
        probGotFeatured += win5 * p.featuredShare;
        next1[0] += win5 * (1 - p.featuredShare);
        if (k + 1 < maxPity) next0[k + 1] += miss5;
      }
      // From guaranteed state (or direct featured like Blue Archive/NIKKE)
      if (dp1[k] > 0) {
        const win5 = dp1[k] * rate;
        const miss5 = dp1[k] * (1 - rate);
        probGotFeatured += win5;
        if (k + 1 < maxPity) next1[k + 1] += miss5;
      }
    }

    dp0 = next0;
    dp1 = next1;

    const clamped = Math.min(1.0, probGotFeatured);
    if (step === pulls) probAtAvailable = clamped;
    if (pullsFor50 === null && clamped >= 0.50) pullsFor50 = step;
    if (pullsFor75 === null && clamped >= 0.75) pullsFor75 = step;
    if (pullsFor90 === null && clamped >= 0.90) pullsFor90 = step;

    if (step <= pulls || step === maxNeededFor100) {
      curve.push({ pull: step, probPct: +(clamped * 100).toFixed(1) });
    }
  }

  return {
    presetName: p.name,
    probAtAvailablePct: +(probAtAvailable * 100).toFixed(1),
    pullsFor50: pullsFor50 || maxNeededFor100,
    pullsFor75: pullsFor75 || maxNeededFor100,
    pullsFor90: pullsFor90 || maxNeededFor100,
    maxNeededFor100: maxNeededFor100,
    shortfallFor100: Math.max(0, maxNeededFor100 - pulls),
    estCostAtAvailableKrw: pulls * unitCost,
    estCostFor100Krw: maxNeededFor100 * unitCost,
    estShortfallCostKrw: Math.max(0, maxNeededFor100 - pulls) * unitCost,
    curve: curve
  };
}

// 2. RPG Enhancement / Upgrade Probability & Expected Cost Calculator
function calcEnhancementProb(successRatePct, attempts, costPerTryKrw) {
  const p = Math.min(100, Math.max(0.01, successRatePct)) / 100;
  const n = Math.max(1, Math.round(attempts));
  const cost = Math.max(0, costPerTryKrw);

  const probSuccess = 1 - Math.pow(1 - p, n);
  const expectedTries = 1 / p;
  const tries50 = p >= 1 ? 1 : Math.ceil(Math.log(0.5) / Math.log(1 - p));
  const tries90 = p >= 1 ? 1 : Math.ceil(Math.log(0.1) / Math.log(1 - p));
  const tries99 = p >= 1 ? 1 : Math.ceil(Math.log(0.01) / Math.log(1 - p));

  return {
    probSuccessPct: +(probSuccess * 100).toFixed(2),
    probFailPct: +((1 - probSuccess) * 100).toFixed(2),
    expectedTries: +expectedTries.toFixed(1),
    tries50: tries50,
    tries90: tries90,
    tries99: tries99,
    expectedCost: Math.round(expectedTries * cost),
    worst90Cost: Math.round(tries90 * cost),
    attemptsCost: Math.round(n * cost)
  };
}

if (typeof module !== "undefined" && module.exports) {
  module.exports = { GACHA_PRESETS, calcGachaPity, calcEnhancementProb };
}
