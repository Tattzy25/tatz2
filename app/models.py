from sqlalchemy import Column, String, Integer, Boolean, DateTime, Text, DECIMAL, ARRAY, Enum, ForeignKey, CheckConstraint, UniqueConstraint
from sqlalchemy.dialects.postgresql import UUID, JSONB, INET
from sqlalchemy.sql import func
from geoalchemy2 import Geography
import enum
import uuid
from app.database import Base


# Enums matching the database
class UserRole(str, enum.Enum):
    USER = "user"
    ARTIST = "artist"
    ADMIN = "admin"


class UserStatus(str, enum.Enum):
    ACTIVE = "active"
    SUSPENDED = "suspended"
    DELETED = "deleted"


class BookingStatus(str, enum.Enum):
    PENDING = "pending"
    ACCEPTED = "accepted"
    REJECTED = "rejected"
    COMPLETED = "completed"
    CANCELLED = "cancelled"


class GeneratorType(str, enum.Enum):
    LIFE_STORY = "life_story"
    COUPLES = "couples"
    CAREER = "career"
    COVERUP = "coverup"
    EXTEND = "extend"
    SWAP = "swap"
    FONT = "font"
    FREESTYLE = "freestyle"
    IDEAS = "ideas"
    WEIRD = "weird"


class ContentStatus(str, enum.Enum):
    DRAFT = "draft"
    PUBLISHED = "published"
    ARCHIVED = "archived"


# Models
class User(Base):
    __tablename__ = "users"
    
    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    email = Column(String(255), unique=True, nullable=False, index=True)
    password_hash = Column(Text, nullable=False)
    name = Column(String(255), nullable=False)
    avatar_url = Column(Text)
    role = Column(Enum(UserRole), default=UserRole.USER, nullable=False)
    status = Column(Enum(UserStatus), default=UserStatus.ACTIVE, nullable=False)
    email_verified = Column(Boolean, default=False)
    phone = Column(String(50))
    bio = Column(Text)
    
    # Location
    location_lat = Column(DECIMAL(10, 8))
    location_lng = Column(DECIMAL(11, 8))
    location_address = Column(Text)
    location_city = Column(String(100))
    location_state = Column(String(100))
    location_zip_code = Column(String(20))
    location_country = Column(String(100), default="USA")
    location_point = Column(Geography(geometry_type='POINT', srid=4326))
    
    # Preferences
    preferences = Column(JSONB, default={})
    
    # Credits/subscription
    credits = Column(Integer, default=0)
    subscription_tier = Column(String(50), default="free")
    subscription_expires_at = Column(DateTime(timezone=True))
    
    # Timestamps
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), server_default=func.now(), onupdate=func.now())
    last_login_at = Column(DateTime(timezone=True))


class Artist(Base):
    __tablename__ = "artists"
    
    id = Column(UUID(as_uuid=True), ForeignKey("users.id", ondelete="CASCADE"), primary_key=True)
    verified = Column(Boolean, default=False)
    specialties = Column(ARRAY(Text), default=[])
    styles = Column(ARRAY(Text), default=[])
    years_experience = Column(Integer)
    rating = Column(DECIMAL(3, 2), default=0.00)
    review_count = Column(Integer, default=0)
    
    # Service area
    service_radius = Column(Integer, default=25)
    
    # Pricing
    hourly_rate = Column(DECIMAL(10, 2))
    minimum_charge = Column(DECIMAL(10, 2))
    consultation_fee = Column(DECIMAL(10, 2))
    
    # Availability
    availability = Column(JSONB, default={})
    
    # Business info
    business_name = Column(String(255))
    business_license = Column(String(100))
    instagram_handle = Column(String(100))
    website_url = Column(Text)
    
    # Stats
    total_bookings = Column(Integer, default=0)
    completed_bookings = Column(Integer, default=0)
    total_revenue = Column(DECIMAL(12, 2), default=0.00)
    response_time_minutes = Column(Integer, default=0)
    acceptance_rate = Column(DECIMAL(5, 2), default=0.00)
    
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), server_default=func.now(), onupdate=func.now())


class PortfolioItem(Base):
    __tablename__ = "portfolio_items"
    
    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    artist_id = Column(UUID(as_uuid=True), ForeignKey("artists.id", ondelete="CASCADE"), nullable=False)
    title = Column(String(255), nullable=False)
    description = Column(Text)
    image_url = Column(Text, nullable=False)
    style = Column(String(100))
    category = Column(String(100))
    tags = Column(ARRAY(Text), default=[])
    likes_count = Column(Integer, default=0)
    views_count = Column(Integer, default=0)
    featured = Column(Boolean, default=False)
    display_order = Column(Integer, default=0)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), server_default=func.now(), onupdate=func.now())


