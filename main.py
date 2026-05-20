from fastapi import FastAPI
from fastapi.responses import HTMLResponse
import requests
from dotenv import load_dotenv
import os

load_dotenv()

app = FastAPI()

@app.get("/", response_class=HTMLResponse)
async def read_root():
    with open("index.html", "r", encoding="utf-8") as f:
        return f.read()

@app.post("/api/evidence")
async def create_evidence():
    try:
        response = requests.post(
            "https://api.firecrawl.dev/v2/scrape",
            json={"url": "https://example.com", "formats": ["markdown"]},
            headers={"Authorization": f"Bearer {os.getenv('FIRECRAWL_API_KEY')}"}
        )
        response.raise_for_status()
        data = response.json()
        markdown = data.get("data", {}).get("markdown") or data.get("markdown", "")
        return {"status": "success", "markdown": markdown[:500]}
    except Exception as e:
        print(f"Firecrawl Error: {e}")
        return {"status": "error", "message": str(e)}
