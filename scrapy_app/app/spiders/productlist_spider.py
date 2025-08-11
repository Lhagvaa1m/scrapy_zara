import scrapy, re
from app.items import ProductListItem
from app.utils.sheets import open_sheet
from app.utils.normalize import safe_strip, first_json_in_scripts

class ProductListSpider(scrapy.Spider):
    name = "productlist"

    def __init__(self, doc_name=None, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.doc_name = doc_name

    def start_requests(self):
        ws = open_sheet(self.doc_name, "categories")
        rows = ws.get_all_records()
        for r in rows:
            if str(r.get("selected","")).upper() == "TRUE":
                url = r["url"]
                yield scrapy.Request(url, callback=self.parse_list, cb_kwargs={"cat_id": r["cat_id"]})

    def parse_list(self, response, cat_id):
        html = response.text
        data = first_json_in_scripts(html)
        emitted = 0

        def emit(name, purl):
            nonlocal emitted
            m = re.search(r"-p(\d+)", purl)
            if not m:
                return
            pid = m.group(1)
            emitted += 1
            return ProductListItem(
                prod_id=pid,
                cat_id=cat_id,
                name=name or pid,
                url=purl,
                price="",
                selected="FALSE",
            )

        # JSON first
        if data:
            # Common ld+json product list patterns
            def walk(d):
                if isinstance(d, dict):
                    # Products under "itemListElement"
                    if "itemListElement" in d:
                        for it in d["itemListElement"]:
                            if isinstance(it, dict):
                                item = it.get("item") or it
                                name = safe_strip(item.get("name",""))
                                url = item.get("url") or item.get("@id")
                                if url:
                                    x = emit(name, response.urljoin(url))
                                    if x: yield x
                    for v in d.values():
                        if isinstance(v, (dict, list)):
                            for x in walk(v):
                                yield x
                elif isinstance(d, list):
                    for x in d:
                        for y in walk(x):
                            yield y

            for x in walk(data):
                yield x

        # Fallback: DOM
        if emitted == 0:
            for card in response.css("a[href*='-p']"):
                purl = response.urljoin(card.attrib.get("href",""))
                name = safe_strip(card.css("::text").get())
                x = emit(name, purl)
                if x: yield x

        # Paging
        next_url = response.css("a[rel='next']::attr(href)").get()
        if next_url:
            yield response.follow(next_url, callback=self.parse_list, cb_kwargs={"cat_id": cat_id})
