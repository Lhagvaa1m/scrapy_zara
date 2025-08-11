# 🚀 Zara Scraper Setup Guide

## ✅ Completed Setup

Your Zara scraper project has been configured with the following:

### 📁 Files Created:
- ✅ `secrets/sa.json` - Service account credentials
- ✅ `.env` - Environment configuration 
- ✅ `.env.example` - Template for other users
- ✅ `.gitignore` - Protects sensitive files
- ✅ `README.md` - Comprehensive documentation

### 🔧 Service Account Configuration:
- **Project ID:** `zarascrape`
- **Service Account Email:** `zarascrape@zarascrape.iam.gserviceaccount.com`
- **Permissions:** Google Sheets API + Drive API access

## 🎯 Next Steps

### 1. Create Google Spreadsheet
```bash
# Go to Google Sheets: https://sheets.google.com
# Create a new spreadsheet
# Name it: "ZARA_SCRAPE_DB" (or update GS_DOC_NAME in .env)
```

### 2. Share with Service Account
```bash
# In your Google Spreadsheet:
# Click "Share" button
# Add: zarascrape@zarascrape.iam.gserviceaccount.com
# Permission: Editor
# Click "Send"
```

### 3. Test Connection
```bash
cd scrapy_app

# Set environment variables (Windows PowerShell):
$Env:GS_DOC_NAME="ZARA_SCRAPE_DB"
$Env:GOOGLE_APPLICATION_CREDENTIALS="../secrets/sa.json"

# Initialize Google Sheets:
python gs_bootstrap.py
```

### 4. Install Dependencies
```bash
# From project root:
pip install -r requirements.txt
```

### 5. Run Scrapers
```bash
# 1. Scrape categories
scrapy crawl categories -a start_url="https://www.zara.cn/cn/en/"

# 2. In Google Sheets, mark selected=TRUE for desired categories

# 3. Scrape products from selected categories  
scrapy crawl productlist -a doc_name="ZARA_SCRAPE_DB"

# 4. In Google Sheets, mark selected=TRUE for desired products

# 5. Scrape detailed product information
scrapy crawl productdetail -a doc_name="ZARA_SCRAPE_DB"
```

## 🛡️ Security Notes

- ✅ Service account credentials are secured in `secrets/` folder
- ✅ `.gitignore` prevents accidental commits of sensitive files
- ✅ Environment variables used for configuration

## 🚨 Troubleshooting

### Permission Denied Error:
```bash
# Ensure your Google Spreadsheet is shared with:
# zarascrape@zarascrape.iam.gserviceaccount.com
```

### File Not Found Error:
```bash
# Verify paths:
# From scrapy_app/ directory, credentials should be at: ../secrets/sa.json
```

### Environment Variables (Windows):
```powershell
# Set variables manually if .env doesn't work:
$Env:GS_DOC_NAME="YOUR_SPREADSHEET_NAME"
$Env:GOOGLE_APPLICATION_CREDENTIALS="../secrets/sa.json"
```

## 📊 Expected Google Sheets Structure

After running `gs_bootstrap.py`, you'll have 3 worksheets:

1. **categories** - Product categories from Zara
2. **products** - Product listings from selected categories  
3. **product_details** - Detailed product information

## 🔄 Workflow Summary

1. **Categories** → Select interesting categories
2. **Products** → Get product lists from selected categories
3. **Details** → Get full product info from selected products
4. **Analysis** → Use Google Sheets for data analysis

Your setup is complete and ready to use! 🎉 