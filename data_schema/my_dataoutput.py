from pydantic import BaseModel

class MyDataType(BaseModel):
    hotel_name: str
    reason: str