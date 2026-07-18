from fastapi import FastAPI
   from fastapi.responses import StreamingResponse
   import edge_tts
   import tempfile
   import os

   app = FastAPI()

   @app.get("/health")
   def health():
       return {"status": "ok"}

   @app.post("/tts")
   async def tts(payload: dict):
       text = payload.get("text", "Hello, this is a test.")
       voice = payload.get("voice", "en-US-GuyNeural")

       tmp_path = tempfile.mktemp(suffix=".mp3")
       communicate = edge_tts.Communicate(text, voice)
       await communicate.save(tmp_path)

       def iterfile():
           with open(tmp_path, "rb") as f:
               yield from f
           os.remove(tmp_path)

       return StreamingResponse(iterfile(), media_type="audio/mpeg")
