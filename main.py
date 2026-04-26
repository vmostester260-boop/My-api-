from fastapi import FastAPI, Query
import uvicorn

app = FastAPI()

@app.get("/")
async def root():
    return {"status": "online", "message": "Thanos Link Extractor is Running"}

@app.get("/extract_keys")
async def extract(url: str = Query(...), user_id: str = Query(None)):
    # Classplus links handling
    if "classplusapp.com" in url:
        # Link ko clean karna (extra symbols hatana)
        clean_url = url.split('@')[0] if "@" in url else url
        
        return {
            "status": "success",
            "video_url": clean_url,
            "headers": {
                "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/122.0.0.0 Safari/537.36",
                "Referer": "https://www.classplusapp.com/"
            },
            "key": None
        }
    
    # Baaki sabhi normal links ke liye
    return {
        "status": "success",
        "video_url": url,
        "headers": {},
        "key": None
    }

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)
