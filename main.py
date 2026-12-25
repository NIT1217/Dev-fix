from fastapi import FastAPI,Request
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates

app=FastAPI()

#right after creating the app- write the template so that
#we can tell FastAPi that the template are here
templates=Jinja2Templates(directory="templates")

#now all the files in static will be avilable on static endpoint
app.mount("/static", StaticFiles(directory="static"), name = "static")

posts: list[dict] = [
    {
        "id": 1,
        "author": "Nitish Kumar",
        "title": "FastAPI Redis Connection Error",
        "content": "Unable to connect Redis with FastAPI.",
        "date_posted": "December 25, 2026",
        "reward": 500,
        "status": "Open"
    },
    {
        "id": 2,
        "author": "Rahul Sharma",
        "title": "Python TypeError",
        "content": "Getting TypeError while processing a list.",
        "date_posted": "December 25, 2026",
        "reward": 200,
        "status": "Open"
    }
]


@app.get('/',include_in_schema=False, name="home")
@app.get('/posts', include_in_schema=False, name="post")
def home(request:Request):
    return templates.TemplateResponse(request,"home.html",{"posts":posts,"title":"Home"})


@app.get('/api/posts')
def get_posts():
    return posts