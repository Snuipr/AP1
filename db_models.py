from sqlalchemy import Column, Integer, String, Float, ForeignKey
from sqlalchemy.orm import relationship
from database import Base, engine

class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True)
    username = Column(String)
    email = Column(String)
    password = Column(String)

    def __repr__(self):
        return f"User(id={self.id}, username={self.username}, email={self.email}, password={self.password})"

class Product(Base):
    __tablename__ = "products"

    id = Column(Integer, primary_key=True)
    prod_name = Column(String)
    price = Column(Float)
    count = Column(Integer)
    owner_id = Column(Integer)

    def __repr__(self):
        return f"Product(id={self.id}, prod_name={self.prod_name}, price={self.price}, count={self.count}, owner_id={self.owner_id})"



Base.metadata.create_all(engine)