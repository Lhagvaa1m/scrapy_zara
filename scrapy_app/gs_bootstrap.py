import os
from app.utils.sheets import open_doc, ensure_headers

DOC = os.getenv("GS_DOC_NAME", "SCRAPE_DB")

def main():
    sh = open_doc(DOC)
    for title, headers in [
        ("categories", [
            "cat_id","name","url","level","selected","id","section_name","redirect_category_id",
            "layout","content_type","grid_layout","seo_category_id","seo_keyword","seo_irrelevant",
            "hidden_in_menu","must_display_content","show_subcategories","is_divider","is_line_break",
            "is_title","has_all_subcategories_hidden","background_color","text_color","key",
            "is_redirected","is_selected","has_subcategories","irrelevant","menu_level",
            "full_path","category_link","subcategories_count"
        ]),
        ("products", ["prod_id","cat_id","name","url","price","selected"]),
        ("product_details", ["prod_id","name","price","currency","description","materials","images","attrs_json","source_url","scraped_at"]),
    ]:
        try:
            ws = sh.worksheet(title)
        except Exception:
            ws = sh.add_worksheet(title=title, rows=1000, cols=26)
        ensure_headers(ws, headers)
    print("✅ Sheets ready:", DOC)

if __name__ == "__main__":
    main()
