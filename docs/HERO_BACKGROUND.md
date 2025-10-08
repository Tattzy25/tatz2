# Hero Background Management

## Overview
The TaTTTy homepage hero section now features a dynamic background image that can be fully managed through the Admin Panel.

## Current Background
- **Image**: AI Tattoo Artist working on a client
- **URL**: https://i.imgur.com/h52NyHI.png
- **Recommended Size**: 1920x1080px or larger
- **Format**: JPG, PNG, or WebP

## Features

### Visual Design
- **Full-screen background** covering the entire hero section
- **Dual gradient overlays** for text readability:
  - Vertical gradient: `from-background/80 via-background/60 to-background/90`
  - Horizontal gradient: `from-background/70 via-transparent to-background/70`
- **Teal accent glow** with radial gradient overlay
- **Responsive** - automatically scales on all devices

### Admin Panel Controls

Located in: **Admin Panel → Content → Home Page**

#### 1. Hero Section Fields
When you expand the "Hero Section" in the page sections list, you'll find:
- **Background Image URL** - Direct link to the background image
- **Show Background Image** - Toggle to enable/disable the background
- **Background Overlay Opacity** - Control darkness (0-100%)
- All standard hero content (title, description, CTAs, etc.)

#### 2. Dedicated Hero Background Card
A special management card appears when editing the Home page:
- **Live Preview** - See the current background image
- **Quick Upload** - Change the image URL
- **Overlay Controls** - Adjust darkness for text readability
- **Quick Actions**:
  - Preview Live
  - Remove Background
  - Upload New

## How to Update the Background

### Method 1: Using the Dedicated Card (Recommended)
1. Go to Admin Panel
2. Click "Content" tab
3. Select "Home" page
4. Scroll to "Hero Background Image" card
5. Update the URL in the input field
6. Adjust overlay opacity if needed
7. Click "Save Hero Background Settings"

### Method 2: Using Page Sections
1. Go to Admin Panel
2. Click "Content" tab
3. Select "Home" page
4. Find "Hero Section" in the sections list
5. Click to expand
6. Update "Background Image URL" field
7. Toggle "Show Background Image" on/off
8. Adjust "Background Overlay Opacity" (0-100)
9. Click "Save Section"

## Image Requirements

### Optimal Specifications
- **Minimum Width**: 1920px
- **Minimum Height**: 1080px
- **Aspect Ratio**: 16:9 or wider
- **File Format**: JPG (recommended), PNG, WebP
- **File Size**: Under 2MB for best performance
- **Subject**: Should have good contrast for text overlay

### Composition Guidelines
- **Subject Placement**: Consider text will be centered
- **Color Balance**: Darker images work best with current overlay
- **Focus Area**: Keep important subjects in center or right side
- **Avoid**: Busy patterns that compete with text

## Technical Implementation

### Homepage Component
```tsx
// Background image import
import heroBackground from 'figma:asset/f1e905eeec2209fc44a6e8116683d1e15b57433e.png';

// Usage in JSX
<img 
  src={heroBackground} 
  alt="AI Tattoo Artist Background" 
  className="w-full h-full object-cover"
/>
```

### Overlay System
Three-layer overlay for optimal text readability:
1. Image layer (base)
2. Dark gradient overlays (80%/60%/90% and 70%/transparent/70%)
3. Teal accent glow (8% opacity radial gradient)

## Admin Data Structure

```typescript
{
  id: 'hero',
  name: 'Hero Section',
  type: 'hero',
  enabled: true,
  fields: [
    { 
      name: 'Background Image URL', 
      value: 'https://i.imgur.com/h52NyHI.png', 
      type: 'text' 
    },
    { 
      name: 'Show Background Image', 
      value: 'true', 
      type: 'toggle' 
    },
    { 
      name: 'Background Overlay Opacity', 
      value: '70', 
      type: 'number' 
    },
    // ... other hero fields
  ]
}
```

## Customization Options

### Future Enhancements
- [ ] Upload images directly (not just URLs)
- [ ] Image cropping/positioning tool
- [ ] Multiple background options with A/B testing
- [ ] Video background support
- [ ] Parallax scroll effects
- [ ] Ken Burns animation
- [ ] Mobile-specific background images
- [ ] Dark/light mode specific backgrounds

### Advanced Styling
To customize overlays, edit `/components/HomePage.tsx`:

```tsx
{/* Adjust these classes for different effects */}
<div className="absolute inset-0 bg-gradient-to-b from-background/80 via-background/60 to-background/90"></div>
<div className="absolute inset-0 bg-gradient-to-r from-background/70 via-transparent to-background/70"></div>
```

## Best Practices

1. **Always test on mobile** - Background should work on all screen sizes
2. **Keep text readable** - Use overlay opacity to ensure contrast
3. **Optimize images** - Compress before uploading for faster load times
4. **Use CDN** - Host images on Imgur, Cloudinary, or similar
5. **Have a fallback** - System works fine without background if needed

## Troubleshooting

### Image Not Showing
- Check URL is accessible (try opening in new tab)
- Verify "Show Background Image" toggle is ON
- Clear browser cache

### Text Hard to Read
- Increase "Background Overlay Opacity" value
- Choose darker background images
- Adjust gradient overlays in code

### Slow Loading
- Compress image file size
- Use WebP format instead of PNG
- Consider lazy loading for below-fold content

## Related Files
- `/components/HomePage.tsx` - Hero section component
- `/utils/adminData.ts` - Hero section field definitions
- `/pages/AdminPage.tsx` - Admin panel management UI
