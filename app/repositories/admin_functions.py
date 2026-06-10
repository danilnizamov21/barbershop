from fastapi import Depends
from app.core.get_db import get_database
from app.models.masters import Master
from app.repositories.auth import hash_pass
from sqlalchemy.orm import Session

from app.schemas.admin import Create_Admin

class AdminFunctions:
    def __init__(self, session: Session = Depends(get_database)): # type: ignore
        self.session = session

    def create_master(self, payload: Create_Admin, role:int):
        try:
            hash_password = hash_pass(payload.password)
            new_master = Master(name=payload.name, surname=payload.surname, hash_password=hash_password, role=role)
            self.session.add(new_master)
            self.session.commit()
            self.session.refresh(new_master)
            return {"message": "master created"}
        except Exception as e:
            self.session.rollback()
            return {"error": str(e)}
    
    def delete_master(self, master_id: int):
        try:
            master = self.session.query(Master).filter(Master.id == master_id).first()
            if not master:
                return {"error": "мастер не найден"}
            
            self.session.delete(master)
            self.session.commit()
            return {"message": "master deleted"}
        except Exception as e:
            self.session.rollback()
            return {"error": str(e)}
        