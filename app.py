from fastapi import FastAPI,UploadFile,HTTPException
import tempfile,os,io
from PIL import Image
Image.MAX_IMAGE_PIXELS=20000000
from inference import predict
app=FastAPI(title="Cervical Screening Support API")
@app.get("/health")
def health(): return {"status":"ok"}
@app.post("/predict")
async def p(file:UploadFile):
    data=await file.read()
    if not data: raise HTTPException(400,"Empty file")
    if len(data)>5*1024*1024: raise HTTPException(413,"File too large, max 5MB")
    try:
        im=Image.open(io.BytesIO(data));fmt=im.format;w,h=im.size;im.verify()
    except Image.DecompressionBombError:
        raise HTTPException(413,"Image dimensions too large")
    except Exception:
        raise HTTPException(400,"Corrupt or unsupported image")
    if fmt not in ("JPEG","PNG"): raise HTTPException(400,"Only JPG/PNG allowed")
    if w*h>20000000: raise HTTPException(413,"Image dimensions too large")
    fd,path=tempfile.mkstemp(suffix=".jpg" if fmt=="JPEG" else ".png");os.close(fd)
    try:
        open(path,"wb").write(data);return predict(path)
    finally:
        if os.path.exists(path):os.remove(path)
