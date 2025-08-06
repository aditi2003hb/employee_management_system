# app/main.py
from fastapi import FastAPI, Request
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
# app/main.py
# Main entry point for the FastAPI app

from app import app  # Import the app from __init__.py
# Initialize FastAPI app
app = FastAPI()

# Static files for CSS, JS, images, etc.
# This will serve the files under /static
app.mount("/static", StaticFiles(directory="app/static"), name="static")

# Jinja2 templates
templates = Jinja2Templates(directory="app/templates")

# Root endpoint to render index.html with Jinja2
@app.get("/")
def read_root(request: Request):
    # The "request" object is required for Jinja2 to work correctly
    return templates.TemplateResponse("index.html", {"request": request})
