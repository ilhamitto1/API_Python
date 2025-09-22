from typing import Union

from fastapi import FastAPI, Body
from typing import Optional
from pydantic import BaseModel


app = FastAPI()

class Post(BaseModel):
  name: str
  paswword: Union[str,int]
  published:bool = True
  rating : Optional[int] = None




@app.get("/")
def root():
    return {"Hello": "Welcome my api!!!"}
  
@app.get("/posts")  
def get_posts():
    return {"hello": "this is my data"}
  
@app.post("/createposts")  
def create_posts(new_post: Post):
  print(new_post)
  print(new_post.dict())
  return{"data": new_post}



