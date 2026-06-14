from pydantic import BaseModel

#Input Schema
class BlogCreate(BaseModel):
    title:str
    body:str    

#Output Schema
class BlogResponse(BaseModel):
    id:int
    title:str       
    body:str

    class Config:
        from_attributes = True  
