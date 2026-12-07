
from fastapi import FastAPI
from datetime import datetime

app = FastAPI(
    title="SAYRO AI",
    description="Uzbek Intelligent Call Assistant"
)

@app.get("/")
async def home():
    return {
        "name": "SAYRO AI",
        "status": "online",
        "message": "Assalomu alaykum! SAYRO AI tayyor.",
        "time": datetime.now().isoformat()
    }

@app.get("/health")
async def health():
    return {"status": "healthy"}
  
