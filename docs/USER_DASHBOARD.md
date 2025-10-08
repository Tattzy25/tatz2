# User Dashboard

## Overview

The User Dashboard is a personalized interface for logged-in users to manage their tattoo designs, view orders, and access quick actions. It's distinct from the Admin Panel and provides a simplified, user-friendly experience.

## Features

### 1. **Dashboard Navigation**
- Sticky header with quick links to Home, Community, Shop, and Settings
- TaTTTy branding maintained throughout
- Easy navigation back to the main site

### 2. **User Profile Section**
- Avatar display with fallback initials
- User name and email
- Plan badge (Basic, Pro, Enterprise)
- Member since date

### 3. **Stats Overview**
Four key metrics displayed in cards:
- **Designs Created**: Total number of AI-generated designs
- **Favorites**: Saved community designs
- **Orders**: Total shop purchases
- **Credits**: Remaining AI generation credits

### 4. **Tabbed Content**

#### My Designs Tab
- Grid or List view toggle
- Search functionality
- Filter options
- Each design card shows:
  - Design preview
  - Title and category
  - Creation date
  - Likes count
  - Quick actions: View, Download, Share, Delete
- Hover effects reveal additional actions

#### Favorites Tab
- Displays designs saved from the community
- Empty state prompts users to explore the community
- Quick link to Community page

#### Orders Tab
- Complete order history
- Order details:
  - Order ID
  - Product name
  - Order date
  - Status (Delivered, Shipped, Processing)
  - Total amount
- View Details button for each order
- Quick link to Shop

### 5. **Quick Actions Section**
Three prominent cards at the bottom:
- **Generate New Design**: Navigate to AI generator
- **Browse Community**: Explore community designs
- **Visit Shop**: Browse products and merchandise

## Design System

### Colors
- Background: `#0C0C0D` (dark)
- Accent: `#57f1d6` (teal)
- Cards use the existing FrostCard component with frosted glass effect

### Components Used
- FrostCard for consistent styling
- Shadcn UI components (Avatar, Badge, Tabs, etc.)
- Lucide React icons throughout
- Consistent with the TaTTTy brand aesthetic

## Navigation

### Accessing the Dashboard
- Click "My Dashboard" in the header (when logged in)
- Direct URL: `/dashboard`
- From any CTA requiring authentication

### Exiting the Dashboard
- Click "Home" in the dashboard navigation
- Click the TaTTTy logo
- Use any navigation link (Community, Shop, Settings)

## User States

### Logged In (Current Demo)
- Header shows "My Dashboard" button
- Full dashboard access
- All features enabled

### Logged Out
- Header shows "Log In" button
- Dashboard redirects to login
- Protected route

## Future Enhancements

### Planned Features
1. **Real-time Sync**: Live updates when designs are created
2. **Sharing**: Social media integration
3. **Collections**: Organize designs into folders
4. **Collaboration**: Share designs with tattoo artists
5. **Export Options**: Multiple file formats
6. **Design History**: Version tracking
7. **Credits Management**: Purchase additional credits
8. **Notifications**: Activity feed

### Integration Points
1. **Supabase**: User authentication and data persistence
2. **Storage**: Design image hosting
3. **Analytics**: Usage tracking
4. **Payment**: Credit purchases and shop integration

## Technical Details

### Component Location
- `/pages/UserDashboard.tsx`

### Dependencies
- React hooks (useState)
- Shadcn UI components
- Lucide React icons
- FrostCard component
- ImageWithFallback component

### Props
```typescript
interface UserDashboardProps {
  onNavigate: (page: string) => void;
}
```

### Mock Data
Currently uses mock data for demonstration:
- `mockUser`: User profile information
- `mockDesigns`: Sample tattoo designs
- `mockOrders`: Sample shop orders

### State Management
- `activeTab`: Controls tab selection (designs/favorites/orders)
- `viewMode`: Toggles between grid and list view

## Responsive Design

### Desktop (≥768px)
- Full grid layout (3 columns for designs)
- Horizontal stats row
- All features visible

### Tablet (768px-1024px)
- 2-column grid
- Adjusted spacing

### Mobile (<768px)
- Single column layout
- Stacked navigation
- Touch-optimized buttons
- Collapsible sections

## Accessibility

- Semantic HTML structure
- Keyboard navigation support
- ARIA labels on interactive elements
- Focus states on all buttons
- Color contrast compliance

## Related Documentation
- [Admin Panel Architecture](./ADMIN_ARCHITECTURE.md)
- [Hero Background Management](./HERO_BACKGROUND.md)