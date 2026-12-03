#### This is the model files of the project. It contains the models for the database tables.

from sqlalchemy import Column, Integer, String, UUID, ForeignKey
from sqlalchemy.orm import relationship
from uuid import uuid4
from database import Base
from datetime import datetime


### This is the class for the User table.
class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    username = Column(String, unique=True, index=True)
    email = Column(String, unique=True, index=True)
    hashed_password = Column(String)
    role = Column(String, default="user")
    created_at = Column(String, default=datetime.now())



## this is the leads tables

class Lead(Base):
    __tablename__ = "leads"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, index=True)
    email = Column(String, unique=True, index=True)
    phone = Column(String, unique=True, index=True)
    company = Column(String, index=True)
    source = Column(String, index=True)
    stage = Column(String, index=True)
    status = Column(String, index=True)
    created_at = Column(String, default=datetime.now())



## this is the customers tables

class Customer(Base):
    __tablename__ = "customers"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, index=True)
    email = Column(String, unique=True, index=True)
    phone = Column(String, unique=True, index=True)
    company = Column(String, index=True)
    created_at = Column(String, default=datetime.now())