# Life Ink - Complete Database Schema Documentation

## 🎯 Overview

This is the **complete, production-ready SQL schema** for the Life Ink tattoo generation platform, designed specifically for **Neon PostgreSQL** with **application-layer security** (no RLS).

---

## 🔐 Security Model

### ✅ Application-Layer Security (FastAPI + SQLAlchemy)

**All authentication and authorization is handled in your FastAPI backend.**

```python
# Example: FastAPI route with SQLAlchemy security
@app.get("/api/designs/my-designs")
async def get_my_designs(
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    # Application-layer authorization
    designs = db.query(Design).filter(
        Design.user_id == current_user.id
    ).all()
    return designs
```

**Why No RLS?**
- ❌ Supabase's `auth.uid()` doesn't exist in standard PostgreSQL/Neon
- ✅ More flexible and easier to debug
- ✅ Works with any PostgreSQL provider
- ✅ Standard practice for FastAPI applications
- ✅ Better performance (no row-level overhead)

---

## 📊 Schema Overview

### Statistics
- **Total Tables:** 30+
- **Generator Types Supported:** 10
- **Indexes:** 25+
- **Triggers:** 5
- **Views:** 2

### Core Table Groups

1. **Core** (2 tables)
   - `users`
   - `user_preferences`

2. **Generators** (11 tables)
   - `designs` (main table)
   - 10 generator-specific input tables

3. **Social** (4 tables)
   - `favorites`
   - `comments`
   - `design_views`
   - `artist_reviews`

4. **Artist-User** (5 tables)
   - `conversations`
   - `messages`
   - `booking_requests`
   - `artist_reviews`
   - `artist_portfolio`

5. **E-Commerce** (3 tables)
   - `products`
   - `orders`
   - `order_items`

6. **Content** (1 table)
   - `blog_posts`

7. **Subscriptions** (2 tables)
   - `credit_transactions`
   - `subscriptions`

8. **Admin** (2 tables)
   - `admin_logs`
   - `analytics_events`

---

## 🎨 Generator System

### Main Design Table

The `designs` table is the **central table** that stores all generated tattoos across all 10 generator types.

```sql
CREATE TABLE designs (
    id UUID PRIMARY KEY,
    user_id UUID NOT NULL,
    generator_type VARCHAR(50) NOT NULL,
    
    -- Flexible input storage
    input_data JSONB NOT NULL,
    
    -- Style preferences
    style VARCHAR(100),
    mood VARCHAR(50),
    color_preference VARCHAR(50),
    placement VARCHAR(50),
    size VARCHAR(50),
    
    -- Outputs
    image_urls TEXT[],
    primary_image_url TEXT,
    
    -- Metadata
    likes_count INTEGER DEFAULT 0,
    views_count INTEGER DEFAULT 0,
    is_favorite BOOLEAN DEFAULT false,
    is_public BOOLEAN DEFAULT false
);
```

### 10 Generator Types

Each generator type has its own input table for complex/specific data:

| Generator | Table | Purpose |
|-----------|-------|---------|
| **Life Story** | `life_story_inputs` | Personal journey narratives |
| **Freestyle** | `freestyle_inputs` | Open-ended creative prompts |
| **Couples** | `couples_inputs` | Matching/complementary designs |
| **Career** | `career_inputs` | Professional achievements |
| **Cover-Up** | `coverup_inputs` | Transform existing tattoos |
| **Extend** | `extend_inputs` | Add to existing tattoos |
| **Font** | `font_inputs` | Custom lettering |
| **Ideas** | `ideas_inputs` | Brainstorming concepts |
| **Weird** | `weird_inputs` | Experimental/surreal |
| **Swap** | `swap_inputs` | Style transformation |

### Design Input Pattern

Each generator follows this pattern:

1. **Create design record** in `designs` table:
```python
design = Design(
    user_id=current_user.id,
    generator_type='life-story',
    input_data={
        'story': 'My journey...',
        'keywords': ['phoenix', 'rebirth']
    },
    style='traditional',
    mood='bold'
)
```

2. **Create specific input record** (if needed):
```python
life_story = LifeStoryInput(
    design_id=design.id,
    story_text='Detailed story...',
    key_moments=['graduation', 'first job'],
    timeline_events=[...]
)
```

3. **Generate images** (AI generation):
```python
design.image_urls = generate_tattoo_images(design)
design.status = 'completed'
```

---

## 👥 User System

### User Types

```sql
user_type CHECK (user_type IN ('user', 'artist', 'admin'))
```

- **user**: Regular platform users who generate designs
- **artist**: Tattoo artists who connect with users
- **admin**: Platform administrators

### Subscription Plans

```sql
subscription_plan CHECK (subscription_plan IN ('free', 'pro', 'premium'))
```

