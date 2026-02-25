import jwt
from fastapi import HTTPException
from pydantic import EmailStr
from config import setting
from schemas import UserCreate, UserReg
from crud import Get




def get_token_create_user(self: UserCreate):
    try:
        data = Get.get_user_by_email(email=self.email)
        if data.password == self.password:
            token = jwt.encode({"id": data.id}, setting.SECRET_KEY, algorithm="HS256")
            return token
    except Exception as e:
        raise HTTPException(status_code=500, detail=e)

def get_token_user_auth(self: UserReg):
    try:
        if isinstance(self.name_email, EmailStr):
            data = Get.get_user_by_email(email=self.name_email)
        else:
            data = Get.get_users_by_name(username=self.name_email)
        if data.password == self.password:
            token = jwt.encode({"id": data.id}, setting.SECRET_KEY, algorithm="HS256")
            return token
        else:
            return HTTPException(status_code=401, detail="Неверный пароль")
    except Exception as e:
        raise HTTPException(status_code=500, detail=e)


def decode_token(token: str):
    try:
        data = jwt.decode(token, setting.SECRET_KEY, algorithms="HS256")
        return data
    except:
        raise HTTPException(status_code=401, detail="Токен не получен")

def del_token(token):
    try:
        return None
    except Exception as error:
        raise error