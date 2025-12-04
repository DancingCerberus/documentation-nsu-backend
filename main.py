from fastapi import FastAPI, File, UploadFile
from fastapi.responses import StreamingResponse
import json
from io import BytesIO
from PIL import Image, ImageOps
from fastapi.middleware.cors import CORSMiddleware
from database import engine, Base
from routers import router

Base.metadata.create_all(bind=engine)

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(router)


@app.get("/posts")
def get_posts():
    with open("posts.json", "r", encoding="utf-8") as f:
        posts = json.load(f)
    return posts


@app.post("/invert-image")
async def invert_image(file: UploadFile = File(...)):
    image = Image.open(file.file)
    inverted_image = ImageOps.invert(image.convert("RGB"))
    buf = BytesIO()
    inverted_image.save(buf, format="PNG")
    buf.seek(0)
    return StreamingResponse(buf, media_type="image/png")
