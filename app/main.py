# app/main.py
from fastapi import FastAPI, UploadFile, File, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from PIL import Image
from app.services.pose_engine import analyze_image
import io


app = FastAPI(title="Posera Pose API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # restrict in production
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def read_root():
    return {"status": "posera api up"}

@app.post("/pose/suggest")
async def suggest_pose(file: UploadFile = File(...)):
    contents = await file.read()
    image = Image.open(io.BytesIO(contents)).convert("RGB")
    # TODO: call your pose engine functions
    # from app.services.pose_engine import analyze_image
    # results = analyze_image(image)
    results = analyze_image(image)
    return results