- **free**: 10 credits, basic features
- **pro**: More credits, advanced features
- **premium**: Unlimited credits, priority support

### User Data Structure

```sql
CREATE TABLE users (
    id UUID PRIMARY KEY,
    email VARCHAR(255) UNIQUE NOT NULL,
    username VARCHAR(100) UNIQUE NOT NULL,
    password_hash VARCHAR(255) NOT NULL, -- bcrypt hash
    full_name VARCHAR(255),
    avatar_url TEXT,
    user_type VARCHAR(20) NOT NULL DEFAULT 'user',
    subscription_plan VARCHAR(50) DEFAULT 'free',
    credits INTEGER DEFAULT 10,
    
    -- Location (for artist matching)
    location JSONB, -- {city, state, country, lat, lng}
    
    -- Artist-specific
    bio TEXT,
    specialties TEXT[], -- ['Traditional', 'Realism']
    rating DECIMAL(3,2),
    review_count INTEGER,
    
    -- Metadata
    verified BOOLEAN DEFAULT false,
    is_active BOOLEAN DEFAULT true,
    created_at TIMESTAMP WITH TIME ZONE DEFAULT NOW()
);
```

---

## 💬 Chat System

### Architecture

```
users (user_id) <---> conversations <---> users (artist_id)
                           |
                           v
                       messages
```

### Conversation Flow

1. **Create conversation**:
```python
conversation = Conversation(
    user_id=user.id,
    artist_id=artist.id,
    design_id=design.id  # Optional
)
```

2. **Send messages**:
```python
message = Message(
    conversation_id=conv.id,
    sender_id=current_user.id,
    sender_type='user',  # or 'artist'
    content='Hi, I love your style!',
    message_type='text'
)
```

3. **Auto-update unread counts** (via trigger):
```sql
-- Trigger automatically updates conversation.unread_count_*
```

### Message Types

- **text**: Plain text message
- **image**: Image attachment
- **design**: Shared design link

---

## 🎯 Artist Booking System

### Booking Flow

```
User → booking_requests → Artist
         ↓
    (pending/accepted/declined)
         ↓
    completed → artist_reviews
```

### Booking Request Structure

```sql
CREATE TABLE booking_requests (
    id UUID PRIMARY KEY,
    user_id UUID NOT NULL,
    artist_id UUID NOT NULL,
    design_id UUID, -- Optional: linked design
    status VARCHAR(20) DEFAULT 'pending',
    preferred_dates JSONB,
    placement VARCHAR(100),
    size_estimate VARCHAR(50),
    budget_range VARCHAR(50),
    additional_notes TEXT
);
```

### Review System

After booking completion, users can leave reviews:

```python
review = ArtistReview(
    artist_id=artist.id,
    user_id=user.id,
    booking_id=booking.id,
    rating=5,  # 1-5 stars
    review_text='Amazing work!',
    is_verified=True  # Verified actual customer
)
# Trigger auto-updates artist.rating and artist.review_count
```

---

## 🛒 E-Commerce System

### Product Management

```sql
CREATE TABLE products (
    id UUID PRIMARY KEY,
    name VARCHAR(255) NOT NULL,
    slug VARCHAR(255) UNIQUE,
    description TEXT,
    category VARCHAR(100),
    price DECIMAL(10, 2) NOT NULL,
    inventory_quantity INTEGER DEFAULT 0,
    image_urls TEXT[],
    is_active BOOLEAN DEFAULT true
);
```

### Order Flow

1. **Create order**:
```python
order = Order(
    user_id=user.id,
    order_number='ORD-2024-001',
    status='pending',
    total=49.99,
    shipping_address={
        'street': '123 Main St',
        'city': 'Los Angeles',
        'state': 'CA',
        'zip': '90001'
    }
)
```

2. **Add order items**:
```python
order_item = OrderItem(
    order_id=order.id,
    product_id=product.id,
    quantity=2,
    unit_price=24.99,
    total_price=49.98
)
```

3. **Update order status**:
```python
order.status = 'processing'  # → shipped → delivered
order.tracking_number = 'USPS123456'
```

---

## 💳 Credits System

### Credit Transactions

Every credit change is logged:

```python
transaction = CreditTransaction(
    user_id=user.id,
    amount=-5,  # Negative = deduction
    transaction_type='generation',
    description='Generated Life Story tattoo',
    design_id=design.id,
    balance_after=user.credits - 5
)

# Update user credits
user.credits -= 5
```

### Transaction Types

- **purchase**: User bought credits
- **generation**: Used credits to generate design
- **subscription**: Credits from subscription renewal
- **bonus**: Promotional credits
- **refund**: Credits refunded
- **admin_adjustment**: Manual admin adjustment

