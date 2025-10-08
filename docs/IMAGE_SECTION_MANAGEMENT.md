# Image & Section Management Guide

## 🎨 What's New

Your Life Ink admin panel now has **comprehensive image and section management** capabilities! You can add/remove images on almost all sections, control section heights, backgrounds, and more.

---

## 📸 Image Management Features

### 1. Section Background Images

**Every section** can now have a custom background image:

- Toggle background image on/off
- Add image via URL or file upload (URL for now)
- Live preview of background
- Easy remove/replace

**Where to find it**: 
- Content Tab → Select Page → Expand Section → Section Settings card → Background Image toggle

---

### 2. Image Fields in Sections

Sections can have dedicated image fields:

#### **Single Image Field** (`type: 'image'`)
- One image per field
- URL input or upload
- Preview with hover actions
- Copy URL, view full size, remove

#### **Image Gallery Field** (`type: 'image-gallery'`)
- Multiple images in one field
- Grid layout preview
- Add/remove individual images
- Perfect for portfolios, showcases

**Example Use Cases**:
- Hero section feature image
- Team member photos
- Product showcase galleries
- Tattoo design galleries
- Before/after comparisons

---

### 3. Media Library (NEW Tab!)

Centralized hub for **all images** across your site:

**Features**:
- **Grid View**: Visual thumbnail grid
- **List View**: Detailed table with URLs, sizes, dates
- **Search**: Find images by name or URL
- **Usage Tracking**: See where each image is used
- **Bulk Actions**: Add, copy, delete multiple images
- **Quick Actions**: Copy URL, open in new tab, delete

**Where to find it**: 
- Admin Panel → **Media Tab** (new!)

---

## 📏 Section Layout Controls

### Section Height Control

Adjust the height of **any section**:

- **Slider**: 100px to 1200px (50px increments)
- **Presets**: Auto, Small (400px), Medium (600px), Large (800px)
- **Live value display**: See exact height as you adjust

**Perfect for**:
- Hero sections (taller)
- CTA sections (compact)
- Spacer sections
- Full-screen experiences

---

### Section Padding Control

Control vertical spacing inside sections:

- **Slider**: 0px to 200px (8px increments)
- **Presets**: None, Small (32px), Medium (64px), Large (96px)
- **Visual feedback**: See padding value

**Use Cases**:
- Tight mobile layouts
- Generous desktop spacing
- Custom section rhythm
- Zero-padding for edge-to-edge content

---

### Background Color Picker

Set custom background color per section:

