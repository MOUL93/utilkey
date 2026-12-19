#!/usr/bin/env python3
"""Lean Smoke Test Suite for UtilKey (v2) — verifies Step A (review) & Step B (full)."""
import os
import re
import subprocess
import sys
import unittest
import xml.etree.ElementTree as ET

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DIST = os.path.join(ROOT, "dist")
BASE_URL = "https://utilkey.com"
PRUNED_PATTERNS = (
    "/game/",
    "/tools/",
    "us-mortgage",
    "compound-interest-fire",
    "freelance-rate-calculator",
    "creator-revenue-calculator",
    "gacha-pity",
)


def _read(path):
    with open(path, encoding="utf-8") as f:
        return f.read()


def _run_build(step_b=False):
    env = os.environ.copy()
    if step_b:
        env["UTILKEY_STEP_B"] = "1"
    else:
        env.pop("UTILKEY_STEP_B", None)
    return subprocess.run(
        [sys.executable, os.path.join(ROOT, "scripts", "build.py")],
        cwd=ROOT,
        env=env,
        capture_output=True,
        text=True,
        check=False,
    )


def _url_to_dist_path(url_path):
    clean = url_path.split("?", 1)[0].split("#", 1)[0]
    if clean == "/":
        return os.path.join(DIST, "index.html")
    if clean.endswith("/"):
        return os.path.join(DIST, clean.lstrip("/"), "index.html")
    cand_html = os.path.join(DIST, clean.lstrip("/") + ".html")
    if os.path.exists(cand_html):
        return cand_html
    return os.path.join(DIST, clean.lstrip("/"))


def _all_dist_html():
    out = []
    for dirpath, _, filenames in os.walk(DIST):
        for fn in filenames:
            if fn.endswith(".html"):
                out.append(os.path.join(dirpath, fn))
    return sorted(out)


class UtilKeySmokeTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        res = _run_build(step_b=False)
        assert res.returncode == 0, f"Step A build failed:\n{res.stderr}"

    def test_01_js_syntax_and_runtime_ssot(self):
        assets_dir = os.path.join(DIST, "assets")
        js_files = [os.path.join(assets_dir, f) for f in os.listdir(assets_dir) if f.endswith(".js")]
        self.assertIn(os.path.join(assets_dir, "rates.js"), js_files)
        for jf in js_files:
            r = subprocess.run(["node", "--check", jf], capture_output=True, text=True)
            self.assertEqual(r.returncode, 0, f"JS syntax error in {jf}: {r.stderr}")

        # Verify rates.js + kr-calc.js + en-calc.js execute cleanly together in Node
        probe = (
            "const fs=require('fs'), vm=require('vm');"
            "const ctx={globalThis:{}, window:{}};"
            "ctx.globalThis=ctx; ctx.window=ctx;"
            "vm.createContext(ctx);"
            "for (const f of ['rates.js','kr-calc.js','en-calc.js']) {"
            "  vm.runInContext(fs.readFileSync('dist/assets/'+f,'utf8'), ctx);"
            "}"
            "const s=vm.runInContext('calcSalaryNetPay(5000,20,1,2027)', ctx);"
            "const a=vm.runInContext('calcAiApiCost(2000,2000,500,40,false,null,true)', ctx);"
            "if(!Number.isFinite(s.monthlyNet)||s.monthlyNet<=0) process.exit(2);"
            "if(!a.flash2027Impact||a.flash2027Impact.deltaMonthly<=0) process.exit(3);"
            "const ids=a.breakdown.map(m=>m.id);"
            "if(!ids.includes('gemini-4-hydrogen')||!ids.includes('gemini-4-neon')||!ids.includes('deepseek-v4-pro-offpeak')||!ids.includes('deepseek-v4-pro-peak')) process.exit(4);"
            "console.log(s.monthlyNet, a.flash2027Impact.deltaMonthly.toFixed(2), ids.length);"
        )
        r = subprocess.run(["node", "-e", probe], cwd=ROOT, capture_output=True, text=True)
        self.assertEqual(r.returncode, 0, f"Runtime SSOT probe failed: {r.stderr}")

        # Verify UtilShare.sync never triggers history.replaceState on initial load (prevents Googlebot JS redirects)
        share_probe = (
            "const fs=require('fs'), vm=require('vm');"
            "let calls=0, lastUrl=null; const listeners={};"
            "const els={a:{id:'a',type:'range',value:'15000'}};"
            "const ctx={"
            "  addEventListener:()=>{},"
            "  location:{pathname:'/kr/stress-dsr-loan-limit',search:'',origin:'https://utilkey.com',host:'utilkey.com',href:'https://utilkey.com/kr/stress-dsr-loan-limit'},"
            "  history:{replaceState:(_s,_t,u)=>{calls++; lastUrl=u;}},"
            "  document:{documentElement:{lang:'ko',classList:{add:()=>{}}},addEventListener:(e,fn)=>{listeners[e]=fn;},getElementById:(id)=>els[id]||null,querySelector:()=>null,createElement:()=>({style:{}})},"
            "  URLSearchParams, Object, String"
            "};"
            "ctx.window=ctx; ctx.globalThis=ctx; vm.createContext(ctx);"
            "vm.runInContext(fs.readFileSync('dist/assets/site.js','utf8'), ctx);"
            "vm.runInContext(\"UtilShare.sync(['a'])\", ctx);"
            "if(calls!==0) process.exit(10);"
            "vm.runInContext(\"UtilShare.sync(['a'], null, true)\", ctx);"
            "if(calls!==1||lastUrl!=='/kr/stress-dsr-loan-limit?a=15000') process.exit(11);"
            "console.log('UtilShare OK:', lastUrl);"
        )
        r2 = subprocess.run(["node", "-e", share_probe], cwd=ROOT, capture_output=True, text=True)
        self.assertEqual(r2.returncode, 0, f"UtilShare initial-load guard failed: {r2.stderr} {r2.stdout}")

        dsr_html = _read(os.path.join(DIST, "kr", "stress-dsr-loan-limit.html"))
        m = re.search(r'<input[^>]*id="dsr-inc"[^>]*>', dsr_html)
        self.assertIsNotNone(m, "dsr-inc input missing")
        min_v = int(re.search(r'min="(\d+)"', m.group(0)).group(1))
        step_v = int(re.search(r'step="(\d+)"', m.group(0)).group(1))
        self.assertEqual((15000 - min_v) % step_v, 0, f"dsr-inc snaps 15000 (min={min_v}, step={step_v})")

    def test_02_xml_sitemap_rss_and_pruned_absence(self):
        sm_tree = ET.parse(os.path.join(DIST, "sitemap.xml"))
        ns = {"s": "http://www.sitemaps.org/schemas/sitemap/0.9"}
        locs = [el.text for el in sm_tree.findall("s:url/s:loc", ns)]
        self.assertEqual(len(locs), 38)  # Step A: Home+3 hubs+14 KR+2 EN+6 flagship pSEO+8 guides+4 legal
        for loc in locs:
            for bad in PRUNED_PATTERNS:
                self.assertNotIn(bad, loc, f"Pruned URL in sitemap: {loc}")
            rel = loc.replace(BASE_URL, "", 1) or "/"
            fp = _url_to_dist_path(rel)
            self.assertTrue(os.path.exists(fp), f"Sitemap URL missing on disk: {loc} -> {fp}")
            self.assertNotIn("noindex", _read(fp).lower(), f"Noindex page leaked into sitemap: {loc}")

        rss_raw = _read(os.path.join(DIST, "rss.xml"))
        ET.fromstring(rss_raw)
        llms_raw = _read(os.path.join(DIST, "llms.txt"))
        for bad in PRUNED_PATTERNS:
            self.assertNotIn(bad, rss_raw)
            self.assertNotIn(bad, llms_raw)

    def test_03_internal_links_and_iframe_embeds_resolve(self):
        for fp in _all_dist_html():
            html = _read(fp)
            for href in re.findall(r'href="(/[^"]*)"', html):
                target = _url_to_dist_path(href)
                self.assertTrue(os.path.exists(target), f"Broken internal link {href} in {fp}")
            for src in re.findall(r'<iframe[^>]+src="(/[^"]*)"', html):
                target = _url_to_dist_path(src)
                self.assertTrue(os.path.exists(target), f"Broken iframe embed {src} in {fp}")

    def test_04_no_broken_renders_and_clean_en_fonts(self):
        for fp in _all_dist_html():
            html = _read(fp)
            if '<html lang="en">' in html:
                self.assertNotIn("pretendard", html.lower(), f"Korean webfont loaded on EN page: {fp}")
            visible = re.sub(r"<(script|style)\b[^>]*>.*?</\1>", "", html, flags=re.S | re.I)
            visible = re.sub(r"<[^>]+>", " ", visible)
            for token in ("NaN", "undefined", "None"):
                self.assertNotRegex(visible, rf"\b{token}\b", f"Leak '{token}' in visible text of {fp}")

    def test_05_step_a_clean_review_and_guide_official_sources(self):
        for fp in _all_dist_html():
            html = _read(fp)
            self.assertNotIn("uk-ad-slot", html, f"Ad slot leaked in Step A: {fp}")
            self.assertNotIn("uk-partner-box", html, f"Affiliate box leaked in Step A: {fp}")

        guides_dir = os.path.join(DIST, "guides")
        guide_files = [f for f in os.listdir(guides_dir) if f.endswith(".html") and f != "index.html"]
        self.assertEqual(len(guide_files), 8)
        for gf in guide_files:
            html = _read(os.path.join(guides_dir, gf))
            ext_links = re.findall(r'<a[^>]+href="https://[^"]+"', html)
            self.assertGreaterEqual(len(ext_links), 2, f"Guide missing 1st-party external citations: {gf}")

    def test_06_step_b_activation_dry_run(self):
        try:
            res = _run_build(step_b=True)
            self.assertEqual(res.returncode, 0, res.stderr)
            sm_tree = ET.parse(os.path.join(DIST, "sitemap.xml"))
            ns = {"s": "http://www.sitemaps.org/schemas/sitemap/0.9"}
            locs = [el.text for el in sm_tree.findall("s:url/s:loc", ns)]
            self.assertEqual(len(locs), 64)  # Step B: 38 + 26 secondary pSEO pages unlocked
            ai_html = _read(os.path.join(DIST, "en", "ai-api-cost-calculator.html"))
            self.assertIn('data-slot-type="mid"', ai_html)
            self.assertIn('data-slot-type="bottom"', ai_html)
            self.assertIn('rel="sponsored noopener noreferrer"', ai_html)
            self.assertIn("affiliate links", ai_html.lower())
        finally:
            res_restore = _run_build(step_b=False)
            self.assertEqual(res_restore.returncode, 0, res_restore.stderr)


if __name__ == "__main__":
    unittest.main()
