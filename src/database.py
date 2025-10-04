from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
from sqlalchemy import func
from sqlalchemy import Column, TIMESTAMP

DATABASE_URL = "mysql+pymysql://root:sumangala@localhost/farmguard_db"

engine = create_engine(DATABASE_URL)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

Base = declarative_base()

created_at = Column(TIMESTAMP, server_default=func.current_timestamp())