import uuid
from sqlalchemy import (
    Column, String, Boolean, TIMESTAMP, ForeignKey, Text, JSON, Date, text
)
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import relationship
from pgvector.sqlalchemy import Vector
from sqlalchemy.orm import declarative_base

Base = declarative_base()


class User(Base):
    __tablename__ = "users"

    user_id = Column(UUID(as_uuid=True), primary_key=True, server_default=text("uuid_generate_v4()"))
    phone = Column(String(20), unique=True)
    email = Column(String(100), unique=True)
    password = Column(Text, nullable=False)
    verified = Column(Boolean, default=False)
    created_at = Column(TIMESTAMP, server_default=text("NOW()"))
    updated_at = Column(TIMESTAMP)

    photos = relationship("Photo", back_populates="user", cascade="all, delete")
    profile = relationship("Profile", back_populates="user", uselist=False)
    vector = relationship("Vector", back_populates="user", uselist=False)


class Photo(Base):
    __tablename__ = "photos"

    photo_id = Column(UUID(as_uuid=True), primary_key=True, server_default=text("uuid_generate_v4()"))
    user_id = Column(UUID(as_uuid=True), ForeignKey("users.user_id", ondelete="CASCADE"))
    s3_url = Column(Text, nullable=False)
    created_at = Column(TIMESTAMP, server_default=text("NOW()"))

    user = relationship("User", back_populates="photos")
    profile = relationship("Profile", back_populates="photo")


class Profile(Base):
    __tablename__ = "profiles"

    profile_id = Column(UUID(as_uuid=True), primary_key=True, server_default=text("uuid_generate_v4()"))
    user_id = Column(UUID(as_uuid=True), ForeignKey("users.user_id", ondelete="CASCADE"), unique=True)
    name = Column(String(100), nullable=False)
    birth_date = Column(Date)
    gender = Column(String(20))
    city = Column(String(100))
    bio = Column(Text)
    interests = Column(JSON)
    photo_id = Column(UUID(as_uuid=True), ForeignKey("photos.photo_id", ondelete="CASCADE"))
    created_at = Column(TIMESTAMP, server_default=text("NOW()"))
    updated_at = Column(TIMESTAMP)

    user = relationship("User", back_populates="profile")
    photo = relationship("Photo", back_populates="profile")


class Interaction(Base):
    __tablename__ = "interactions"

    interaction_id = Column(UUID(as_uuid=True), primary_key=True, server_default=text("uuid_generate_v4()"))
    user_id = Column(UUID(as_uuid=True), ForeignKey("users.user_id", ondelete="CASCADE"))
    profile_id = Column(UUID(as_uuid=True), ForeignKey("profiles.profile_id", ondelete="CASCADE"))
    action = Column(String(100))
    comment = Column(Text)
    created_at = Column(TIMESTAMP, server_default=text("NOW()"))

    user = relationship("User")
    profile = relationship("Profile")


class Vector(Base):
    __tablename__ = "vectors"

    user_id = Column(UUID(as_uuid=True), ForeignKey("users.user_id", ondelete="CASCADE"), primary_key=True)
    feature_vector = Column(Vector(512))

    user = relationship("User", back_populates="vector")
