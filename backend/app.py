from fastapi import FastAPI, UploadFile, File
from fastapi.middleware.cors import CORSMiddleware
import pandas as pd
import io
app = FastAPI(title="ITMS Backend")
# Allow CORS from localhost (dev only)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
@app.get("/")
async def root():
    return {"message": "🚄 ITMS Backend Running"}
@app.post("/process-data")
async def process_data(file: UploadFile = File(...)):
    # Read CSV into pandas DataFrame
    contents = await file.read()
    df = pd.read_csv(io.BytesIO(contents))
    # Example: compute mean gauge if column exists
    avg_gauge = None
    if "gauge_mm" in df.columns:
        avg_gauge = float(df["gauge_mm"].mean())
    return {"status": "processed", "avg_gauge": avg_gauge, "rows": len(df)}
