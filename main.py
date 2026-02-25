import schemas
from db_models import Product, User
from fastapi import FastAPI, Response, Cookie, HTTPException

from typing import Optional, Annotated
import auth
from crud import Get, Post, Update, Delete
from config import setting

app = FastAPI()
cookie = Cookie()

@app.get("/user/{data}")
def get_user(data: int | str):
    try:
        if data.isdigit():
            return Get.get_user_by_id(id=data)
        return Get.get_users_by_name(username=data)
    except HTTPException as e:
        raise e
    except:
        raise HTTPException(status_code=500, detail="get_user")

@app.get("/product")
def get_product_by_pagination(offset: Optional[int]=0, limit: Optional[int]=5):
    try:
        return Get.get_product_from_pagination(offset=offset, limit=limit)
    except HTTPException as e:
        raise e
    except:
        raise HTTPException(status_code=500, detail="get_product_by_pagination")


@app.get("/product/")
def get_products(id: Optional[int] = None, min_price: Optional[float] = None, max_price: Optional[float] = None,
                min_count: Optional[int] = None, max_count: Optional[int] = None, prod_name: Optional[str] = None):
    try:
        return Get.get_products(id=id, min_price=min_price, max_price=max_price,
                                min_count=min_count, max_count=max_count, prod_name=prod_name)
    except HTTPException as e:
        raise e
    except:
        raise HTTPException(status_code=500, detail="get_products")


@app.post("/add_user")
def add_user(data: schemas.UserCreate, response: Response):
    try:
        data = User(**data.dict())
        Post.add_user(data)
        token = auth.get_token_create_user(data)
        response.set_cookie(setting.COOKIE_NAME, token)
        return {"access_token", token}
    except HTTPException as e:
        raise e
    except:
        raise HTTPException(status_code=500, detail="add_user")

@app.post("/add_product")
def add_product(data: schemas.ProductCreate, token: Annotated[str | None, Cookie()] = None):
    try:
        if token is not None:
            data = Product(**data.dict())
            data.owner_id = auth.decode_token(token)["id"]
            return Post.add_product(data)
        else:
            raise HTTPException(status_code=401, detail="Токен не получен")
    except HTTPException as e:
        raise e
    except:
        raise HTTPException(status_code=500, detail="add_product")

@app.put("/auth")
def autoriz(data: schemas.UserReg, response: Response):
    try:
        token = auth.get_token_user_auth(data)
        response.set_cookie(setting.COOKIE_NAME, token)
        return {"access_token": token}
    except HTTPException as e:
        raise e
    except:
        raise HTTPException(status_code=500, detail="autoriz")

@app.put("/change_password")
def change_password(data: schemas.ChangePassword, token: Annotated[str | None, Cookie()] = None):
    try:
        if token is not None:
            id = auth.decode_token(token)["id"]
            return Update.change_password(data, id)
        else:
            raise HTTPException(status_code=401, detail="Токен не получен")
    except HTTPException as e:
        raise e
    except:
        raise HTTPException(status_code=500, detail="change_password")