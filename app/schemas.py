from pydantic import BaseModel, EmailStr, Field
from typing import Optional, List
from datetime import datetime
from decimal import Decimal
from uuid import UUID
from app.models import UserRole, UserStatus, BookingStatus, GeneratorType, ContentStatus


# User Schemas
class UserBase(BaseModel):
    email: EmailStr
    name: str


class UserCreate(UserBase):
    password: str


class UserLogin(BaseModel):
    email: EmailStr
    password: str


class User(UserBase):
    id: UUID
    role: UserRole
    status: UserStatus
    avatar_url: Optional[str] = None
    email_verified: bool = False
    credits: int = 0
    subscription_tier: str = "free"
    created_at: datetime
    
    class Config:
        from_attributes = True


class UserProfile(User):
    phone: Optional[str] = None
    bio: Optional[str] = None
    location_city: Optional[str] = None
    location_state: Optional[str] = None
    
    class Config:
        from_attributes = True


# Artist Schemas
class ArtistBase(BaseModel):
    business_name: Optional[str] = None
    specialties: List[str] = []
    styles: List[str] = []
    years_experience: Optional[int] = None
    hourly_rate: Optional[Decimal] = None
    service_radius: int = 25


class ArtistCreate(ArtistBase):
    pass


class Artist(ArtistBase):
    id: UUID
    verified: bool = False
    rating: Decimal = Decimal("0.00")
    review_count: int = 0
    created_at: datetime
    
    class Config:
        from_attributes = True


# Design Schemas
class DesignBase(BaseModel):
    title: str
    description: Optional[str] = None
    generator_type: GeneratorType
    prompt: str


class DesignCreate(DesignBase):
    style_preferences: Optional[dict] = {}


class Design(DesignBase):
    id: UUID
    user_id: UUID
    image_url: Optional[str] = None
    is_favorite: bool = False
    is_public: bool = False
    likes_count: int = 0
    views_count: int = 0
    status: ContentStatus
    created_at: datetime
    
    class Config:
        from_attributes = True


# Booking Schemas
class BookingRequestBase(BaseModel):
    artist_id: UUID
    requested_date: datetime
    requested_time: datetime
    duration_minutes: int
    service: str
    description: Optional[str] = None


class BookingRequestCreate(BookingRequestBase):
    design_reference_id: Optional[UUID] = None


class BookingRequest(BookingRequestBase):
    id: UUID
    user_id: UUID
    status: BookingStatus
    estimated_price: Optional[Decimal] = None
    final_price: Optional[Decimal] = None
    created_at: datetime
    
    class Config:
        from_attributes = True


# Product Schemas
class ProductBase(BaseModel):
    name: str
    description: Optional[str] = None
    price: Decimal
    category: Optional[str] = None


class ProductCreate(ProductBase):
    slug: str
    sku: Optional[str] = None
    stock_quantity: int = 0


class Product(ProductBase):
    id: UUID
    slug: str
    sku: Optional[str] = None
    stock_quantity: int = 0
    in_stock: bool = True
    featured_image: Optional[str] = None
    status: ContentStatus
    created_at: datetime
    
    class Config:
        from_attributes = True


# Token Schemas
class Token(BaseModel):
    access_token: str
    token_type: str


class TokenData(BaseModel):
    email: Optional[str] = None
    user_id: Optional[UUID] = None


# Response Schemas
class HealthCheck(BaseModel):
    status: str
    database: str
    timestamp: datetime


class MessageResponse(BaseModel):
    message: str
    success: bool = True
