from pydantic import BaseModel
from typing import Optional


class PageCreate(BaseModel):
    name: str
    url: str


class PageResponse(BaseModel):
    id: int
    name: str
    url: str
    
    class Config:
        from_attributes = True


class KPICreate(BaseModel):
    page_id: int
    time_spent: float


class KPIResponse(BaseModel):
    id: int
    page_id: int
    visit_count: int
    total_time_spent: float
    page: Optional[PageResponse] = None
    
    class Config:
        from_attributes = True


class AllKPIResponse(BaseModel):
    page_id: int
    page_name: str
    page_url: str
    visit_count: int
    total_time_spent: float
    
    class Config:
        from_attributes = True

