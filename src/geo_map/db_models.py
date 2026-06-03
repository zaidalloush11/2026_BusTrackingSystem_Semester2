from sqlalchemy import Column, Integer, String, Float, DateTime
from src.database import Base

class Stop(Base):
    __tablename__ = "stops"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String)
    lat = Column(Float)
    lng = Column(Float)
    place_id = Column(String, nullable=True)
    address = Column(String, nullable=True)

class Route(Base):
    __tablename__ = "routes"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String)
    polyline = Column(String, nullable=True)

class Bus(Base):
    __tablename__ = "buses"

    id = Column(Integer, primary_key=True, index=True)
    route_id = Column(Integer)
    raw_lat = Column(Float)
    raw_lng = Column(Float)
    snapped_lat = Column(Float, nullable=True)
    snapped_lng = Column(Float, nullable=True)
    speed = Column(Float, nullable=True)
    last_updated = Column(DateTime)