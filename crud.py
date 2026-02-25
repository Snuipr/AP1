
import schemas
from fastapi import HTTPException
from database import SessionLocal
from db_models import User, Product
from typing import Optional


session = SessionLocal()

class Get():
    def get_user_by_id(self: Optional[None] = None, id: int = None):
        try:
            return session.query(User).get(id)
        except Exception as error:
            raise error

    def get_users_by_name(self: Optional[None] = None, username: str = None):
        try:
            return session.query(User).filter(User.username==username).first()
        except Exception as error:
            raise error

    def get_user_by_email(self: Optional[None] = None, email: str = None):
        try:
            return session.query(User).filter(User.email==email).first()
        except Exception as error:
            raise error
    def get_product_from_pagination(self: Optional[None] = None, offset: int = 0, limit: int = 5):
        try:
            return session.query(Product).limit(limit).offset(offset).all()
        except Exception as error:
            raise error

    def get_products(self: Optional[None] = None, id: Optional[int] = None, min_price: Optional[float] = None, max_price: Optional[float] = None,
                     min_count: Optional[int] = None, max_count: Optional[int] = None, prod_name: Optional[str] = None):
        try:
            if id:
                return session.query(Product).filter(Product.id==id).all()
            query = session.query(Product)
            if min_price:
                query = query.filter(Product.price>=min_price)
            if max_price:
                query = query.filter(Product.price<=max_price)
            if min_count:
                query = query.filter(Product.count>=min_count)
            if max_count:
                query = query.filter(Product.count<=max_count)
            if prod_name:
                query = query.filter(Product.prod_name.ilike(prod_name))
            return query.all()
        except Exception as error:
            raise error


class Post():
    def add_user(self: User):
        try:
            session.add(self)
            session.commit()
        except Exception as error:
            raise error

    def add_product(self: Product):
        try:
            session.add(self)
            session.commit()
        except Exception as error:
            raise error

class Update():
    def change_password(self: schemas.ChangePassword, id: int):
        try:
            result = Get.get_user_by_id(id=id)
            result.password = self.new_password
            session.commit()
        except Exception as e:
            raise HTTPException(status_code=500, detail="crud.change_password")



class Delete():
    pass