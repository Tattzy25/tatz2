# Neon Database Backend Integration Guide

## Overview

This guide explains how to connect the Life Ink frontend (Artist Dashboard, User Dashboard, Chat, and Geolocation features) to your Neon PostgreSQL database.

**IMPORTANT:** Never put database credentials in your frontend code. All database connections must happen through a backend API server.

## Architecture

```
Frontend (React) → Backend API Server → Neon PostgreSQL Database
                         ↓
                   Google Maps API
```

## Setup Steps

### 1. Backend API Server

You need to create a backend server (Node.js/Express, Python/FastAPI, etc.) that:
- Connects to your Neon database
- Exposes REST API endpoints
- Handles authentication
- Manages Google Maps API calls

Example using Node.js/Express:

```javascript
// server.js
const express = require('express');
const { Pool } = require('pg');
const cors = require('cors');

const app = express();
app.use(cors());
app.use(express.json());

// Connect to Neon
const pool = new Pool({
  connectionString: 'postgresql://neondb_owner:npg_etr1Q3HWAzDJ@ep-noisy-bush-admjxwy3-pooler.c-2.us-east-1.aws.neon.tech/neondb?sslmode=require',
  ssl: { rejectUnauthorized: false }
});

// Example endpoint
app.get('/api/artists', async (req, res) => {
  try {
    const { lat, lng, radius, styles, minRating } = req.query;
    
    // Query your Neon database
    const result = await pool.query(
      'SELECT * FROM artists WHERE rating >= $1',
      [minRating || 0]
    );
    
    res.json(result.rows);
  } catch (error) {
    console.error('Database error:', error);
    res.status(500).json({ error: 'Server error' });
  }
});

app.listen(3001, () => {
  console.log('Backend server running on port 3001');
});
```

### 2. Database Schema

Create these tables in your Neon database:

```sql
-- Users table
CREATE TABLE users (
  id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  name VARCHAR(255) NOT NULL,
  email VARCHAR(255) UNIQUE NOT NULL,
  avatar_url VARCHAR(500),
  latitude DECIMAL(10, 8),
  longitude DECIMAL(11, 8),
  city VARCHAR(100),
  state VARCHAR(50),
  created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Artists table
CREATE TABLE artists (
  id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  name VARCHAR(255) NOT NULL,
  email VARCHAR(255) UNIQUE NOT NULL,
  phone VARCHAR(20),
  avatar_url VARCHAR(500),
  bio TEXT,
  years_experience INTEGER,
  rating DECIMAL(2, 1) DEFAULT 0,
  review_count INTEGER DEFAULT 0,
  verified BOOLEAN DEFAULT false,
  latitude DECIMAL(10, 8) NOT NULL,
  longitude DECIMAL(11, 8) NOT NULL,
  address VARCHAR(255),
  city VARCHAR(100),
  state VARCHAR(50),
  zip_code VARCHAR(10),
  service_radius INTEGER DEFAULT 25,
  hourly_rate DECIMAL(10, 2),
  minimum_charge DECIMAL(10, 2),
  consultation_fee DECIMAL(10, 2),
  instagram VARCHAR(255),
  facebook VARCHAR(255),
  website VARCHAR(255),
  created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
  updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Artist specialties (many-to-many)
CREATE TABLE artist_specialties (
  artist_id UUID REFERENCES artists(id) ON DELETE CASCADE,
  specialty VARCHAR(100),
  PRIMARY KEY (artist_id, specialty)
);

-- Artist styles (many-to-many)
CREATE TABLE artist_styles (
  artist_id UUID REFERENCES artists(id) ON DELETE CASCADE,
  style VARCHAR(100),
  PRIMARY KEY (artist_id, style)
);

-- Portfolio items
CREATE TABLE portfolio_items (
  id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  artist_id UUID REFERENCES artists(id) ON DELETE CASCADE,
  image_url VARCHAR(500) NOT NULL,
  title VARCHAR(255),
  description TEXT,
  style VARCHAR(100),
  tags TEXT[],
  created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Conversations
CREATE TABLE conversations (
  id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  user_id UUID REFERENCES users(id) ON DELETE CASCADE,
  artist_id UUID REFERENCES artists(id) ON DELETE CASCADE,
  created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
  updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Messages
CREATE TABLE messages (
  id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  conversation_id UUID REFERENCES conversations(id) ON DELETE CASCADE,
  sender_id UUID NOT NULL,
  sender_type VARCHAR(10) CHECK (sender_type IN ('user', 'artist')),
  content TEXT NOT NULL,
  message_type VARCHAR(20) CHECK (message_type IN ('text', 'image', 'booking-request')),
  image_url VARCHAR(500),
  read_at TIMESTAMP,
  created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Booking requests
CREATE TABLE booking_requests (
  id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  user_id UUID REFERENCES users(id) ON DELETE CASCADE,
  artist_id UUID REFERENCES artists(id) ON DELETE CASCADE,
  booking_date DATE NOT NULL,
  booking_time TIME NOT NULL,
  duration INTEGER NOT NULL,
  service VARCHAR(255) NOT NULL,
  description TEXT,
  status VARCHAR(20) CHECK (status IN ('pending', 'accepted', 'rejected', 'completed', 'cancelled')),
  estimated_price DECIMAL(10, 2),
  created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
  updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Connection requests
CREATE TABLE connection_requests (
  id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  user_id UUID REFERENCES users(id) ON DELETE CASCADE,
  artist_id UUID REFERENCES artists(id) ON DELETE CASCADE,
  message TEXT,
  status VARCHAR(20) CHECK (status IN ('pending', 'accepted', 'rejected')),
  created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Artist availability
CREATE TABLE artist_availability (
  id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  artist_id UUID REFERENCES artists(id) ON DELETE CASCADE,
  day_of_week VARCHAR(10) CHECK (day_of_week IN ('monday', 'tuesday', 'wednesday', 'thursday', 'friday', 'saturday', 'sunday')),
  start_time TIME NOT NULL,
  end_time TIME NOT NULL,
  PRIMARY KEY (artist_id, day_of_week, start_time)
);

-- Create indexes for better performance
CREATE INDEX idx_artists_location ON artists(latitude, longitude);
CREATE INDEX idx_artists_rating ON artists(rating);
CREATE INDEX idx_messages_conversation ON messages(conversation_id);
CREATE INDEX idx_bookings_artist ON booking_requests(artist_id);
CREATE INDEX idx_bookings_user ON booking_requests(user_id);
```

### 3. API Endpoints to Implement

The frontend expects these endpoints (see `/services/api.ts`):

#### Artists API
- `GET /api/artists?lat=&lng=&radius=&styles=&minRating=` - Get artists with filters
- `GET /api/artists/:artistId` - Get single artist
- `PUT /api/artists/:artistId` - Update artist profile
- `GET /api/artists/:artistId/stats` - Get artist statistics
- `POST /api/artists/:artistId/portfolio` - Add portfolio item
- `DELETE /api/artists/:artistId/portfolio/:itemId` - Delete portfolio item

#### Chat API
- `GET /api/chat/conversations?userId=&userType=` - Get conversations
- `GET /api/chat/conversations/:conversationId/messages` - Get messages
- `POST /api/chat/conversations/:conversationId/messages` - Send message
- `POST /api/chat/conversations/:conversationId/read` - Mark as read
- `POST /api/chat/conversations` - Create conversation

#### Booking API
- `POST /api/bookings` - Create booking
- `GET /api/bookings?userId=&userType=` - Get bookings
- `PATCH /api/bookings/:bookingId` - Update booking status

#### Connection API
- `POST /api/connections` - Send connection request
- `GET /api/connections?artistId=` - Get connection requests
- `PATCH /api/connections/:requestId` - Accept/reject connection

#### Location API
- `POST /api/location/geocode` - Convert address to coordinates
- `POST /api/location/reverse-geocode` - Convert coordinates to address

### 4. Google Maps Integration

Add Google Maps API to your backend:

```javascript
// backend/utils/maps.js
const axios = require('axios');

const GOOGLE_MAPS_API_KEY = process.env.GOOGLE_MAPS_API_KEY;

async function geocodeAddress(address) {
  const response = await axios.get(
    'https://maps.googleapis.com/maps/api/geocode/json',
    {
      params: {
        address: address,
        key: GOOGLE_MAPS_API_KEY
      }
    }
  );
  
  if (response.data.status === 'OK') {
    const location = response.data.results[0].geometry.location;
    return {
      lat: location.lat,
      lng: location.lng
    };
  }
  
  throw new Error('Geocoding failed');
}

async function reverseGeocode(lat, lng) {
  const response = await axios.get(
    'https://maps.googleapis.com/maps/api/geocode/json',
    {
      params: {
        latlng: `${lat},${lng}`,
        key: GOOGLE_MAPS_API_KEY
      }
    }
  );
  
  if (response.data.status === 'OK') {
    return response.data.results[0].formatted_address;
  }
  
  throw new Error('Reverse geocoding failed');
}

module.exports = { geocodeAddress, reverseGeocode };
```

### 5. Environment Variables

Create a `.env` file in your backend:

```env
# Neon Database
DATABASE_URL=postgresql://neondb_owner:npg_etr1Q3HWAzDJ@ep-noisy-bush-admjxwy3-pooler.c-2.us-east-1.aws.neon.tech/neondb?sslmode=require

# Google Maps
GOOGLE_MAPS_API_KEY=your_google_maps_api_key_here

# Server
PORT=3001

# JWT Secret (for authentication)
JWT_SECRET=your_jwt_secret_here
```

### 6. Frontend Configuration

Update your frontend to point to your backend API:

Create a `.env.local` file in your frontend:

```env
VITE_API_URL=http://localhost:3001/api
```

Or for production:

```env
VITE_API_URL=https://your-backend-api.com/api
```

### 7. Real-time Chat (Optional)

For real-time messaging, add WebSocket support:

```javascript
// backend/server.js
const { Server } = require('socket.io');
const http = require('http');

const server = http.createServer(app);
const io = new Server(server, {
  cors: {
    origin: "http://localhost:5173", // Your frontend URL
    methods: ["GET", "POST"]
  }
});

io.on('connection', (socket) => {
  console.log('User connected:', socket.id);
  
  socket.on('join-conversation', (conversationId) => {
    socket.join(conversationId);
  });
  
  socket.on('send-message', async (data) => {
    // Save message to database
    const message = await saveMessage(data);
    
    // Emit to all users in conversation
    io.to(data.conversationId).emit('new-message', message);
  });
  
  socket.on('disconnect', () => {
    console.log('User disconnected:', socket.id);
  });
});

server.listen(3001);
```

## Security Best Practices

1. **Never expose database credentials in frontend**
2. **Use environment variables** for all secrets
3. **Implement authentication** (JWT, OAuth, etc.)
4. **Validate all inputs** on the backend
5. **Use HTTPS** in production
6. **Implement rate limiting** to prevent abuse
7. **Sanitize user inputs** to prevent SQL injection
8. **Use prepared statements** for all database queries

## Testing the Connection

1. Start your backend server: `node server.js`
2. Start your frontend: `npm run dev`
3. Test an API endpoint: `curl http://localhost:3001/api/artists`
4. Check the browser console for any API errors

## Deployment

### Backend Deployment Options:
- **Vercel** (with serverless functions)
- **Railway** (easy Node.js hosting)
- **Heroku**
- **DigitalOcean App Platform**
- **AWS Lambda + API Gateway**

### Frontend Deployment:
- Deploy as usual (Vercel, Netlify, etc.)
- Update `VITE_API_URL` to your production backend URL

## Need Help?

The frontend code is already set up with the API structure. You just need to:
1. Create the backend server
2. Set up the Neon database tables
3. Implement the API endpoints
4. Configure environment variables
5. Deploy both frontend and backend

All the frontend components (`ArtistDashboard`, `UserDashboard`, `ChatInterface`, `ArtistSearch`, etc.) are ready and will automatically work once you connect them to your backend API.
