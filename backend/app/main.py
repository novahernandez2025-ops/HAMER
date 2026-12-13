from fastapi import FastAPI, UploadFile, File, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from .glb_inspector import inspect_glb
app = FastAPI(title="HAMER API", version="0.1.0")
app.add_middleware(CORSMiddleware, allow_origins=["*"], allow_methods=["*"], allow_headers=["*"])
@app.get("/health")
def health(): return {"status":"ok","service":"HAMER"}
@app.post("/api/models/analyze")
async def analyze_model(file: UploadFile = File(...)):
    if not file.filename or not file.filename.lower().endswith(".glb"):
        raise HTTPException(400, "Solo se admiten archivos GLB.")
    data = await file.read()
    if len(data) > 100 * 1024 * 1024: raise HTTPException(413, "El archivo supera 100 MB.")
    try: return {"analysis": inspect_glb(data, file.filename)}
    except ValueError as exc: raise HTTPException(400, str(exc))
