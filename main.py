import uvicorn
from fastapi import FastAPI, HTTPException
from sqlalchemy.orm import Session
from parser import parser
from scrapers.swiggy import get_swiggy_restaurants

app = FastAPI()

@app.get("/restaurants")
def get_restaurants(
    platform: str,
    location: str,
    keyword: str
):

    # SWIGGY
    if platform.lower() == "swiggy":
        data = get_swiggy_restaurants(
            location=location,
            keyword=keyword
        )

        restaurants = data.get("restaurants", [])

    # ZOMATO
    elif platform.lower() == "zomato":
        try:
            url = (f"https://www.zomato.com/"f"{location.lower()}/delivery")
            restaurants = parser(url)

        except Exception as e:
            raise HTTPException(
                status_code=500,
                detail=str(e)
            )
    else:
        raise HTTPException(
            status_code=400,
            detail="Platform must be zomato or swiggy"
        )

    return {
        "success": True,
        "platform": platform,
        "location": location,
        "keyword": keyword,
        "total_restaurants": len(restaurants),
        "restaurants": restaurants
    }

if __name__ == "__main__":
    uvicorn.run(
        "main:app",
        host="localhost",
        port=8000,
        reload=True
    )