---

## 📝 Blog System

```sql
CREATE TABLE blog_posts (
    id UUID PRIMARY KEY,
    author_id UUID,
    title VARCHAR(255) NOT NULL,
    slug VARCHAR(255) UNIQUE,
    content TEXT NOT NULL,
    featured_image_url TEXT,
    category VARCHAR(100),
    tags TEXT[],
    status VARCHAR(20) DEFAULT 'draft',
    views_count INTEGER DEFAULT 0,
    published_at TIMESTAMP WITH TIME ZONE
);
```

### Publishing Flow

1. Draft → 2. Review → 3. Published

```python
# Create draft
post = BlogPost(
    author_id=admin.id,
    title='10 Tattoo Aftercare Tips',
    slug='tattoo-aftercare-tips',
    content='...',
    status='draft'
)

# Publish
post.status = 'published'
post.published_at = datetime.now()
```

---

## 📊 Analytics

### Event Tracking

```python
event = AnalyticsEvent(
    event_type='design_created',
    user_id=user.id,
    session_id=session.id,
    page_url='/generate',
    properties={
        'generator_type': 'life-story',
        'style': 'traditional'
    }
)
```

### Common Events

- `design_created`
- `design_viewed`
- `design_liked`
- `message_sent`
- `booking_requested`
- `order_placed`
- `credit_purchased`

---

## 🔧 Triggers & Automation

### 1. Auto-Update Timestamps

```sql
CREATE TRIGGER update_users_updated_at
    BEFORE UPDATE ON users
    FOR EACH ROW EXECUTE FUNCTION update_updated_at_column();
```

### 2. Conversation Updates on Message

When a new message is sent, automatically:
- Update conversation `updated_at`
- Increment unread count for recipient

### 3. Design Likes Counter

When user likes/unlikes design:
- Automatically update `designs.likes_count`

### 4. Artist Rating Calculation

When review is added/updated/deleted:
- Automatically recalculate `users.rating`
- Update `users.review_count`

---

## 🗂️ Indexes for Performance

### Critical Indexes

```sql
-- User lookups
CREATE INDEX idx_users_email ON users(email);
CREATE INDEX idx_users_username ON users(username);

-- Design queries
CREATE INDEX idx_designs_user_id ON designs(user_id);
CREATE INDEX idx_designs_generator_type ON designs(generator_type);
CREATE INDEX idx_designs_created_at ON designs(created_at DESC);

-- Messages (chat)
CREATE INDEX idx_messages_conversation_id ON messages(conversation_id);
CREATE INDEX idx_messages_is_read ON messages(is_read) WHERE is_read = false;

-- Orders
CREATE INDEX idx_orders_user_id ON orders(user_id);
CREATE INDEX idx_orders_status ON orders(status);
```

### GIN Indexes (JSON/Arrays)

```sql
-- For JSONB queries
CREATE INDEX idx_users_location ON users USING gin(location);

-- For array queries
CREATE INDEX idx_designs_tags ON designs USING gin(tags);
```

---

## 📖 Views for Common Queries

### Public Designs Feed

```sql
CREATE VIEW public_designs AS
SELECT 
    d.id,
    d.user_id,
    u.username,
    u.avatar_url,
    d.generator_type,
    d.title,
    d.primary_image_url,
    d.likes_count,
    d.created_at
FROM designs d
JOIN users u ON d.user_id = u.id
WHERE d.is_public = true AND d.status = 'completed';
```

Usage:
```python
public_designs = db.query(PublicDesignsView).order_by(
    PublicDesignsView.created_at.desc()
).limit(20).all()
```

### Artist Profiles

```sql
CREATE VIEW artist_profiles AS
SELECT 
    u.id,
    u.username,
    u.full_name,
    u.avatar_url,
    u.rating,
    u.review_count,
    COUNT(DISTINCT ap.id) as portfolio_count
FROM users u
LEFT JOIN artist_portfolio ap ON u.id = ap.artist_id
WHERE u.user_type = 'artist'
GROUP BY u.id;
```

---

## 🚀 FastAPI Integration Examples

### User Authentication

```python
# models.py
from sqlalchemy import Column, String, Integer, TIMESTAMP
from sqlalchemy.dialects.postgresql import UUID
import uuid

class User(Base):
    __tablename__ = "users"
    
    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    email = Column(String(255), unique=True, nullable=False)
    password_hash = Column(String(255), nullable=False)
    credits = Column(Integer, default=10)
    
# auth.py
from passlib.context import CryptContext

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

def verify_password(plain, hashed):
    return pwd_context.verify(plain, hashed)

def get_password_hash(password):
    return pwd_context.hash(password)
```

