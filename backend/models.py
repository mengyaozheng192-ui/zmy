from sqlalchemy import Column, Integer, String, Float, ForeignKey, DateTime
from database import Base
from datetime import datetime

class User(Base):
    __tablename__ = "users"
    id = Column(Integer, primary_key=True)
    username = Column(String, unique=True, index=True)
    password = Column(String)
    role = Column(String)

class CodParent(Base):
    __tablename__ = "cod_parents"
    id = Column(Integer, primary_key=True)
    code = Column(String, unique=True, index=True)
    name = Column(String)
    gender = Column(String)
    source = Column(String)
    score = Column(Float)
    position = Column(String)
    father_id = Column(Integer, nullable=True)
    mother_id = Column(Integer, nullable=True)
    birth = Column(String)
    status = Column(String, default="正常")
    # 表型数据 ↓↓↓
    length = Column(Float, nullable=True)
    height = Column(Float, nullable=True)
    weight = Column(Float, nullable=True)
    gonad = Column(String, nullable=True)

class BreedingBatch(Base):
    __tablename__ = "breeding_batches"
    id = Column(Integer, primary_key=True)
    batch_no = Column(String, unique=True)
    father_id = Column(Integer)
    mother_id = Column(Integer)
    egg_num = Column(Integer)
    hatch_rate = Column(Float)
    create_time = Column(DateTime, default=datetime.now)

class OperationLog(Base):
    __tablename__ = "operation_logs"
    id = Column(Integer, primary_key=True)
    user = Column(String)
    action = Column(String)
    time = Column(DateTime, default=datetime.now)