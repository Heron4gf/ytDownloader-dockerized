import logging
import requests
from pytubefix import YouTube
from fastapi import FastAPI
from fastapi.responses import StreamingResponse
from fastapi.middleware.cors import CORSMiddleware

logging.basicConfig(level=logging.DEBUG)
app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

def stream_video_generator(url: str):
    try:
        yt = YouTube(url)
        stream = yt.streams.get_highest_resolution()
        with requests.get(stream.url, stream=True) as r:
            r.raise_for_status()
            for chunk in r.iter_content(chunk_size=8192):
                if chunk:
                    yield chunk
    except Exception:
        logging.exception("Error")

@app.get("/stream-pytube")
async def endpoint_stream(url: str, play: bool = False):
    disposition = "inline" if play else "attachment; filename=video.mp4"
    return StreamingResponse(
        stream_video_generator(url),
        media_type="video/mp4",
        headers={"Content-Disposition": disposition}
    )