# Import BaseModel from pydantic
# BaseModel is used to create structured settings/config classes with validation
from pydantic import BaseModel

# Import List type from typing module
# This helps to specify that a variable should be a list of a specific type (here, strings)
from typing import List

# Defines a class named Settings that inherits from BaseModel
# This class will hold all configuration variables for application
class Settings(BaseModel):
    
    # PROJECT_NAME is a variable of type string(str)
    # It stores the name of project
    # Default value is "CORS Practice"
    PROJECT_NAME: str = "CORS Practice"
    
    # Allowed Frontend Origins
    # BACKEND_CORS_ORIGINS is a list of strings
    # Each String represents an allowed frontend URL (origin)
    # These are the URLs allowed to make requests to backend(CORS policy)
    BACKEND_CORS_ORIGINS: List[str] = [
        "http://localhost:3000",    # Local frontend running on localhost
        "http://127.0.0.1:3000"     # Same as localhost but using IP format
    ]
    
# Create an instance of the Setting class
# This object (Settings) will be used throughout app to access config values
settings = Settings()