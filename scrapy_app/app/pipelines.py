import os, datetime as dt
from app.utils.sheets import open_sheet, upsert_rows

DOC = os.getenv("GS_DOC_NAME", "SCRAPE_DB")

class SheetsPipeline:
    def open_spider(self, spider):
        self.doc = DOC
        self.batch = []  # Batch items to reduce API calls
        self.batch_size = 10  # Process in batches of 10
        
        if spider.name == "categories":
            self.ws = open_sheet(self.doc, "categories")
            self.key = "cat_id"
        elif spider.name == "productlist":
            self.ws = open_sheet(self.doc, "products")
            self.key = "prod_id"
        elif spider.name == "productdetail":
            self.ws = open_sheet(self.doc, "product_details")
            self.key = "prod_id"

    def process_item(self, item, spider):
        if spider.name == "productdetail":
            item["scraped_at"] = dt.datetime.utcnow().isoformat()
        
        # Add to batch instead of immediate processing
        self.batch.append(dict(item))
        
        # Process batch when it reaches batch_size
        if len(self.batch) >= self.batch_size:
            upsert_rows(self.ws, self.key, self.batch)
            self.batch = []  # Clear batch after processing
        
        return item
    
    def close_spider(self, spider):
        # Process remaining items in batch
        if self.batch:
            upsert_rows(self.ws, self.key, self.batch)
