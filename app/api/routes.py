# Import APIRouter from FastAPI
# APIRouter is used to create modular route groups instead of putting everything in main.py
from fastapi import APIRouter

# Create an instance of API Router
# This 'router' will hold all related API endpoints (routes)
router = APIRouter()

# Define a GET API endpoint at path "/"
# This means when someone visits this route, this function will run
@router.get("/")
def home():
    
    # Returns a JSON Response
    # FastAPI automatically converts Python dict into JSON
    return {"message": "Hello from API Routes"}

