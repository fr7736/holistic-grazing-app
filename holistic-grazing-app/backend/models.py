from sqlalchemy import Column, Integer, String, Float, Date
from backend.db import Base

class Herd(Base):
    __tablename__ = "herds"
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, index=True)
    lsu = Column(Float)

class Field(Base):
    __tablename__ = "fields"
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, index=True)
    area_ha = Column(Float)
    dm_per_ha = Column(Float)
    last_grazed = Column(Date)
