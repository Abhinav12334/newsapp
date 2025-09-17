# crud.py
from sqlalchemy.orm import Session
from models import News

def create_news(db: Session, title: str, content: str):
    news_item = News(title=title, content=content)
    db.add(news_item)
    db.commit()
    db.refresh(news_item)
    return news_item

def get_all_news(db: Session):
    return db.query(News).all()

def get_news(db: Session, news_id: int):
    return db.query(News).filter(News.id == news_id).first()
