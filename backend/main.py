import os
import shutil
import json
from fastapi import FastAPI, UploadFile, File, Form, HTTPException
from fastapi.staticfiles import StaticFiles
from fastapi.middleware.cors import CORSMiddleware
from tasks import process_image_task

app = FastAPI(title="Cloud Image Processing API")

# permitem CORS pentru frontend-ul de React
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"], # in productie trebuie inlocuit cu domeniul real
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

UPLOAD_DIR = "/app/uploads"
os.makedirs(UPLOAD_DIR, exist_ok=True)
app.mount("/uploads", StaticFiles(directory="/app/uploads"), name="uploads")

@app.get("/")
def read_root():
    return {"message": "Welcome to the Cloud Image Processing API"}

from typing import List

@app.post("/upload", status_code=202)
async def upload_image(
    files: List[UploadFile] = File(...), 
    operations: str = Form('["grayscale"]'),
    mode: str = Form("compare")
):
    # ruta de upload poze
    if not os.path.exists(UPLOAD_DIR):
        os.makedirs(UPLOAD_DIR, exist_ok=True)
        
    try:
        # parse operations din JSON string
        try:
            ops_list = json.loads(operations)
        except json.JSONDecodeError:
            ops_list = ["grayscale"]
            
        results = []
        
        for file in files:
            file_path = os.path.join(UPLOAD_DIR, file.filename)
            
            # salvam imaginea pe disk inainte de prelucrare
            with open(file_path, "wb") as buffer:
                shutil.copyfileobj(file.file, buffer)
                
            # trimitem asincron la celery fara sa blocam serverul
            task = process_image_task.delay(file_path, ops_list, mode)
            
            results.append({
                "filename": file.filename,
                "task_id": task.id
            })
        
        return {
            "message": f"{len(files)} files uploaded and tasks submitted successfully",
            "tasks": results
        }
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/status/{task_id}")
def get_task_status(task_id: str):
    # ruta de status (polling) pt react
    from celery.result import AsyncResult
    from celery_worker import celery_app
    
    result = AsyncResult(task_id, app=celery_app)
    
    response = {
        "task_id": task_id,
        "status": result.status,
    }
    
    if result.status == 'SUCCESS':
        response["result"] = result.result
    elif result.status == 'FAILURE':
        response["error"] = str(result.result)
        
    return response
