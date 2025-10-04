from sqlalchemy import (
    Column, Integer, String, ForeignKey, DateTime, Text, Enum, TIMESTAMP, Date
)
from sqlalchemy.orm import relationship
from database import Base
import uuid
from database import Base
from sqlalchemy import func
class User(Base):
    __tablename__ = 'users'
    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    username = Column(String(50), unique=True, index=True, nullable=False)
    password_hash = Column(String(128), nullable=False)
    role = Column(Enum('farmer', 'company', 'veterinarian'), nullable=False)
    phone_number = Column(String(20), unique=True, nullable=False)
    created_at = Column(TIMESTAMP, server_default=func.current_timestamp())

    farmer_profile = relationship("FarmerProfile", uselist=False, back_populates="user")
    company_profile = relationship("CompanyProfile", uselist=False, back_populates="user")
    veterinarian_profile = relationship("VeterinarianProfile", uselist=False, back_populates="user")
    forum_posts = relationship("ForumPost", back_populates="author")
    health_calendar_tasks = relationship("HealthCalendarTask", back_populates="user")

class FarmerProfile(Base):
    __tablename__ = 'farmer_profiles'
    user_id = Column(Integer, ForeignKey('users.id'), primary_key=True)
    full_name = Column(String(100))
    email = Column(String(100))
    language = Column(String(50))
    location = Column(String(100))
    experience_years = Column(String(10))
    farm_type = Column(String(50))
    breed_type = Column(String(50))
    farm_size = Column(Integer)
    farm_capacity = Column(Integer)
    housing_type = Column(String(50))
    water_source = Column(String(50))
    waste_management = Column(String(50))
    vaccination_record_status = Column(String(50))
    past_outbreaks_details = Column(Text)

    user = relationship("User", back_populates="farmer_profile")

class CompanyProfile(Base):
    __tablename__ = 'company_profiles'
    user_id = Column(Integer, ForeignKey('users.id'), primary_key=True)
    company_name = Column(String(100))
    company_type = Column(String(50))
    registration_number = Column(String(50))
    gst_number = Column(String(50), nullable=True)
    email = Column(String(100))
    address = Column(Text)
    branch_address = Column(Text, nullable=True)
    district = Column(String(50))
    state = Column(String(50))
    services_provided = Column(Text)
    target_livestock = Column(Enum('Poultry', 'Pig', 'Both'))
    capacity = Column(String(50))
    business_license_url = Column(String(255), nullable=True)

    user = relationship("User", back_populates="company_profile")

class VeterinarianProfile(Base):
    __tablename__ = 'veterinarian_profiles'
    user_id = Column(Integer, ForeignKey('users.id'), primary_key=True)
    full_name = Column(String(100))
    gender = Column(String(20), nullable=True)
    date_of_birth = Column(Date)
    email = Column(String(100))
    license_id = Column(String(50))
    qualification = Column(String(100))
    experience_years = Column(String(10))
    specialization = Column(Enum('Poultry', 'Pig', 'Both', 'Other'))
    workplace = Column(String(100))
    district = Column(String(50))
    state = Column(String(50))
    availability = Column(Text)
    consultation_mode = Column(Enum('On-site', 'Online', 'Phone/Video'))
    id_proof_url = Column(String(255), nullable=True)
    certificate_url = Column(String(255), nullable=True)

    user = relationship("User", back_populates="veterinarian_profile")

class ForumPost(Base):
    __tablename__ = 'forum_posts'
    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    author_id = Column(Integer, ForeignKey('users.id'))
    content = Column(Text)
    created_at = Column(TIMESTAMP, server_default=func.current_timestamp())

    author = relationship("User", back_populates="forum_posts")
    likes = relationship("PostLike", back_populates="post")

class PostLike(Base):
    __tablename__ = 'post_likes'
    post_id = Column(Integer, ForeignKey('forum_posts.id'), primary_key=True)
    user_id = Column(Integer, ForeignKey('users.id'), primary_key=True)

    post = relationship("ForumPost", back_populates="likes")
    user = relationship("User")

class HealthCalendarTask(Base):
    __tablename__ = 'health_calendar_tasks'
    id = Column(String(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    user_id = Column(Integer, ForeignKey('users.id'))
    task_date = Column(Date)
    task_description = Column(String(255))
    category = Column(Enum('vaccination', 'deworming', 'health-check', 'management', 'supplement'))
    status = Column(Enum('pending', 'done'), default='pending')
    completion_photo_url = Column(String(255), nullable=True)
    completion_description = Column(Text, nullable=True)
    created_at = Column(TIMESTAMP, server_default=func.current_timestamp())

    user = relationship("User", back_populates="health_calendar_tasks")