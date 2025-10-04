from database import engine
from models.schema import Base

# This will create all tables defined in schema.py
Base.metadata.create_all(bind=engine)
print("Database tables created successfully.")