### Design Generation

```python
@app.post("/api/designs/generate")
async def generate_design(
    request: DesignRequest,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    # Check credits
    if current_user.credits < 5:
        raise HTTPException(status_code=402, detail="Insufficient credits")
    
    # Create design
    design = Design(
        user_id=current_user.id,
        generator_type=request.generator_type,
        input_data=request.input_data,
        style=request.style,
        mood=request.mood,
        status='generating'
    )
    db.add(design)
    
    # Deduct credits
    current_user.credits -= 5
    transaction = CreditTransaction(
        user_id=current_user.id,
        amount=-5,
        transaction_type='generation',
        design_id=design.id,
        balance_after=current_user.credits
    )
    db.add(transaction)
    
    db.commit()
    
    # Generate images (async task)
    background_tasks.add_task(generate_tattoo_ai, design.id)
    
    return design
```

### Artist Search with Geolocation

```python
from geoalchemy2 import Geography
from sqlalchemy import func

@app.get("/api/artists/nearby")
async def find_nearby_artists(
    lat: float,
    lng: float,
    radius_km: int = 50,
    db: Session = Depends(get_db)
):
    # Using PostGIS for geospatial queries
    user_point = func.ST_SetSRID(func.ST_MakePoint(lng, lat), 4326)
    
    artists = db.query(User).filter(
        User.user_type == 'artist',
        func.ST_DWithin(
            func.ST_SetSRID(
                func.ST_MakePoint(
                    User.location['lng'].astext.cast(Float),
                    User.location['lat'].astext.cast(Float)
                ), 
                4326
            ).cast(Geography),
            user_point.cast(Geography),
            radius_km * 1000  # Convert to meters
        )
    ).all()
    
    return artists
```

---

## 🔒 Security Best Practices

### 1. Password Hashing

```python
# Always use bcrypt (already in schema)
from passlib.context import CryptContext

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")
hashed = pwd_context.hash(plain_password)
```

### 2. SQL Injection Prevention

```python
# ✅ GOOD: Use SQLAlchemy ORM
designs = db.query(Design).filter(Design.user_id == user_id).all()

# ❌ BAD: Raw SQL with string interpolation
db.execute(f"SELECT * FROM designs WHERE user_id = '{user_id}'")
```

### 3. Authorization Checks

```python
# Always verify ownership
@app.delete("/api/designs/{design_id}")
async def delete_design(
    design_id: UUID,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    design = db.query(Design).filter(Design.id == design_id).first()
    
    if not design:
        raise HTTPException(status_code=404)
    
    # Authorization check
    if design.user_id != current_user.id and current_user.user_type != 'admin':
        raise HTTPException(status_code=403, detail="Not authorized")
    
    db.delete(design)
    db.commit()
```

### 4. Rate Limiting

```python
from slowapi import Limiter
from slowapi.util import get_remote_address

limiter = Limiter(key_func=get_remote_address)

@app.post("/api/designs/generate")
@limiter.limit("10/minute")
async def generate_design(...):
    ...
```

---

## 📦 Sample Data

The schema includes sample users for development:

```sql
-- Password: 'admin123' (bcrypt hashed)
admin@lifeink.com (admin)
artist@lifeink.com (artist)
user@lifeink.com (user)
```

---

## 🎯 Next Steps

1. **Run Schema**: Execute `schema.sql` on your Neon database
2. **Setup FastAPI**: Create SQLAlchemy models matching this schema
3. **Implement Auth**: JWT-based authentication with FastAPI
4. **Connect Frontend**: Update frontend to use FastAPI endpoints
5. **Add AI Integration**: Connect OpenAI/Stability AI for image generation

---

## 📚 Additional Resources

- [Neon Documentation](https://neon.tech/docs)
- [FastAPI + SQLAlchemy Guide](https://fastapi.tiangolo.com/tutorial/sql-databases/)
- [PostgreSQL JSON Functions](https://www.postgresql.org/docs/current/functions-json.html)
- [SQLAlchemy ORM Tutorial](https://docs.sqlalchemy.org/en/14/orm/tutorial.html)

---

## ✅ Schema Checklist

- [x] All 10 generator types supported
- [x] User authentication (email/password)
- [x] Artist-user chat system
- [x] Booking & review system
- [x] E-commerce (products/orders)
- [x] Credit system
- [x] Blog/content management
- [x] Analytics tracking
- [x] Proper indexes
- [x] Automated triggers
- [x] Sample data
- [x] **NO RLS** - Application-layer security only
- [x] **Neon PostgreSQL compatible**

---

**Status:** ✅ Production Ready  
**Last Updated:** January 2025  
**Database:** Neon PostgreSQL  
**Security:** Application-Layer (FastAPI)