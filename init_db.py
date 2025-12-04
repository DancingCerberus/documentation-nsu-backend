import time
import sys
from sqlalchemy import create_engine, text
from sqlalchemy.exc import OperationalError
from database import SessionLocal, DATABASE_URL
from models import Page, KPI, Base

def wait_for_db(max_retries=30, delay=1):
    engine = create_engine(DATABASE_URL)
    for i in range(max_retries):
        try:
            with engine.connect() as conn:
                conn.execute(text("SELECT 1"))
            print("База данных готова!")
            return True
        except OperationalError:
            if i < max_retries - 1:
                print(f"Ожидание базы данных... ({i+1}/{max_retries})")
                time.sleep(delay)
            else:
                print("Не удалось подключиться к базе данных!")
                return False
    return False

def init_pages():
    if not wait_for_db():
        sys.exit(1)
    
    engine = create_engine(DATABASE_URL)
    Base.metadata.create_all(bind=engine)
    
    db = SessionLocal()
    
    try:
        existing_pages = db.query(Page).all()
        if existing_pages:
            print("Страницы уже существуют в базе данных:")
            for page in existing_pages:
                print(f"  ID: {page.id}, Name: {page.name}, URL: {page.url}")
            return existing_pages

        pages_data = [
            {"name": "Введение", "url": "/"},
            {"name": "Описание", "url": "/description"},
            {"name": "Посты", "url": "/posts"},
            {"name": "Заключение", "url": "/conclusion"},
            {"name": "API", "url": "/api-ui"},
        ]

        created_pages = []
        for page_data in pages_data:
            existing = db.query(Page).filter(Page.url == page_data["url"]).first()
            if existing:
                print(f"Страница с URL '{page_data['url']}' уже существует")
                created_pages.append(existing)
                continue
            
            page = Page(name=page_data["name"], url=page_data["url"])
            db.add(page)
            db.commit()
            db.refresh(page)
            
            kpi = KPI(page_id=page.id, visit_count=0, total_time_spent=0.0)
            db.add(kpi)
            db.commit()
            
            created_pages.append(page)
            print(f"Создана страница: ID={page.id}, Name={page.name}, URL={page.url}")
        
        print("\nВсе страницы успешно созданы!")
        print("\nОбновите файл usePageTracking.js с правильными ID:")
        print("const pathToPageId = {")
        for page in created_pages:
            print(f"    '{page.url}': {page.id},")
        print("};")
        
        return created_pages
        
    except Exception as e:
        db.rollback()
        print(f"Ошибка при создании страниц: {e}")
        raise
    finally:
        db.close()

if __name__ == "__main__":
    print("Инициализация базы данных...")
    init_pages()

