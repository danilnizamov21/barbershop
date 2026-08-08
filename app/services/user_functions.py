from datetime import datetime, timedelta

import pytz
from sqlalchemy.orm import Session
from fastapi import Depends,HTTPException
from app.core.get_db import get_database
from app.models.books import Books
from app.models.comments import Comments
from app.models.photos import Photos
from app.models.users import Users
from app.models.masters import Master

utc_now = datetime.now(pytz.UTC)
ulyanovsk_time = utc_now + timedelta(hours=4)  # UTC+4
CURRENT_DATE = ulyanovsk_time.date()
class UserFunctions:
    def __init__(self, session:Session=Depends(get_database)):
        self.session = session
    def check_user_number(self, number):
        user = self.session.query(Users).filter(Users.number == number).first()
        if not user:
            return False
        return user
    def create_comment(self,number:str, comment:str):
        try:
            user = self.check_user_number(number)
            if user == False:
                return{"message":"Вы не записывались на наши услуги"}
            comment = Comments(
                    user_id = user.id,
                    content = comment,
                    timestamp = CURRENT_DATE
            )
            self.session.add(comment)
            self.session.commit()
            self.session.refresh(comment)
            return{"message":"Коммментарий оставлен"}
        except Exception as e:
            return {"message": "error"}
        
    def get_all_comments(self):
        try:
            comments = self.session.query(Comments).all()
            result = []
            for comment in comments:
                result.append({
                    "id": comment.id,
                    "content": comment.content,
                    "timestamp": comment.timestamp,
                    "author_name": f"{comment.users.name} {comment.users.surname}" if comment.users else "Unknown"
                })
            return result
        except Exception as e:
            return {"message":"error"}
        
    def get_avatars(self):
        try:
            photos = self.session.query(Photos).filter(Photos.purpose == "avatar").all()
            
            return photos
        except Exception as e:
            return []
        
    def get_porfolio(self):
        try:
            photos = self.session.query(Photos).filter(Photos.purpose == "portfolio").all()
            
            return photos
        except Exception as e:
            raise HTTPException(status_code=400, detail="Portfolio is None")
            return None
    def get_master_avatar(self, master_id: int) -> str:
        try: 
            master_avatar_id = self.session.query(Master).where(Master.id == master_id).first()
            photo_id = master_avatar_id.avatar # type: ignore
            get_photo = self.session.query(Photos).where(Photos.id == photo_id).first()
            return get_photo
        except Exception as e:
            
            raise
