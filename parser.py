
from request_data import request
from lxml import html
import re 
import json

def get_page_json(url):
    data = request(url)
    with open('data2.html','w',encoding='utf-8') as f:
        f.write(data.get('response'))
    tree = html.fromstring(data.get('response'))
    script = tree.xpath("//script/text()")
    for s in script:
        if 'window.__PRELOADED_STATE__' in s[:1000]:
            match = re.search(r'JSON\.parse\("(.*)"\)', s)
            json_str = match.group(1)
            json_str = json_str.encode().decode('unicode_escape')
            break

    resturant_response = json.loads(json_str)
    return resturant_response     

def parser(url):
    data = get_page_json(url)
    restaurants = []

    # SEARCH PAGE
    search_page = data.get("pages", {}).get("search", {})

    if not search_page:
        return restaurants

    # DYNAMIC SEARCH KEY
    first_key = list(search_page.keys())[0]

    all_data = (search_page.get(first_key, {}).get("sections", {}).get("SECTION_SEARCH_RESULT", []))
    for a in all_data:
        try:
            info = a.get("info", {})
            if not info.get("name"):
                continue

            restaurants.append({
                "res_name": info.get("name"),
                "image": (info.get("image", {}).get("url")),
                "rating": float(info.get("rating", {}).get("aggregate_rating", 0)),
                "location": (info.get("locality", {}).get("name")),
                "address": (info.get("locality", {}).get("address")),
                "cusine": [c.get("name")for c in info.get("cuisine", [])]
            })

        except Exception as e:
            print("PARSER ERROR:", e)
            continue

    return restaurants[:10]