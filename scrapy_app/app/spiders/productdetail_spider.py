import scrapy, json
from app.items import ProductDetailItem
from app.utils.sheets import open_sheet
from app.utils.normalize import safe_strip, first_json_in_scripts, uniq

class ProductDetailSpider(scrapy.Spider):
    name = "productdetail"

    def __init__(self, doc_name=None, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.doc_name = doc_name

    def start_requests(self):
        ws = open_sheet(self.doc_name, "products")
        rows = ws.get_all_records()
        for r in rows:
            if str(r.get("selected","")).upper() == "TRUE":
                yield scrapy.Request(r["url"], callback=self.parse_detail, cb_kwargs={"prod_id": r["prod_id"], "source_url": r["url"]})

    def parse_detail(self, response, prod_id, source_url):
        html = response.text
        data = first_json_in_scripts(html)

        name = ""
        price = ""
        currency = "CNY"
        description = ""
        materials = ""
        images = []
        sizes = []
        colors = []

        def walk(d):
            nonlocal name, price, currency, description, images
            if isinstance(d, dict):
                if d.get("@type") == "Product":
                    name = name or safe_strip(d.get("name",""))
                    description = description or safe_strip(d.get("description",""))
                    imgs = d.get("image", [])
                    if isinstance(imgs, str):
                        imgs = [imgs]
                    images.extend(imgs)
                    offers = d.get("offers") or {}
                    if isinstance(offers, list):
                        offers = offers[0] if offers else {}
                    price = price or safe_strip(str(offers.get("price","")))
                    currency = offers.get("priceCurrency", currency) or currency
                for v in d.values():
                    walk(v)
            elif isinstance(d, list):
                for x in d:
                    walk(x)

        if data:
            walk(data)

        # DOM fallback
        if not name:
            name = safe_strip(response.css("h1::text, h1 *::text").get())
        if not description:
            description = " ".join([safe_strip(t.get()) for t in response.css('[data-qa="product-description"] *::text') if safe_strip(t.get())])
        if not price:
            price = safe_strip("".join(response.css('[data-qa="price"] ::text').getall()))
        if not images:
            images = [response.urljoin(x) for x in response.css("img::attr(src), img::attr(data-src)").getall()]

        sizes = [safe_strip(x) for x in response.css("[data-qa='size'] ::text, .size ::text").getall() if safe_strip(x)]
        colors = [safe_strip(x) for x in response.css("[data-qa='color-name'] ::text, .color-name ::text").getall() if safe_strip(x)]

        images = uniq(images)
        attrs = {"sizes": sizes, "colors": colors}
        yield ProductDetailItem(
            prod_id=prod_id,
            name=name,
            price=price,
            currency=currency,
            description=description,
            materials=materials,
            images=",".join(images),
            attrs_json=json.dumps(attrs, ensure_ascii=False),
            source_url=source_url,
        )
