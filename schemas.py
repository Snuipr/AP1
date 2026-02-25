from pydantic import BaseModel, Field, EmailStr


class UserCreate(BaseModel):
    username: str = Field(min_length=5, max_length=30, description="Имя пользователя от 5 до 30 символов")
    email: EmailStr = Field(description="Почта(gmail.com, mail.ru)")
    password: str = Field(min_length=6, max_length=20, description="Придумайте пароль от 6 до 20 символов")

class UserReg(BaseModel):
    name_email: str | EmailStr = Field(description="Имя пользователя или почта")
    password: str = Field(min_length=6, max_length=20, description="Пароль")


class ProductCreate(BaseModel):
    prod_name: str = Field(min_length=3, max_length=30, description="Название продукта от 3 до 30 символов")
    price: float = Field(description="Цена на продукт")
    count: int = Field(description="Кол-во продукта на складе")

class ChangePassword(BaseModel):
    old_password: str = Field(min_length=6, max_length=20, description="Ваш пароль")
    new_password: str = Field(min_length=6, max_length=20, description="Придумайте новый пароль от 6 до 20 символов")
