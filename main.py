import os
import base64
from dotenv import load_dotenv 
import requests 
from pydantic import BaseModel
from fastapi import FastAPI, HTTPException, UploadFile, File,Header
from datetime import datetime
from langchain_openai import ChatOpenAI 

load_dotenv() 

#now lets use a multimodel and provide it an image and take the explanation of the image from it 
multimodel_llm=ChatOpenAI(base_url='https://openrouter.ai/api/v1',
                          model='google/gemini-2.5-flash-image', #multimodel llm that we can use free
                          api_key=os.environ.get('OPEN_ROUTER_API_KEY'))
app = FastAPI()

# Define once outside the function — no need to redefine on every request
#NOTE: Use this if you want to save the uploaded images, otherwise you can skip this part
# UPLOAD_DIR = "uploaded_images"
# os.makedirs(UPLOAD_DIR, exist_ok=True)

#for the production i am thinking i should add the authentication in it so lets add a function 

API_TOKEN = os.getenv("API_TOKEN")

def verify_token(authorization: str = Header(None)):
    
    if not authorization:
        raise HTTPException(401, "Authorization header missing")

    if not authorization.startswith("Bearer "):
        raise HTTPException(401, "Invalid auth format")

    token = authorization.split(" ")[1]

    if token != API_TOKEN:
        raise HTTPException(403, "Invalid token")
    return True

@app.get('/')
def home():
    return {"message": "Welcome to the Image Explanation API!"}




@app.post('/explain_image')
async def explain_image(file: UploadFile = File(...), authorization: str = Header(None)):
    
    verify_token(authorization)

    imagebytes = await file.read()

    if not imagebytes:
        raise HTTPException(400, "Empty file uploaded")
    
    
    if not file.content_type.startswith("image/"): #if the uploaded file is not an image 
        raise HTTPException(400, "File must be an image")
    
    # Read raw bytes
    # imagebytes = await file.read()

    # ── Save image to directory ──────────────────────────────────
    # Add timestamp to filename to avoid overwriting duplicates
    # timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    # filename = f"{timestamp}_{file.filename}"
    # file_path = os.path.join(UPLOAD_DIR, filename)

    # with open(file_path, "wb") as f:
    #     f.write(imagebytes)

    # ── Convert to base64 ────────────────────────────────────────
    encoded_image = base64.b64encode(imagebytes).decode()
    
    #filename for the response
    filename=file.filename
    #now lets add the llm call here where we pass its data to the llm and it will generate the explanation 
    try: #if any request error then we can show the error 
        explanation = multimodel_llm.invoke([
        {"role": "user", "content": [
            {"type": "image_url", "image_url": {"url": f"data:{file.content_type};base64,{encoded_image}"}},
            {"type": "text", "text": "What is in this image?"}
        ]}
    ])
    # except Exception as e:
        
        # raise HTTPException(400, """Rate Limit Exceeded !!

        #         NOTE: Here we are using the free LLM model which has a rate limits, 
        #         so please try again later""")
    except Exception as e:
        raise HTTPException(500, f"LLM error: {str(e)}")
    return {"filename": filename, 
            "explanation": explanation.content}