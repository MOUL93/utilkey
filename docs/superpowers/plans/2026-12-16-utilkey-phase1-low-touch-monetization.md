# UtilKey Phase 1 (v2): Low-Touch, Zero-Communication Monetization Refactoring Plan

> **Status:** Revised after 3-panel API roundtable review (SEO/AdSense Auditor, Low-Touch Automation Architect, Zero-Comm Monetization Strategist). Executed on branch `feat/phase1-v2-low-touch`.

**Goal:** Restructure `utilkey.com` into a clean, single-source-of-truth (`data/rates.json` + `dist/` build) Korean Tax/Finance & B2B FinOps calculator hub optimized to pass AdSense review first (Step A) and switch on high-viewability manual ads, full pSEO indexing, and self-serve cash affiliates immediately after approval (Step B) with near-zero ongoing maintenance.

**Architecture:** Separate generated output into `dist/` (Cloudflare Pages build: `python3 scripts/build.py`, output dir: `dist`), unify all 2026–2027 Korean statutory and LLM API pricing constants in `data/rates.json` (emitting `dist/assets/rates.js`), prune `/game/*`, 4 red-ocean `/en/*` finance tools, and `/tools/*` (retained in Git history) to eliminate topic dilution and return native `404`s without soft-404 redirects, embed existing calculators via `?embed=1` iframes on programmatic pages (0 new JS files), and gate AdSense slots, affiliates, and 26 secondary pSEO pages behind top-level flags in `scripts/build.py`.

**Tech Stack:** Python 3 (stdlib only), Vanilla JS ES6 (`assets/*.js`), Cloudflare Pages (`dist/`), `unittest` smoke suite (`tests/test_smoke.py`), `scripts/ping_indexnow.py`.

## Global Constraints

- `$0/mo` hosting on Cloudflare Pages; 100% browser-side calculations; zero communication/sales/CS required.
- Single source of truth: `data/rates.json` drives Python templates, `dist/assets/rates.js`, `kr-calc.js`, `en-calc.js`, `/about` tables, and `llms.txt`.
- English pages (`lang="en"`) never load Korean webfont `Pretendard`.
- Pruned URLs (`/game/*`, 4 `/en/*`, `/tools/*`, 2 guides) are excluded from `dist/`, `sitemap.xml`, `rss.xml`, and `llms.txt` with no fake `301`/`410` redirects.
- Two-stage activation in `scripts/build.py`:
  - **Step A (Pre-Approval Default):** `PSEO_FULL_INDEX = False` (6 flagship pSEO indexed, 26 `noindex, follow`), `ADSENSE_ENABLED = False`, `AFFILIATES_ENABLED = False`.
  - **Step B (Post-Approval Switch):** Flip flags to `True`, insert manual AdSense slot IDs (`RESULT_TOP`, `MID`, `BOTTOM`) and self-serve affiliate URLs (Coupang Partners, Korean auto-approved CPA, Make.com, Rewardful/Plausible), push, and run `python3 scripts/ping_indexnow.py`.

## Tasks

- [ ] **Task 1: `dist/` Build Split, Vertical Pruning & `data/rates.json` SSOT**
  - Create `data/rates.json` and update `scripts/build.py` to output into `dist/`, copy static assets (`assets/`, `ads.txt`, `robots.txt`, IndexNow key file), and generate `dist/assets/rates.js`.
  - Update `.gitignore` to ignore `dist/` and remove generated HTML/XML/txt build artifacts from Git root.
  - Prune `/game/*`, 4 red-ocean `/en/*` pages, `/tools/*`, and 2 pruned guides from `build.py`, `content_en.py`, `content_guides.py`, nav, sitemap, RSS, and `llms.txt`.
  - Conditionalize `Pretendard` webfont loading to `lang == "ko"` only.
  - Wire `assets/kr-calc.js`, `assets/en-calc.js`, and `scripts/content_programmatic.py` to read from `UTILKEY_RATES` / `data/rates.json`.

- [ ] **Task 2: Zero-JS pSEO Embeds, `PSEO_FULL_INDEX` Gate, E-E-A-T `/about` & Refined 8 Guides**
  - Add `UtilShare.hydrate(ids)` to `salary-net-pay`, `minimum-wage`, and `real-estate-acquisition-tax` in `scripts/content_kr.py` so all 6 pSEO target calculators accept URL query presets.
  - Embed `<iframe src="/kr/<calc>?embed=1&..." loading="lazy">` into all 32 pages in `scripts/content_programmatic.py` (0 new JS controllers).
  - Gate indexing with `PSEO_FULL_INDEX`: keep 6 flagship inflection-point pSEO pages indexed + in sitemap during Step A (`salary/5000`, `salary/10000`, `minimum-wage/40h`, `stress-dsr/8000`, `side-job-nhis/3000`, `severance/10000`), mark remaining 26 `noindex, follow` until Step B.
  - Strengthen `/about` with dynamic `rates.json` statutory table, official 1st-party government/vendor URLs, formula audit policy, and legal disclaimer; upgrade all 8 retained guides with official 1st-party links, dynamic `rates.json` comparison values, and concrete edge-case walkthroughs.

- [ ] **Task 3: Two-Stage Build-Time AdSense Slots & Self-Serve Cash Affiliates**
  - Add `ADSENSE_ENABLED`, `ADSENSE_SLOTS` (`RESULT_TOP`, `MID`, `BOTTOM`), and `AFFILIATES_ENABLED` + `AFFILIATE_MAP` (Coupang Partners, Korean auto-approved moving/tax CPA, Make.com, Rewardful/Plausible) directly inside `scripts/build.py`.
  - Render zero empty ad divs or affiliate boxes when flags are `False` (Step A); render clean manual `<ins class="adsbygoogle">` slots (no Above-the-Fold `TOP` ad) and `rel="sponsored noopener noreferrer"` + FTC/KFTC disclosure cards when `True` (Step B).
  - Clean unused runtime ad injection from `assets/site.js`.

- [ ] **Task 4: 40-Line Smoke Test Suite & `dist/sitemap.xml` IndexNow Update**
  - Update `scripts/ping_indexnow.py` to read `dist/sitemap.xml` (with fallback to `sitemap.xml`).
  - Create lean `tests/test_smoke.py` validating: `build.py` exit 0, `node --check assets/*.js` & `dist/assets/rates.js`, `dist/sitemap.xml` & `dist/rss.xml` valid XML + 1:1 file match + zero `noindex` in sitemap, zero broken internal `<a href="/...">` across all built HTML, zero `NaN`/`undefined`/`None` leaks, zero `pretendard` in `lang="en"` HTML, and official external citation links in all 8 guides.
  - Run full verification suite for both Step A (`False`) and Step B (`True` dry-run check).
