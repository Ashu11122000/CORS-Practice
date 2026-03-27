# Import FastAPI class
# This is the main class used to create backend application
from fastapi import FastAPI

# Import CORS middleware
# This allows frontend to communicate with backend
from fastapi.middleware.cors import CORSMiddleware

# Import settings object (config file)
# This contains PROJECT_NAME and allowed CORS origins
from app.core.config import settings

# Import router
# This contains all endpoints like "/" defined using APIRouter
from app.api.routes import router

# Create FastAPI app instance
# title is used in Swagger UI (API docs)
app = FastAPI(title=settings.PROJECT_NAME)

# Define a GET endpoint for "/favicon.ico"
# Browsers automatically request this url to load the tab icon (favicon)
@app.get("/favicon.ico")

# Function that will handle the favicon request
# Name can be anything, here, it's 'favicon'
def favicon():
    
    # Return an empty JSON response
    # Since we are not providing an actual icon file
    # This prevents FastAPI from returning a 404 error
    return {}


# Add CORS Middleware to app
# Middleware = runs between request and response
app.add_middleware(
    
    CORSMiddleware,
    
    # List of allowed frontend origins
    allow_origins=settings.BACKEND_CORS_ORIGINS,
    
    # Allow cookies, authentication headers, etc.
    allow_credentials=True,
    
    # Allow all HTTP methods (GET, POST, PUT, PATCH, DELETE, etc.)
    allow_methods=["*"],
    
    # Allow all headers (Authorization, content-type, etc.)
    allow_headers=["*"],
)

# Include API routes into the main app
# This connects router endpoints to the application
app.include_router(router)