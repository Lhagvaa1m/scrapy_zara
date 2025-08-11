import re, json, scrapy
from app.items import CategoryItem
from app.utils.normalize import safe_strip

class CategoriesSpider(scrapy.Spider):
    name = "categories"
    custom_settings = {
        "DOWNLOAD_DELAY": 1,
        "RANDOMIZE_DOWNLOAD_DELAY": True,
        "CONCURRENT_REQUESTS": 2,
        "ITEM_PIPELINES": {
            "app.csv_pipeline.CSVPipeline": 200,
            # "app.pipelines.SheetsPipeline": 300,  # Disabled for CSV export
        },
    }

    def __init__(self, start_url=None, *args, **kwargs):
        super().__init__(*args, **kwargs)
        # Use single main categories API endpoint
        self.start_urls = [
            "https://www.zara.cn/cn/en/categories?ajax=true",  # Main categories API
        ]

    def parse(self, response):
        """Parse JSON response from main categories API"""
        try:
            data = json.loads(response.text)
            categories = data.get("categories", [])
            
            for category in categories:
                yield from self.process_category(category, level=1)
                
        except json.JSONDecodeError:
            self.logger.error(f"Failed to parse JSON from {response.url}")
        except Exception as e:
            self.logger.error(f"Error processing response from {response.url}: {e}")

    def process_category(self, category, level=1, parent_path=""):
        """Recursively process category and its subcategories"""
        
        # Extract basic information
        cat_id = str(category.get("id", ""))
        name = safe_strip(category.get("name", ""))
        section_name = safe_strip(category.get("sectionName", ""))
        
        # Build category URL
        seo_info = category.get("seo", {})
        seo_keyword = safe_strip(seo_info.get("keyword", ""))
        seo_category_id = seo_info.get("seoCategoryId", "")
        
        # Construct category URL based on seo keyword (removed /s- prefix)
        if seo_keyword:
            category_url = f"https://www.zara.cn/cn/en/{seo_keyword}-l{cat_id}.html"
            if seo_category_id:
                category_url += f"?v1={seo_category_id}"
        else:
            category_url = f"https://www.zara.cn/cn/en/category-{cat_id}.html"
        
        # Extract SEO information
        seo_irrelevant = seo_info.get("irrelevant", False)
        hidden_in_menu = seo_info.get("isHiddenInMenu", False)
        
        # Extract attributes
        attributes = category.get("attributes", {})
        must_display_content = attributes.get("mustDisplayContent", False)
        show_subcategories = attributes.get("showSubcategories", False)
        is_divider = attributes.get("isDivider", False)
        is_line_break = attributes.get("isLineBreak", False)
        is_title = attributes.get("isTitle", False)
        has_all_subcategories_hidden = attributes.get("hasAllSubcategoriesHidden", False)
        
        # Extract styling
        styles = category.get("styles", {})
        background_color = safe_strip(styles.get("backgroundColor", ""))
        text_color = safe_strip(styles.get("color", ""))
        
        # Extract other properties
        redirect_category_id = category.get("redirectCategoryId", "")
        layout = safe_strip(category.get("layout", ""))
        content_type = safe_strip(category.get("contentType", ""))
        grid_layout = safe_strip(category.get("gridLayout", ""))
        key = safe_strip(category.get("key", ""))
        is_redirected = category.get("isRedirected", False)
        is_selected = category.get("isSelected", False)
        has_subcategories = category.get("hasSubcategories", False)
        irrelevant = category.get("irrelevant", False)
        menu_level = category.get("menuLevel", level)
        
        # Count subcategories
        subcategories = category.get("subcategories", [])
        subcategories_count = len(subcategories)
        
        # Build full path
        current_path = f"{parent_path}/{name}" if parent_path else f"/{section_name}/{name}"
        
        # Create CategoryItem
        yield CategoryItem(
            cat_id=cat_id,
            name=name,
            url=category_url,
            level=level,
            selected="FALSE",
            id=category.get("id"),
            section_name=section_name,
            redirect_category_id=str(redirect_category_id) if redirect_category_id else "",
            layout=layout,
            content_type=content_type,
            grid_layout=grid_layout,
            seo_category_id=str(seo_category_id) if seo_category_id else "",
            seo_keyword=seo_keyword,
            seo_irrelevant=seo_irrelevant,
            hidden_in_menu=hidden_in_menu,
            must_display_content=must_display_content,
            show_subcategories=show_subcategories,
            is_divider=is_divider,
            is_line_break=is_line_break,
            is_title=is_title,
            has_all_subcategories_hidden=has_all_subcategories_hidden,
            background_color=background_color,
            text_color=text_color,
            key=key,
            is_redirected=is_redirected,
            is_selected=is_selected,
            has_subcategories=has_subcategories,
            irrelevant=irrelevant,
            menu_level=menu_level,
            full_path=current_path,
            category_link=category_url,
            subcategories_count=subcategories_count,
        )
        
        # Process subcategories recursively
        for subcategory in subcategories:
            yield from self.process_category(subcategory, level=level+1, parent_path=current_path)