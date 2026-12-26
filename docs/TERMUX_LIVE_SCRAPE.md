# Termux Live Scrape Mode

Goal: terminal reads grok.com chat DOM directly, no API.

## Tier 1 — text browser (zero deps)
```bash
pkg install lynx
lynx -dump https://grok.com
# or
pkg install w3m
w3m -dump https://grok.com
```
Good for static pages. Fails on JS-rendered chat.

## Tier 2 — headless Chromium (CDP, no X11)
```bash
pkg install nodejs-lts
# Install Playwright Core without downloading a second browser bundle.
mkdir -p "$HOME/.local/share/broccoli-playwright"
npm install --prefix "$HOME/.local/share/broccoli-playwright" playwright-core

# If Chromium is already supplied by the Kali PRoot rootfs, launch that one
# from its XFCE session with CDP bound to loopback only:
chromium --no-sandbox --disable-dev-shm-usage \
  --remote-debugging-address=127.0.0.1 --remote-debugging-port=9222 \
  --user-data-dir="$HOME/.cache/broccoli-chromium" about:blank

# Connect from Termux Node.js:
node -e 'const {chromium}=require(process.env.HOME+"/.local/share/broccoli-playwright/node_modules/playwright-core"); (async()=>{ const b=await chromium.connectOverCDP("http://127.0.0.1:9222"); const p=b.contexts()[0].pages()[0]; console.log(await p.title()); await b.close(); })().catch(e=>{console.error(e);process.exit(1)})'
```
See: github.com/Jobians/playwright-termux or github.com/aidoctor654-sys/constrained-browser-automation

## Tier 3 — AdGuard userscript injection
AdGuard for Android: Settings → Filtering → Userscripts.
Inject a script on grok.com that POSTs the chat container innerText to http://127.0.0.1:8787/ingest.
Termux runs a tiny listener that polls /ingest and feeds Broccoli.
AdGuard Extra is preinstalled on premium; custom scripts may need Tampermonkey-style GM APIs.

## Python alternative

If the automation client is Python rather than Node.js, the PyPI package is `playwright` (not `playwright-core`):

```bash
pip install playwright
```

Do not run `playwright install` when connecting to the existing Kali Chromium over CDP; that command downloads additional browser binaries and consumes hundreds of megabytes. Python's `playwright` package provides `chromium.connect_over_cdp()` for the same loopback endpoint.

## Resource guard
- Cap concurrent Chromium instances to 1.
- Kill browser on idle > 60s.
- Fall back to lynx if memory > 70%.
- Split long scrapes into chunks; outsource heavy parsing to a cheap worker if device is constrained.
