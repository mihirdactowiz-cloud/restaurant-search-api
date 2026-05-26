from headers import HEADERS
from curl_cffi import requests

def get_place_id(location: str):

    url = "https://www.swiggy.com/dapi/misc/place-autocomplete"

    payload = {
        "input": location,
        "types": []
    }

    response = requests.post(
        url,
        headers=HEADERS,   
        json=payload,
        impersonate="chrome124"
    )

    print(response.status_code)
    print(response.text[:500])
    data = response.json()

    if not data.get("data"):
        return None

    return data["data"][0]["place_id"]


def get_lat_lng(place_id: str):

    url = "https://www.swiggy.com/dapi/misc/address-recommend"

    payload = {
        "place_id": place_id
    }

    response = requests.post(
        url,
        headers=HEADERS,
        json=payload,
        impersonate="chrome124"
    )

    print(response.status_code)
    print(response.text[:500])
    data = response.json()

    location = data["data"][0]["geometry"]["location"]

    return {
        "lat": location["lat"],
        "lng": location["lng"]
    }


def search_restaurants(lat, lng, keyword):

    url = "https://www.swiggy.com/dapi/restaurants/search/v3"

    params = {
        "lat": lat,
        "lng": lng,
        "str": keyword,
        "trackingId": "undefined",
        "submitAction": "ENTER"
    }

    response = requests.get(
        url,
        headers=HEADERS,
        params=params,
        impersonate="chrome124"
    )

    print(response.status_code)
    print(response.text[:1000])

    return response.json()

def get_search_suggest(lat, lng, keyword):

    url = "https://www.swiggy.com/mapi/restaurants/search/suggest"

    params = {
        "lat": lat,
        "lng": lng,
        "str": keyword,
        "includeIMItem": "true"
    }

    response = requests.get(
        url,
        headers=HEADERS,
        params=params,
        impersonate="chrome124"
    )
    
    print(response.status_code)
    print(response.text[:500])

    data = response.json()
    suggestions = data.get("data", {}).get("suggestions", [])

    for item in suggestions:
        if item.get("type") == "RESTAURANT":

            return {
                "trackingId": data.get("tid"),
                "metadata": item.get("metadata"),
                "text": item.get("text")
            }

    return None


def extract_restaurants(data):

    restaurants = []
    added_ids = set()

    cards = data.get("data", {}).get("cards", [])

    def add_restaurant(info):
        restaurant_id = info.get("id")

        if not restaurant_id:
            return

        if restaurant_id in added_ids:
            return

        added_ids.add(restaurant_id)
        restaurants.append({
            "id": restaurant_id,
            "name": info.get("name"),
            "rating": info.get("avgRating"),
            "rating_count": info.get("totalRatingsString"),
            "cost_for_two": info.get("costForTwoMessage"),
            "cuisines": info.get("cuisines"),
            "area": info.get("areaName"),
            "locality": info.get("locality"),
            "address": info.get("address"),
            "delivery_time": info.get("sla", {}).get("slaString"),
            "last_mile": info.get("sla", {}).get("lastMileTravelString"),
            "image": info.get("cloudinaryImageId"),
            "is_open": info.get("availability", {}).get("opened")
        })

    for card in cards:
        try:
            grouped = (card.get("groupedCard", {}).get("cardGroupMap", {}))
            for section in grouped.values():
                for item in section.get("cards", []):
                    try:
                        restaurant_data = (item.get("card").get("card").get("restaurant"))

                        if not restaurant_data:
                            continue

                        info = restaurant_data.get("info", {})
                        add_restaurant(info)

                    except Exception as e:
                        print("ITEM ERROR:", e)

        except Exception as e:
            print("CARD ERROR:", e)

        if len(restaurants) >= 10:
            break

    return restaurants[:10]


def get_swiggy_restaurants(location, keyword):

    # STEP 1  PLACE ID
    place_id = get_place_id(location)

    if not place_id:
        return {
            "success": False,
            "message": "Place ID not found"
        }

    # STEP 2  LAT LNG
    coordinates = get_lat_lng(place_id)

    # STEP 3  SEARCH
    raw_data = search_restaurants(
        coordinates["lat"],
        coordinates["lng"],
        keyword
    )

    # STEP 4  EXTRACT
    restaurants = extract_restaurants(raw_data)

    return {
        "success": True,
        "location": location,
        "keyword": keyword,
        "total_restaurants": len(restaurants),
        "restaurants": restaurants
    }