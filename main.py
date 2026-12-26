from fastapi import FastAPI,Request,HTTPException,status 
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse
from starlette.exceptions import HTTPException as StarletteHTTPException
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates


from schemas import PostCreate, PostResponse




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


# to connect html with the backend we are using- 
# we have Jinja2- the variable we need in our HTML are in requests section



# this page can we achieved by hitting both the endpoints-[home,posts]

@app.get('/',include_in_schema=False, name="home")
@app.get('/posts', include_in_schema=False, name="post")
def home(request:Request):
    return templates.TemplateResponse(request,"home.html",{"posts":posts,"title":"Home"})




@app.get('/posts/{post_id}', include_in_schema=False)
def post_page(request: Request ,post_id:int):
    for post in posts:
        title = post["title"][:50]
        if post.get("id")==post_id:
            return  templates.TemplateResponse(request , "post.html", {"post":post,"title":title})
    
    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="the data is not found here")


# if the sameend point is used without the HTML support

@app.get("/api/posts/{post_id}", response_model=PostResponse)
def get_post(post_id:int):
    for post in posts:
        if post.get("id")==post_id:
            return post
    
    raise HTTPException(status_code= status.HTTP_404_NOT_FOUND, detail="the data is not present")
            




#this will return the data in form of PostResponse
@app.get('/api/posts',response_model=list[PostResponse])
def get_posts():
    return posts





@app.post("/api/posts", response_model=PostResponse,status_code=status.HTTP_201_CREATED)
def create_post(post: PostCreate):  
    #we are manually generating a id 
    new_id = max(p["id"] for p in posts) + 1 if posts else 1
    new_post = {
        "id": new_id,
        "author": post.author,
        "title": post.title,
        "content": post.content,
        "date_posted": "April 23, 2025",
    }
    posts.append(new_post)
    return new_post








#using starlet
# we the error occures than we have to go to  the error endpoint
#differnt page for the , loged in person and - differtn page for the non-loged in person

@app.exception_handler(StarletteHTTPException)
def general_http_exception_handler(request: Request, exception: StarletteHTTPException):
    message = (
        exception.detail
        if exception.detail
        else "An error occurred. Please check your request and try again."
    )

    if request.url.path.startswith("/api"):
        return JSONResponse(
            status_code=exception.status_code,
            content={"detail": message},
        )

    return templates.TemplateResponse(
        request,
        "error.html",
        {
            "status_code": exception.status_code,
            "title": exception.status_code,
            "message": message,
        },
        status_code=exception.status_code,
    )




@app.exception_handler(RequestValidationError)
def validation_exception_handler(request: Request, exception: RequestValidationError):
    if request.url.path.startswith("/api"):
        return JSONResponse(
            status_code=status.HTTP_422_UNPROCESSABLE_CONTENT,
            content={"detail": exception.errors()},
        )

    return templates.TemplateResponse(
        request,
        "error.html",
        {
            "status_code": status.HTTP_422_UNPROCESSABLE_CONTENT,
            "title": status.HTTP_422_UNPROCESSABLE_CONTENT,
            "message": "Invalid request. Please check your input and try again.",
        },
        status_code=status.HTTP_422_UNPROCESSABLE_CONTENT,
    )




        
        