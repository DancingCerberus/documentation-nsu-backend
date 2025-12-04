from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from database import get_db
from models import Page, KPI
from schemas import PageCreate, PageResponse, KPICreate, AllKPIResponse

router = APIRouter()


@router.post("/pages", response_model=PageResponse)
def create_page(page: PageCreate, db: Session = Depends(get_db)):
    existing_page = db.query(Page).filter(Page.url == page.url).first()
    if existing_page:
        raise HTTPException(status_code=400, detail="Page with this URL already exists")

    db_page = Page(name=page.name, url=page.url)
    db.add(db_page)
    db.commit()
    db.refresh(db_page)

    db_kpi = KPI(page_id=db_page.id, visit_count=0, total_time_spent=0.0)
    db.add(db_kpi)
    db.commit()
    
    return db_page


@router.get("/pages", response_model=List[PageResponse])
def get_all_pages(db: Session = Depends(get_db)):
    pages = db.query(Page).all()
    return pages


@router.get("/pages/{page_id}", response_model=PageResponse)
def get_page(page_id: int, db: Session = Depends(get_db)):
    page = db.query(Page).filter(Page.id == page_id).first()
    if not page:
        raise HTTPException(status_code=404, detail="Page not found")
    return page


@router.post("/kpi/visit")
def record_visit(kpi_data: KPICreate, db: Session = Depends(get_db)):
    kpi = db.query(KPI).filter(KPI.page_id == kpi_data.page_id).first()
    if not kpi:
        raise HTTPException(status_code=404, detail="KPI record not found for this page")

    if kpi_data.time_spent == 0:
        kpi.visit_count += 1
    else:
        kpi.total_time_spent += kpi_data.time_spent
    
    db.commit()
    db.refresh(kpi)
    
    return {"message": "Visit recorded successfully", "kpi": kpi}


@router.get("/kpi/all", response_model=List[AllKPIResponse])
def get_all_kpi(db: Session = Depends(get_db)):
    kpis = db.query(KPI).join(Page).all()
    
    result = []
    for kpi in kpis:
        result.append(AllKPIResponse(
            page_id=kpi.page_id,
            page_name=kpi.page.name,
            page_url=kpi.page.url,
            visit_count=kpi.visit_count,
            total_time_spent=kpi.total_time_spent
        ))
    
    return result

