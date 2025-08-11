# Local (No Docker) — Scrapy → Google Sheets

## 0) Python & venv
```bash
python -m venv .venv
# Windows
.\.venv\Scripts\activate
# macOS/Linux
source .venv/bin/activate
pip install -r requirements.txt
```

## 1) Google Service Account
- Put your SA JSON at `secrets/sa.json` (create folder `secrets/`).
- Share your Spreadsheet with the SA email as **Editor**.
- Copy `.env.example` to `.env` and set:
  - `GS_DOC_NAME` = your Spreadsheet name
  - `GOOGLE_APPLICATION_CREDENTIALS` = `secrets/sa.json`

> On Windows, environment variables from `.env` are not auto-loaded by Scrapy.
> Either set them in your shell or use `setx`/`$Env:` to export before running.

## 2) Initialize Sheets (headers)
```bash
# from scrapy_app/
python gs_bootstrap.py
```

## 3) Run spiders
```bash
# from scrapy_app/
# A) Categories
scrapy crawl categories -a start_url="https://www.zara.cn/cn/en/"

# Then in Google Sheets: mark selected=TRUE on desired categories.

# B) Product list
scrapy crawl productlist -a doc_name="%GS_DOC_NAME%"    # Windows PowerShell: use $Env:GS_DOC_NAME
# or simply: scrapy crawl productlist -a doc_name="SCRAPE_DB"

# Then mark selected=TRUE on desired products.

# C) Product details
scrapy crawl productdetail -a doc_name="%GS_DOC_NAME%"
```

## Tips
- Tune speed via env: `DOWNLOAD_DELAY`, `CONCURRENT_REQUESTS`, `RETRY_TIMES`.
- If Zara changes markup, adjust selectors in `spiders/*.py` (JSON-first then DOM fallback).

