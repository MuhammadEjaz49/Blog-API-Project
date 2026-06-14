from fastapi import FastAPI,Depends,HTTPException,status
from sqlalchemy.orm import Session
from database import SessionLocal,Base,engine
import model,schemas
from datetime import datetime, timedelta, timezone 
from auth import ACCESS_TOKEN_EXPIRE_MINUTES, create_access_token,verify_token

model.Base.metadata.create_all(bind=engine)



app = FastAPI()

#DB Dependency
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


#Login APi
@app.post("/login")
def login():
    return {
        "access_token":create_access_token({"user":"admin"}),
        "token_type":"bearer"
    }
    


#Home
@app.get("/")
def home():
    return {
        "message":"Blog API started successfully"
        }
 

 #Create Blog(Protected)
@app.post("/blogs",response_model=schemas.BlogResponse)
def create_blog(blog:schemas.BlogCreate,db:Session=Depends(get_db),user =Depends(verify_token)):
    new_blog = model.Blog(
        title=blog.title,
        body=blog.body)
    db.add(new_blog)
    db.commit()
    db.refresh(new_blog)
    return new_blog 

#Read ALl  Blog
@app.get("/blogs",response_model=list[schemas.BlogResponse])
def get_blogs(db:Session=Depends(get_db)):
    blogs = db.query(model.Blog).all()
    return blogs

#Read Single Blog
@app.get("/blogs/{id}",response_model=schemas.BlogResponse)
def get_blog(id:int,db:Session=Depends(get_db)):
    blog = db.query(model.Blog).filter(model.Blog.id == id).first()
    if not blog:
        raise HTTPException(status_code=404,detail="Blog not found")
    return blog


#Update Blog(Protected)
@app.put("/blogs/{id}",response_model=schemas.BlogResponse)
def update_blog(id:int,blog:schemas.BlogCreate,db:Session=Depends(get_db),user =Depends(verify_token)):
    existing_blog = db.query(model.Blog).filter(model.Blog.id == id).first()
    if not existing_blog:
        raise HTTPException(status_code=404,detail="Blog not found")
    existing_blog.title = blog.title
    existing_blog.body = blog.body
    db.commit()
    db.refresh(existing_blog)
    return existing_blog

#Delete Blog(Protected)

@app.delete("/blogs/{id}")      
def delete_blog(id:int,db:Session=Depends(get_db),user =Depends(verify_token)):
    existing_blog = db.query(model.Blog).filter(model.Blog.id == id).first()
    if not existing_blog:
        raise HTTPException(status_code=404,detail="Blog not found")
    db.delete(existing_blog)
    db.commit()
    return {"message":"Blog deleted successfully"}  