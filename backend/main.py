from fastapi import FastAPI, UploadFile, File, Response
from fastapi.middleware.cors import CORSMiddleware
from rembg import remove
import io

app = FastAPI()

# This is critical: It allows your HTML files to talk to this Python server
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"], 
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.post("/remove-bg/")
async def remove_background(image: UploadFile = File(...)):
    # Read the uploaded image
    input_data = await image.read()
    
    # Process the image using the rembg AI
    output_data = remove(input_data)
    
    # Return the clean, transparent PNG
    return Response(content=output_data, media_type="image/png")