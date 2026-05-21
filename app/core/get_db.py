from app.core.session import SessionLocal

def get_database():
    db = SessionLocal()
    try:
        yield db
    except Exception as e:
        
        print(f"Database error: {e}")
        
        raise
    finally:
        db.close()