# 🛍️ Zara Scraper → Google Sheets

A comprehensive Scrapy-based web scraper for Zara e-commerce data that automatically exports to Google Sheets.

## 🚀 Features

- **3-Stage Scraping Pipeline**: Categories → Product Lists → Product Details
- **Google Sheets Integration**: Automatic data export and synchronization
- **Intelligent Data Extraction**: JSON-first with DOM fallback
- **User Selection Workflow**: Mark items for processing in Google Sheets
- **Robust & Configurable**: Retry mechanisms, rate limiting, user-agent rotation

## 📋 Prerequisites

- Python 3.8+
- Google Service Account with Sheets API access
- Virtual environment (recommended)

## 🔧 Setup

### 1. Clone and Install

```bash
git clone <your-repo-url>
cd scrapy_zara
python -m venv .venv

# Windows
.\.venv\Scripts\activate

# macOS/Linux
source .venv/bin/activate

pip install -r requirements.txt
```

### 2. Google Service Account Setup

1. **Create Service Account:**
   - Go to [Google Cloud Console](https://console.cloud.google.com/)
   - Create new project or select existing
   - Enable Google Sheets API
   - Create Service Account
   - Download JSON key file

2. **Setup Credentials:**
   ```bash
   mkdir secrets
   # Save your service account JSON as secrets/sa.json
   ```

3. **Configure Environment:**
   ```bash
   cp .env.example .env
   # Edit .env with your settings:
   # GS_DOC_NAME=YOUR_SPREADSHEET_NAME
   ```

4. **Share Spreadsheet:**
   - Create a Google Spreadsheet
   - Share it with your service account email as **Editor**
   - Copy spreadsheet name to your `.env` file

### 3. Initialize Google Sheets

```bash
cd scrapy_app
python gs_bootstrap.py
```

This creates the required worksheets: `categories`, `products`, `product_details`

## 🕷️ Usage

### Step 1: Scrape Categories

```bash
cd scrapy_app
scrapy crawl categories -a start_url="https://www.zara.cn/cn/en/"
```

### Step 2: Select Categories
- Open your Google Spreadsheet
- Go to `categories` worksheet
- Set `selected=TRUE` for categories you want to scrape

### Step 3: Scrape Product Lists

```bash
scrapy crawl productlist -a doc_name="YOUR_SPREADSHEET_NAME"
```

### Step 4: Select Products
- Go to `products` worksheet in Google Sheets
- Set `selected=TRUE` for products you want detailed info for

### Step 5: Scrape Product Details

```bash
scrapy crawl productdetail -a doc_name="YOUR_SPREADSHEET_NAME"
```

## ⚙️ Configuration

### Environment Variables

| Variable | Description | Default |
|----------|-------------|---------|
| `GS_DOC_NAME` | Google Spreadsheet name | `SCRAPE_DB` |
| `GOOGLE_APPLICATION_CREDENTIALS` | Path to service account JSON | `secrets/sa.json` |
| `DOWNLOAD_DELAY` | Delay between requests (seconds) | `0.8` |
| `CONCURRENT_REQUESTS` | Number of concurrent requests | `8` |
| `RETRY_TIMES` | Number of retry attempts | `3` |
| `UA` | User-Agent string | Chrome Windows |

### Windows PowerShell Note

On Windows, you may need to set environment variables manually:
```powershell
$Env:GS_DOC_NAME="YOUR_SPREADSHEET_NAME"
$Env:GOOGLE_APPLICATION_CREDENTIALS="secrets/sa.json"
```

## 📊 Data Structure

### Categories
- `cat_id`: Category identifier
- `name`: Category name
- `url`: Category URL
- `level`: Category hierarchy level
- `selected`: Selection flag for processing

### Products
- `prod_id`: Product identifier
- `cat_id`: Parent category ID
- `name`: Product name
- `url`: Product URL
- `price`: Product price
- `selected`: Selection flag for processing

### Product Details
- `prod_id`: Product identifier
- `name`: Product name
- `price`: Current price
- `currency`: Price currency
- `description`: Product description
- `materials`: Material information
- `images`: Comma-separated image URLs
- `attrs_json`: JSON attributes (sizes, colors)
- `source_url`: Original product URL
- `scraped_at`: Timestamp

## 🛠️ Development

### Project Structure

```
scrapy_zara/
├── scrapy_app/
│   ├── app/
│   │   ├── spiders/          # Spider implementations
│   │   ├── utils/            # Helper functions
│   │   ├── items.py          # Data structures
│   │   ├── pipelines.py      # Data processing
│   │   └── settings.py       # Scrapy configuration
│   ├── gs_bootstrap.py       # Sheets initialization
│   └── scrapy.cfg           # Scrapy project config
├── secrets/                  # Service account credentials
├── requirements.txt          # Dependencies
└── README.md
```

### Adding New Spiders

1. Create new spider in `scrapy_app/app/spiders/`
2. Define corresponding Item in `items.py`
3. Update pipeline in `pipelines.py`
4. Add worksheet initialization in `gs_bootstrap.py`

## 🚨 Security Notes

- **Never commit secrets**: The `.gitignore` protects sensitive files
- **Service Account Permissions**: Grant minimal required permissions
- **Rate Limiting**: Respect target website's rate limits
- **Legal Compliance**: Ensure scraping complies with website terms

## 📄 License

This project is for educational purposes. Ensure compliance with target websites' terms of service and applicable laws.

## 🤝 Contributing

1. Fork the repository
2. Create feature branch (`git checkout -b feature/amazing-feature`)
3. Commit changes (`git commit -m 'Add amazing feature'`)
4. Push to branch (`git push origin feature/amazing-feature`)
5. Open Pull Request

## ⚠️ Disclaimer

This tool is for educational and research purposes. Users are responsible for complying with website terms of service and applicable laws. The authors are not responsible for any misuse of this software. 