from sqlalchemy import Column, Integer, String, ForeignKey, Float
from sqlalchemy.orm import relationship
from database import Base


class Page(Base):
    __tablename__ = "pages"
    
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False)
    url = Column(String, nullable=False, unique=True)

    kpi = relationship("KPI", back_populates="page", uselist=False, cascade="all, delete-orphan")


class KPI(Base):
    __tablename__ = "kpi"
    
    id = Column(Integer, primary_key=True, index=True)
    page_id = Column(Integer, ForeignKey("pages.id"), nullable=False, unique=True)
    visit_count = Column(Integer, default=0)
    total_time_spent = Column(Float, default=0.0)

    page = relationship("Page", back_populates="kpi")

