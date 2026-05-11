from sqlalchemy import Column, Integer, String, Float

from database import Base

class BenchmarkReport(Base):

    __tablename__ = "reports"

    id = Column(Integer, primary_key=True, index=True)

    model = Column(String)
    prompt = Column(String)

    latency = Column(Float)
    ram_used = Column(Float)

    response = Column(String)