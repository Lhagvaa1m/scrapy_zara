import os

BOT_NAME = "app"
SPIDER_MODULES = ["app.spiders"]
NEWSPIDER_MODULE = "app.spiders"

ROBOTSTXT_OBEY = False
DOWNLOAD_DELAY = float(os.getenv("DOWNLOAD_DELAY", "0.8"))
RANDOMIZE_DOWNLOAD_DELAY = True
CONCURRENT_REQUESTS = int(os.getenv("CONCURRENT_REQUESTS", "8"))
RETRY_TIMES = int(os.getenv("RETRY_TIMES", "3"))

DEFAULT_REQUEST_HEADERS = {
    "accept": "text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8",
    "accept-language": "en-US,en;q=0.9,zh-CN;q=0.8",
    "cache-control": "no-cache",
    "pragma": "no-cache",
    "upgrade-insecure-requests": "1",
    "user-agent": os.getenv("UA","Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0 Safari/537.36")
}

DOWNLOADER_MIDDLEWARES = {
    "scrapy.downloadermiddlewares.retry.RetryMiddleware": 90,
    "scrapy.downloadermiddlewares.redirect.MetaRefreshMiddleware": 80,
    "scrapy.downloadermiddlewares.redirect.RedirectMiddleware": 70,
}

ITEM_PIPELINES = {
    "app.pipelines.SheetsPipeline": 300,
}
