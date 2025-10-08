# Database Quick Reference - Life Ink

## 🎯 Quick Links

- **Complete Schema**: [`schema.sql`](../database/schema.sql)
- **Full Documentation**: [`DATABASE_SCHEMA.md`](./DATABASE_SCHEMA.md)
- **FastAPI Integration**: [`FASTAPI_INTEGRATION.md`](./FASTAPI_INTEGRATION.md)

---

## ⚡ Quick Start

### 1. Setup Neon Database

```bash
# Run this SQL file on your Neon database
psql "postgresql://user:pass@host/dbname" < database/schema.sql
```

### 2. Environment Variables

```env
DATABASE_URL=postgresql://user:password@ep-xxx.neon.tech/lifeink
SECRET_KEY=your-secret-key-here
OPENAI_API_KEY=sk-...
```

### 3. Test Connection

```python
from sqlalchemy import create_engine
engine = create_engine(DATABASE_URL)
connection = engine.connect()
print("✅ Connected to Neon!")
```

---

## 📊 Core Tables Reference

### Users Table

```sql
users (
    id UUID PRIMARY KEY,
    email VARCHAR(255) UNIQUE NOT NULL,
    username VARCHAR(100) UNIQUE NOT NULL,
    password_hash VARCHAR(255) NOT NULL,
    user_type VARCHAR(20),  -- 'user', 'artist', 'admin'
    credits INTEGER DEFAULT 10,
    location JSONB,
    rating DECIMAL(3,2)  -- For artists
)
```

**Common Queries:**
```python
# Get user by email
user = db.query(User).filter(User.email == email).first()

# Get all artists
artists = db.query(User).filter(User.user_type == 'artist').all()

# Check credits
if user.credits < 5:
    raise InsufficientCredits()
```

---

### Designs Table

```sql
designs (
    id UUID PRIMARY KEY,
    user_id UUID REFERENCES users(id),
    generator_type VARCHAR(50),  -- 'freestyle', 'life-story', etc.
    status VARCHAR(20),  -- 'generating', 'completed', 'failed'
    input_data JSONB NOT NULL,
    style VARCHAR(100),
    mood VARCHAR(50),
    image_urls TEXT[],
    primary_image_url TEXT,
    is_public BOOLEAN DEFAULT false,
    likes_count INTEGER DEFAULT 0
)
```

**Common Queries:**
```python
# Create design
design = Design(
    user_id=user.id,
    generator_type='life-story',
    input_data={'story': 'My journey...'},
    status='generating'
)
db.add(design)
db.commit()

# Get user's designs
designs = db.query(Design).filter(
    Design.user_id == user.id
).order_by(Design.created_at.desc()).all()

# Get public designs (feed)
public = db.query(Design).filter(
    Design.is_public == True,
    Design.status == 'completed'
).all()
```

---

### Conversations & Messages

```sql
conversations (
    id UUID PRIMARY KEY,
    user_id UUID REFERENCES users(id),
    artist_id UUID REFERENCES users(id),
    unread_count_user INTEGER DEFAULT 0,
    unread_count_artist INTEGER DEFAULT 0
)

messages (
    id UUID PRIMARY KEY,
    conversation_id UUID REFERENCES conversations(id),
    sender_id UUID REFERENCES users(id),
    sender_type VARCHAR(20),  -- 'user' or 'artist'
    content TEXT NOT NULL,
    message_type VARCHAR(20),  -- 'text', 'image', 'design'
    is_read BOOLEAN DEFAULT false
)
```

**Common Queries:**
```python
# Get or create conversation
conv = db.query(Conversation).filter(
    Conversation.user_id == user.id,
    Conversation.artist_id == artist.id
).first()

if not conv:
    conv = Conversation(user_id=user.id, artist_id=artist.id)
    db.add(conv)
    db.commit()

# Send message
message = Message(
    conversation_id=conv.id,
    sender_id=current_user.id,
    sender_type='user',
    content='Hi there!',
    message_type='text'
)
db.add(message)
db.commit()
# Trigger auto-updates conversation.unread_count_*

# Get messages
messages = db.query(Message).filter(
    Message.conversation_id == conv.id
).order_by(Message.created_at.asc()).all()
```

---

## 🎨 Generator Types

### All 10 Generators

| Type | ID | Input Table | Description |
|------|----|----|---|
| **Life Story** | `life-story` | `life_story_inputs` | Personal journey narratives |
| **Freestyle** | `freestyle` | `freestyle_inputs` | Open-ended creative |
| **Couples** | `couples` | `couples_inputs` | Matching designs |
| **Career** | `career` | `career_inputs` | Professional milestones |
| **Cover-Up** | `coverup` | `coverup_inputs` | Transform old tattoos |
| **Extend** | `extend` | `extend_inputs` | Add to existing |
| **Font** | `font` | `font_inputs` | Custom lettering |
| **Ideas** | `ideas` | `ideas_inputs` | Brainstorming |
| **Weird** | `weird` | `weird_inputs` | Experimental |
| **Swap** | `swap` | `swap_inputs` | Style transformation |

### Input Data Pattern

All generators store their data in two places:

1. **`designs.input_data`** (JSONB) - Flexible, always present
2. **Generator-specific table** - Optional, for complex data

**Example:**
```python
# Life Story generator
design = Design(
    generator_type='life-story',
    input_data={
        'story': 'I overcame cancer...',
        'keywords': ['phoenix', 'strength']
    }
)

# Optional: Add detailed data
life_story = LifeStoryInput(
    design_id=design.id,
    story_text='Full detailed story...',
    key_moments=['diagnosis', 'recovery'],
    timeline_events=[
        {'date': '2020-01', 'event': 'diagnosis'},
        {'date': '2021-06', 'event': 'remission'}
    ]
)
```

