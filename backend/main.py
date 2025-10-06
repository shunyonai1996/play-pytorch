from fastapi import FastAPI, File, UploadFile, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
import uvicorn
from model.cifar10_model import CIFAR10Classifier
from utils.image_processing import validate_image, process_image

app = FastAPI(title="CIFAR-10 Image Classification API", version="1.0.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:4000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

classifier = CIFAR10Classifier()

@app.get("/")
async def root():
    return {"message": "CIFAR-10 Image Classification API"}

@app.get("/health")
async def health_check():
    return {"status": "healthy"}

@app.post("/predict")
async def predict_image(file: UploadFile = File(...)):
    if not file.content_type.startswith("image/"):
        raise HTTPException(status_code=400, detail="File must be an image")

    try:
        image_bytes = await file.read()

        if not validate_image(image_bytes):
            raise HTTPException(status_code=400, detail="Invalid image file")

        image = process_image(image_bytes)
        result = classifier.predict(image)

        return JSONResponse(content=result)

    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Prediction failed: {str(e)}")

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8001)