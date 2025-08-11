import csv
import os

class CSVPipeline:
    def open_spider(self, spider):
        if spider.name == "categories":
            self.filename = "zara_categories.csv"
            self.file = open(self.filename, 'w', newline='', encoding='utf-8')
            self.seen_categories = set()  # Track unique categories
            
            # All CategoryItem fields for CSV headers
            fieldnames = [
                "cat_id", "name", "url", "level", "selected", "id", "section_name", 
                "redirect_category_id", "layout", "content_type", "grid_layout", 
                "seo_category_id", "seo_keyword", "seo_irrelevant", "hidden_in_menu", 
                "must_display_content", "show_subcategories", "is_divider", "is_line_break", 
                "is_title", "has_all_subcategories_hidden", "background_color", "text_color", 
                "key", "is_redirected", "is_selected", "has_subcategories", "irrelevant", 
                "menu_level", "full_path", "category_link", "subcategories_count"
            ]
            
            self.writer = csv.DictWriter(self.file, fieldnames=fieldnames)
            self.writer.writeheader()
            
    def process_item(self, item, spider):
        if spider.name == "categories":
            # Use cat_id as unique identifier to avoid duplicates
            cat_id = item.get('cat_id', '')
            if cat_id not in self.seen_categories:
                self.seen_categories.add(cat_id)
                self.writer.writerow(dict(item))
                spider.logger.debug(f"Added unique category: {cat_id} - {item.get('name', '')}")
            else:
                spider.logger.debug(f"Skipped duplicate category: {cat_id} - {item.get('name', '')}")
        return item
        
    def close_spider(self, spider):
        if hasattr(self, 'file'):
            self.file.close()
            unique_count = len(self.seen_categories) if hasattr(self, 'seen_categories') else 0
            print(f"✅ {unique_count} unique categories saved to {self.filename}")
            if hasattr(self, 'seen_categories'):
                print(f"🔄 Removed duplicates from 4 endpoints")