---

## 🔐 Authentication Flow

### 1. Register

```python
# Hash password
password_hash = pwd_context.hash(plain_password)

# Create user
user = User(
    email='user@example.com',
    username='johndoe',
    password_hash=password_hash,
    credits=10  # Free starting credits
)
db.add(user)
db.commit()
```

### 2. Login

```python
# Verify password
user = db.query(User).filter(User.email == email).first()
if not user or not pwd_context.verify(password, user.password_hash):
    raise InvalidCredentials()

# Create JWT token
token = create_access_token(data={"sub": str(user.id)})
return {"access_token": token, "token_type": "bearer"}
```

### 3. Protect Routes

```python
@app.get("/api/designs/my-designs")
async def get_my_designs(
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    # current_user is automatically injected
    designs = db.query(Design).filter(
        Design.user_id == current_user.id
    ).all()
    return designs
```

---

## 💳 Credits System

### Deduct Credits

```python
CREDIT_COST = 5

# Check credits
if user.credits < CREDIT_COST:
    raise HTTPException(status_code=402, detail="Insufficient credits")

# Deduct
user.credits -= CREDIT_COST

# Log transaction
transaction = CreditTransaction(
    user_id=user.id,
    amount=-CREDIT_COST,
    transaction_type='generation',
    description='Generated tattoo',
    balance_after=user.credits
)
db.add(transaction)
db.commit()
```

### Add Credits

```python
# Purchase or bonus
user.credits += 50

transaction = CreditTransaction(
    user_id=user.id,
    amount=50,
    transaction_type='purchase',
    description='Purchased credit pack',
    balance_after=user.credits
)
db.add(transaction)
db.commit()
```

---

## 🛒 E-Commerce

### Create Order

```python
# Create order
order = Order(
    user_id=user.id,
    order_number=f'ORD-{datetime.now().strftime("%Y%m%d")}-{random.randint(1000,9999)}',
    status='pending',
    subtotal=49.99,
    total=49.99,
    shipping_address={
        'street': '123 Main St',
        'city': 'Los Angeles',
        'state': 'CA',
        'zip': '90001'
    }
)
db.add(order)

# Add order items
for item in cart_items:
    order_item = OrderItem(
        order_id=order.id,
        product_id=item.product_id,
        quantity=item.quantity,
        unit_price=item.price,
        total_price=item.price * item.quantity
    )
    db.add(order_item)

db.commit()
```

### Update Order Status

```python
order.status = 'shipped'
order.tracking_number = 'USPS123456'
order.shipped_at = datetime.now()
db.commit()

# Send notification email
send_shipping_notification(order)
```

---

## 📊 Common Queries

### User Stats

```python
# Get user statistics
stats = {
    'designs_created': db.query(Design).filter(Design.user_id == user.id).count(),
    'favorites': db.query(Favorite).filter(Favorite.user_id == user.id).count(),
    'orders_placed': db.query(Order).filter(Order.user_id == user.id).count(),
    'credits': user.credits
}
```

### Popular Designs

```python
# Most liked designs
popular = db.query(Design).filter(
    Design.is_public == True,
    Design.status == 'completed'
).order_by(Design.likes_count.desc()).limit(20).all()
```

### Artist Search

```python
# Find artists by specialty
artists = db.query(User).filter(
    User.user_type == 'artist',
    User.specialties.contains(['Traditional'])
).all()

# Find nearby artists (with PostGIS)
# See DATABASE_SCHEMA.md for geolocation queries
```

---

## 🔍 Useful Views

### Public Designs Feed

```python
# Use the view for optimized queries
from sqlalchemy import text

public_designs = db.execute(
    text("SELECT * FROM public_designs ORDER BY created_at DESC LIMIT 20")
).fetchall()
```

### Artist Profiles

```python
artist_profiles = db.execute(
    text("SELECT * FROM artist_profiles WHERE rating >= 4.5")
).fetchall()
```

---

## 🚨 Common Errors & Solutions

### 1. Connection Error

```
ERROR: could not connect to server
```

**Solution:** Check your Neon connection string
```python
# Format: postgresql://user:password@host/database
DATABASE_URL = "postgresql://user:pass@ep-xxx.neon.tech/lifeink"
```

### 2. Auth UID Error

```
ERROR: function auth.uid() does not exist
```

**Solution:** You're trying to use RLS. Don't! Use application-layer security instead.

```python
# ❌ DON'T use RLS policies
# ✅ DO use FastAPI dependencies
current_user = Depends(get_current_user)
```

### 3. Insufficient Credits

```python
if user.credits < CREDIT_COST:
    raise HTTPException(
        status_code=402,
        detail=f"Need {CREDIT_COST} credits. You have {user.credits}."
    )
```

---

## 📚 Additional Resources

- **Complete Schema**: [DATABASE_SCHEMA.md](./DATABASE_SCHEMA.md)
- **FastAPI Setup**: [FASTAPI_INTEGRATION.md](./FASTAPI_INTEGRATION.md)
- **Generator Docs**: [docs/generators/](./generators/)
- **Neon Docs**: https://neon.tech/docs

---

## ✅ Quick Checklist

- [ ] Neon database created
- [ ] Schema executed (`schema.sql`)
- [ ] Environment variables configured
- [ ] FastAPI backend setup
- [ ] SQLAlchemy models created
- [ ] Authentication working
- [ ] Test design generation
- [ ] Test chat system
- [ ] Frontend connected
- [ ] Ready for production

---

**Last Updated:** January 2025  
**Database:** Neon PostgreSQL  
**Security:** Application-Layer (FastAPI)  
**Status:** ✅ Production Ready