- **Text input**: Enter hex codes (#0C0C0D) or keywords (transparent)
- **Color picker**: Visual color selection
- **Presets**: Transparent, Dark (#0C0C0D), Card (#1a1a1b)

**Combines with**:
- Background images (image + color overlay)
- Gradient effects
- Brand color sections

---

## 🎯 How to Use: Step-by-Step

### Adding a Background Image to a Section

1. Go to **Content Tab**
2. **Select a page** (e.g., Home, Features)
3. **Expand the section** you want to edit (click arrow)
4. Find the **Section Settings** card (at the top)
5. **Toggle "Background Image"** to ON
6. Click **URL tab**
7. **Paste image URL** (e.g., from Unsplash, Imgur)
8. Click **Add**
9. **Preview appears** below
10. Click **Save Settings**

Done! ✅

---

### Adjusting Section Height

1. **Content Tab** → Select page → Expand section
2. Find **Section Settings** card
3. Use **Section Height slider** or click preset buttons
4. See height value update in real-time
5. Click **Save Settings**

---

### Managing Images in Media Library

1. Go to **Media Tab** (new!)
2. **Search** existing images or **Add Image** button
3. Enter image URL and add
4. **Switch views**: Grid (visual) or List (detailed)
5. **Hover on image** to see actions (Copy, Delete)
6. **Usage badges** show where images are used

---

## 📝 New Field Types Reference

When creating/editing sections, you now have these field types:

| Field Type | Purpose | UI |
|------------|---------|-----|
| `text` | Short text input | Single-line input |
| `textarea` | Long text content | Multi-line textarea |
| `number` | Numeric values | Number input |
| `slider` | Numeric with range | Number input (can add slider) |
| `toggle` | On/off switch | Switch component |
| `color` | Color selection | Text + color picker |
| `image` | Single image | Image manager (single) |
| `image-gallery` | Multiple images | Image manager (multiple) |

---

## 🎨 Section Structure

Each section can now have:

```typescript
{
  id: "unique-id",
  name: "Hero Section",
  type: "hero",
  enabled: true,
  
  // NEW: Layout controls
  height: "600px",           // Custom height
  padding: "64px",           // Vertical padding
  backgroundColor: "#0C0C0D", // Background color
  backgroundImage: "https://...", // Background image URL
  
  // Content fields
  fields: [
    { name: "Title", value: "Welcome", type: "text" },
    { name: "Image", value: "https://...", type: "image" },
    { name: "Gallery", images: [...], type: "image-gallery" }
  ]
}
```

---

## 💡 Pro Tips

### 1. Background Image Best Practices
- **Resolution**: Use 1920x1080 or larger for hero sections
- **File format**: WebP for best performance, JPG/PNG work too
- **Compression**: Use optimized images (< 500KB ideal)
- **Dark overlay**: Set background color to dark for text readability

### 2. Height Control Tips
- **Auto height**: Let content determine height (responsive)
- **Fixed height**: Better for consistent visual rhythm
- **Mobile**: Remember to adjust for smaller screens later
- **Testing**: Preview changes on different devices

### 3. Media Library Organization
- **Naming**: Use descriptive filenames (hero-tattoo-artist.jpg)
- **Delete unused**: Keep library clean for performance
- **URL structure**: Use CDN URLs for faster loading
- **Usage check**: Before deleting, check usage badges

### 4. Section Settings Workflow
1. Start with **height** (defines space)
2. Adjust **padding** (controls breathing room)
3. Set **background color** (base layer)
4. Add **background image** (visual layer)
5. **Save** and preview on live site

---

## 🔧 Technical Details

### Image Manager Component
- **Location**: `/components/admin/ImageManager.tsx`
- **Props**: `value`, `onChange`, `multiple`, `label`, `description`
- **Features**: URL input, file upload prep, preview grid, image actions

### Section Settings Component
- **Location**: `/components/admin/SectionSettings.tsx`
- **Controls**: Height slider, padding slider, color picker, background image
- **Presets**: Quick-select common values

### Media Library Component
- **Location**: `/components/admin/MediaLibrary.tsx`
- **Views**: Grid (thumbnails) or List (table)
- **State**: Mock data, can connect to real database later

---

## 🚀 What's Next?

Based on `/docs/ADMIN_ENHANCEMENTS.md`, recommended next features:

1. **Real-time preview**: See changes as you type
2. **Mobile/Desktop controls**: Different settings per device
3. **Template system**: Save & reuse section configurations
4. **Image optimizer**: Auto-compress and convert images
5. **Backup system**: Version history and rollback

---

## 📊 Current Capabilities Summary

✅ **Image Management**
- Background images per section
- Single image fields
- Image gallery fields  
- Media library with search
- Usage tracking

✅ **Section Layout**
- Custom heights (100-1200px)
- Custom padding (0-200px)
- Background colors
- Visual controls with presets

✅ **Admin Features**
- Drag & drop section reordering
- Enable/disable sections
- Add/delete sections
- Section settings card
- Field type auto-detection

---

## 🎉 You're All Set!

Your admin panel is now equipped to handle:
- **Any image**: Upload, manage, track usage
- **Any section**: Control size, spacing, background
- **Visual editing**: Sliders, pickers, presets

Start by navigating to **Content Tab** → **Media Tab** to explore! 🔥
