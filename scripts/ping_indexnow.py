#!/usr/bin/env python3
"""Submit all UtilKey sitemap URLs to IndexNow (Bing, ChatGPT Search, Perplexity, DuckDuckGo, Yandex)."""
import json
import os
import re
import urllib.request

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
KEY = "e8b4f7c2a9d14e6b8f0a3c5d7e2f1a9c"
HOST = "utilkey.com"
KEY_LOCATION = f"https://{HOST}/{KEY}.txt"

sm_path = os.path.join(ROOT, "dist", "sitemap.xml")
if not os.path.exists(sm_path):
    sm_path = os.path.join(ROOT, "sitemap.xml")
sm = open(sm_path, encoding="utf-8").read()
urls = re.findall(r"<loc>(.*?)</loc>", sm)
payload = {
    "host": HOST,
    "key": KEY,
    "keyLocation": KEY_LOCATION,
    "urlList": urls,
}
req = urllib.request.Request(
    "https://api.indexnow.org/indexnow",
    data=json.dumps(payload).encode("utf-8"),
    headers={"Content-Type": "application/json; charset=utf-8", "User-Agent": "UtilKey-IndexNow/1.0"},
    method="POST",
)
with urllib.request.urlopen(req, timeout=20) as resp:
    body = resp.read().decode("utf-8", "ignore")
    print(f"IndexNow HTTP {resp.status} for {len(urls)} URLs: {body or 'OK'}")
