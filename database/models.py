from sqlalchemy import Column, Integer, Boolean
from database.database import Base

class CalculationRecord(Base):
    __tablename__ = "results"

    number = Column(Integer, primary_key=True, index=True)
    red = Column(Boolean, default=False)
    green = Column(Boolean, default=False)
    blue = Column(Boolean, default=False)