# app/__init__.py
# Initializes the FastAPI app and includes routes

from fastapi import FastAPI
from app.routers import router  # Import the router from routers.py

app = FastAPI()

# Include the router that contains all the routes
app.include_router(router)
