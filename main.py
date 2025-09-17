from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
from database import SessionLocal, init_db
from crud import create_news, get_all_news, get_news
from pdf_parser import extract_text_from_pdf
from pydantic import BaseModel
import os

app = FastAPI()

# Initialize database on startup
@app.on_event("startup")
def startup_event():
    init_db()
    print("Database initialized!")

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

# Pydantic model for POST request
class NewsCreate(BaseModel):
    title: str

# Test endpoint
@app.get("/")
def read_root():
    return {"message": "News API is running!"}

# Test endpoint that uses GET method
@app.get("/test-import/")
def test_import_pdf(db: Session = Depends(get_db)):
    try:
        pdf_path = "./test.pdf"
        
        # Check if PDF file exists
        if not os.path.exists(pdf_path):
            return {"error": "PDF file not found", "path": pdf_path}
        
        # Extract content from PDF
        content = extract_text_from_pdf(pdf_path)
        
        if not content or content.strip() == "":
            return {"error": "PDF content is empty"}
        
        # Create news item with a test title
        news_item = create_news(db, title="Auto-imported from test.pdf", content=content)
        return {
            "message": "PDF imported successfully via test endpoint",
            "news_id": news_item.id,
            "title": news_item.title,
            "content_length": len(content)
        }
        
    except Exception as e:
        return {"error": f"Error importing PDF: {str(e)}"}

# Updated POST endpoint with better error handling
@app.post("/import-pdf/")
def import_pdf(news: NewsCreate, db: Session = Depends(get_db)):
    try:
        pdf_path = "./test.pdf"
        
        # Check if PDF file exists
        if not os.path.exists(pdf_path):
            raise HTTPException(status_code=404, detail="PDF file not found")
        
        # Extract content from PDF
        content = extract_text_from_pdf(pdf_path)
        
        if not content or content.strip() == "":
            raise HTTPException(status_code=400, detail="PDF content is empty")
        
        # Create news item
        news_item = create_news(db, title=news.title, content=content)
        return {
            "message": "PDF imported successfully",
            "news_id": news_item.id,
            "title": news_item.title
        }
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error importing PDF: {str(e)}")

@app.get("/news/")
def read_news(db: Session = Depends(get_db)):
    try:
        news_list = get_all_news(db)
        return news_list
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error fetching news: {str(e)}")

@app.get("/news/{news_id}")
def read_single_news(news_id: int, db: Session = Depends(get_db)):
    try:
        news_item = get_news(db, news_id)
        if news_item is None:
            raise HTTPException(status_code=404, detail="News item not found")
        return news_item
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error fetching news: {str(e)}")