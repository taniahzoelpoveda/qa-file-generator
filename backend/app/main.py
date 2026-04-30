from fastapi import FastAPI, Query, HTTPException
from fastapi.responses import Response
from utils.parse_size import parse_size
from models.image import Image

app = FastAPI(
    title="QA File Generator API",
    description="Generate test files of different types and sizes",
    version="1.0.0"
)

@app.get("/")
def root():
    return {"message": "API running 🚀"}

@app.get("/generate")
def generate_file(
    type: str = Query(..., description="File type (jpg, png, etc.)"),
    size: str = Query(..., description="File size (e.g. 1mb, 500kb)"),
    url: str = Query(None, description="Optional image URL"),
    rename: str = Query(None, description="Rename extension on download")
):
    try:
        size_bytes = parse_size(size)

        if type in ["jpg", "jpeg", "png", "webp"]:
            if not url:
                url = "https://picsum.photos/600"

            file = Image(
                filename="generated_file",
                size=size_bytes,
                url=url,
                extension=type
            )

            content = file.generate()

            download_ext = rename if rename else type

            return Response(
                content=content,
                media_type=f"image/{type}",
                headers={
                    "Content-Disposition": f"attachment; filename=file.{download_ext}"
                }
            )

        raise HTTPException(status_code=400, detail="Unsupported file type")

    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/types")
def get_types():
    return {
        "image": ["jpg", "jpeg", "png", "webp"],
        "video": ["mp4", "3gp"],
        "audio": ["mp3", "wav"],
        "documents": ["pdf", "docx", "xlsx"],
        "data": ["csv", "json"]
    }


@app.get("/sizes")
def get_sizes():
    return ["100kb", "500kb", "1mb", "5mb", "10mb", "50mb"]