import scrapy

class CategoryItem(scrapy.Item):
    # Basic fields
    cat_id = scrapy.Field()
    name = scrapy.Field()
    url = scrapy.Field()
    level = scrapy.Field()
    selected = scrapy.Field()
    
    # Extended fields from JSON API
    id = scrapy.Field()  # Numeric category ID from API
    section_name = scrapy.Field()
    redirect_category_id = scrapy.Field()
    layout = scrapy.Field()
    content_type = scrapy.Field()
    grid_layout = scrapy.Field()
    
    # SEO Information
    seo_category_id = scrapy.Field()
    seo_keyword = scrapy.Field()
    seo_irrelevant = scrapy.Field()
    hidden_in_menu = scrapy.Field()
    
    # Attributes
    must_display_content = scrapy.Field()
    show_subcategories = scrapy.Field()
    is_divider = scrapy.Field()
    is_line_break = scrapy.Field()
    is_title = scrapy.Field()
    has_all_subcategories_hidden = scrapy.Field()
    
    # Visual styling
    background_color = scrapy.Field()
    text_color = scrapy.Field()
    
    # Category properties
    key = scrapy.Field()
    is_redirected = scrapy.Field()
    is_selected = scrapy.Field()
    has_subcategories = scrapy.Field()
    irrelevant = scrapy.Field()
    menu_level = scrapy.Field()
    
    # Additional metadata
    full_path = scrapy.Field()
    category_link = scrapy.Field()
    subcategories_count = scrapy.Field()

class ProductListItem(scrapy.Item):
    prod_id = scrapy.Field()
    cat_id = scrapy.Field()
    name = scrapy.Field()
    url = scrapy.Field()
    price = scrapy.Field()
    selected = scrapy.Field()

class ProductDetailItem(scrapy.Item):
    prod_id = scrapy.Field()
    name = scrapy.Field()
    price = scrapy.Field()
    currency = scrapy.Field()
    description = scrapy.Field()
    materials = scrapy.Field()
    images = scrapy.Field()
    attrs_json = scrapy.Field()
    source_url = scrapy.Field()
    scraped_at = scrapy.Field()
