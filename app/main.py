import pathlib
import os
from functools import lru_cache
from fastapi import FastAPI, Depends, Request
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates
from pydantic.v1 import BaseSettings

class Settings(BaseSettings):
    debug: bool = False

    class Config:
        env_file = ".env"

@lru_cache
def get_settings():
    return Settings()

settings = get_settings()
DEBUG = settings.debug


BASE_DIR = pathlib.Path(__file__).parent
print((BASE_DIR / "templates").exists())
app = FastAPI()
templates = Jinja2Templates(directory=str(BASE_DIR / "templates"))
# Rest API

print(DEBUG)
@app.get("/", response_class=HTMLResponse) # http GET
def home_view(request: Request, settings:Settings = Depends(get_settings)):
    print(settings.debug)
    return templates.TemplateResponse(name="home.html",request={"request": request},context={"abc": 123})


@app.post("/") # http POST
def home_detail_view():
    return {"hello": "world"}
