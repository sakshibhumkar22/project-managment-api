from sqlalchemy.orm import sessionmaker
from sqlalchemy import create_engine
from src.core.settings import settings

engine=create_engine(settings.get_db_url())
SessionLocal=sessionmaker(bind=engine)

def get_db():
    db=SessionLocal()
    try:
        yield db
    except Exception as e:
        db.rollback()
        raise e
    finally:
        db.close()
