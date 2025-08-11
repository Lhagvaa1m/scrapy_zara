import json, re

def first_json_in_scripts(html):
    # Try to find JSON blobs commonly used by modern sites (Next.js, data states, ld+json)
    # 1) <script type="application/ld+json"> ... </script>
    m = re.search(r'<script[^>]*type=["\']application/ld\+json["\'][^>]*>(.*?)</script>', html, re.S|re.I)
    if m:
        try:
            data = json.loads(m.group(1))
            return data
        except Exception:
            pass
    # 2) window.__NEXT_DATA__ = {...};
    m = re.search(r'__NEXT_DATA__\s*=\s*(\{.*?\})\s*;', html, re.S)
    if m:
        try:
            return json.loads(m.group(1))
        except Exception:
            pass
    # 3) Any script JSON object heuristic
    m = re.search(r'<script[^>]*>\s*(\{\s*\"[\w-]+\"\s*:\s*.*?\})\s*</script>', html, re.S)
    if m:
        try:
            return json.loads(m.group(1))
        except Exception:
            pass
    return None

def safe_strip(x):
    return (x or "").strip()

def uniq(seq):
    seen = set()
    out = []
    for x in seq:
        if x not in seen:
            out.append(x)
            seen.add(x)
    return out
