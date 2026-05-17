from sqlalchemy import Column, Integer, String, Boolean, DateTime, Text
from sqlalchemy.orm import declarative_base
from datetime import datetime

DBModelBase = declarative_base()

class Customer(DBModelBase):
    __tablename__ = "Customer"

    id = Column(Integer, primary_key=True, index=True)
    customer_name = Column(String(255), nullable=False)
    time_stamp = Column(DateTime, nullable=False, default=datetime.utcnow)
    day_of_week = Column(String(100), nullable=False)
    hour_of_day = Column(String(10), nullable=False)
    wait_time = Column(Integer, nullable=False)
    issue_category = Column(Text, nullable=True)
    resolution_status = Column(Boolean, nullable=False)