class Design(Base):
    __tablename__ = "designs"
    
    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    user_id = Column(UUID(as_uuid=True), ForeignKey("users.id", ondelete="CASCADE"), nullable=False)
    title = Column(String(255), nullable=False)
    description = Column(Text)
    generator_type = Column(Enum(GeneratorType), nullable=False)
    
    # Generation inputs
    prompt = Column(Text, nullable=False)
    style_preferences = Column(JSONB, default={})
    
    # Generated outputs
    image_url = Column(Text)
    ai_model = Column(String(100))
    generation_metadata = Column(JSONB, default={})
    
    # User interaction
    is_favorite = Column(Boolean, default=False)
    is_public = Column(Boolean, default=False)
    likes_count = Column(Integer, default=0)
    views_count = Column(Integer, default=0)
    downloads_count = Column(Integer, default=0)
    
    # Status
    status = Column(Enum(ContentStatus), default=ContentStatus.DRAFT)
    
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), server_default=func.now(), onupdate=func.now())


class BookingRequest(Base):
    __tablename__ = "booking_requests"
    
    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    user_id = Column(UUID(as_uuid=True), ForeignKey("users.id", ondelete="CASCADE"), nullable=False)
    artist_id = Column(UUID(as_uuid=True), ForeignKey("artists.id", ondelete="CASCADE"), nullable=False)
    conversation_id = Column(UUID(as_uuid=True), ForeignKey("conversations.id", ondelete="SET NULL"))
    
    # Booking details
    requested_date = Column(DateTime(timezone=True), nullable=False)
    requested_time = Column(DateTime(timezone=True), nullable=False)
    duration_minutes = Column(Integer, nullable=False)
    service = Column(String(255), nullable=False)
    description = Column(Text)
    design_reference_id = Column(UUID(as_uuid=True), ForeignKey("designs.id", ondelete="SET NULL"))
    
    # Pricing
    estimated_price = Column(DECIMAL(10, 2))
    final_price = Column(DECIMAL(10, 2))
    deposit_amount = Column(DECIMAL(10, 2))
    deposit_paid = Column(Boolean, default=False)
    
    # Status
    status = Column(Enum(BookingStatus), default=BookingStatus.PENDING)
    rejection_reason = Column(Text)
    
    # Actual appointment time
    confirmed_date = Column(DateTime(timezone=True))
    confirmed_time = Column(DateTime(timezone=True))
    
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), server_default=func.now(), onupdate=func.now())


class Conversation(Base):
    __tablename__ = "conversations"
    
    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    user_id = Column(UUID(as_uuid=True), ForeignKey("users.id", ondelete="CASCADE"), nullable=False)
    artist_id = Column(UUID(as_uuid=True), ForeignKey("artists.id", ondelete="CASCADE"), nullable=False)
    last_message_at = Column(DateTime(timezone=True))
    user_unread_count = Column(Integer, default=0)
    artist_unread_count = Column(Integer, default=0)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), server_default=func.now(), onupdate=func.now())
    
    __table_args__ = (
        UniqueConstraint('user_id', 'artist_id', name='unique_user_artist_conversation'),
    )


class Product(Base):
    __tablename__ = "products"
    
    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    name = Column(String(255), nullable=False)
    slug = Column(String(255), unique=True, nullable=False)
    description = Column(Text)
    short_description = Column(Text)
    price = Column(DECIMAL(10, 2), nullable=False)
    sale_price = Column(DECIMAL(10, 2))
    sku = Column(String(100), unique=True)
    
    # Inventory
    stock_quantity = Column(Integer, default=0)
    low_stock_threshold = Column(Integer, default=5)
    in_stock = Column(Boolean, default=True)
    
    # Images
    images = Column(ARRAY(Text), default=[])
    featured_image = Column(Text)
    
    # Categories & tags
    category = Column(String(100))
    tags = Column(ARRAY(Text), default=[])
    
    # Product details
    weight_oz = Column(DECIMAL(6, 2))
    dimensions = Column(JSONB)
    
    # Status
    status = Column(Enum(ContentStatus), default=ContentStatus.DRAFT)
    featured = Column(Boolean, default=False)
    
    # Stats
    views_count = Column(Integer, default=0)
    sales_count = Column(Integer, default=0)
    
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), server_default=func.now(), onupdate=func.now())
