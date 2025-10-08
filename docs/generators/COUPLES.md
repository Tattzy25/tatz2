# Couples Generator

## Overview
The Couples Generator creates matching or complementary tattoo designs for partners, friends, siblings, or any meaningful relationship. It uses an upload-based interface where users can upload 1-4 photos (of themselves, their partner, shared memories, etc.) and describe their relationship for AI to create coordinated tattoo designs.

## Component Information

### File Location
`/components/generator/CouplesUploadCard.tsx`

### Component Type
**Upload-Based Interface** with text description

### Upload Required
**Yes** - 1 to 4 images (photos of people, places, objects related to the relationship)

## How It Works

### User Flow
1. User selects "Couples" from the 10 generator type cards
2. Upload interface appears with drag-and-drop zone
3. User uploads 1-4 photos (selfies, shared memories, meaningful locations)
4. Thumbnails appear in a grid with hover-to-delete functionality
5. User writes description of their relationship/what they want the tattoos to represent
6. User clicks "Generate Design" to create matching/complementary tattoo pairs
7. AI analyzes photos and description to suggest coordinated designs

### Routing
- **Trigger**: `selectedType === 'couples'`
- **State**: Managed locally within component
- **Parent State**: None required

## Component Structure

### Dependencies
```typescript
import { useState } from 'react';
import { Heart, Upload, X } from 'lucide-react';
import { Card, CardContent, CardDescription, CardHeader, CardTitle } from '../ui/card';
import { Button } from '../ui/button';
import { Textarea } from '../ui/textarea';
import { Badge } from '../ui/badge';
import { Label } from '../ui/label';
import { AskTaTTTyButton } from './AskTaTTTyButton';
```

### State Management
```typescript
const [relationshipDescription, setRelationshipDescription] = useState('');
const [uploadedFiles, setUploadedFiles] = useState<Array<{
  id: string;
  url: string;
  name: string;
}>>([]);
```

### Key Features

#### 1. **Image Upload Zone**
- **Component**: Hidden `<input type="file">` with custom label
- **Accept**: `image/*` (PNG, JPG, JPEG, WebP)
- **Multiple**: Yes (max 4 images)
- **Max File Size**: 10MB per image
- **Disabled**: When 4 images already uploaded
- **Styling**:
  ```tsx
  <div className="border-2 border-dashed border-accent/30 rounded-2xl p-6 text-center hover:border-accent/50 transition-colors">
    <Upload className="mx-auto mb-2 text-accent" size={32} />
    <p className="text-sm mb-1">
      {uploadedFiles.length >= 4 
        ? 'Maximum 4 images reached'
        : 'Click to upload photos'
      }
    </p>
    <p className="text-xs text-muted-foreground">
      PNG, JPG up to 10MB ({uploadedFiles.length}/4)
    </p>
  </div>
  ```

#### 2. **Thumbnail Grid**
- **Layout**: `grid grid-cols-2 md:grid-cols-4 gap-3`
- **Aspect Ratio**: Square (`aspect-square`)
- **Styling**: Rounded corners, teal border
- **Hover Effect**: Delete button appears on hover
- **Delete Button**:
  ```tsx
  <button
    onClick={() => removeFile(file.id)}
    className="absolute top-2 right-2 bg-destructive/90 hover:bg-destructive text-white rounded-full p-1 opacity-0 group-hover:opacity-100 transition-opacity"
  >
    <X size={14} />
  </button>
  ```

#### 3. **Relationship Description**
- **Component**: `<Textarea>`
- **Min Height**: `min-h-[120px]`
- **Placeholder**: 
  ```
  Describe your relationship and what you want the tattoos to represent... 
  Tell me about how you met, shared interests, inside jokes, meaningful moments, 
  or the bond you share. Do you want matching designs or complementary pieces?
  ```
- **Expandable**: Grows with content
- **Styling**:
  ```css
  background: 'rgba(255, 255, 255, 0.05)'
  backdropFilter: 'blur(8px)'
  border-radius: '2xl'
  ```

#### 4. **Example Concepts**
- **Location**: Below description textarea
- **Format**: Clickable button pills
- **Examples**:
  - "Matching minimalist hearts"
  - "Sun and moon pair"
  - "Lock and key design"
  - "Puzzle pieces"
- **Action**: Fills description field with example

#### 5. **Ask TaTTTy Button**
- **Component**: `<AskTaTTTyButton context="couples" />`
- **Position**: Top-right of card header
- **Dropdown Options** (context-aware):
  - "Popular couples tattoo ideas"
  - "Matching vs complementary designs"
  - "Placement suggestions for pairs"
  - "How to personalize matching tattoos"

## Design System

### Card Styling
```tsx
<Card 
  className="relative overflow-hidden border-2 border-accent/20"
  style={{
    backdropFilter: 'blur(12px)',
    WebkitBackdropFilter: 'blur(12px)',
    background: 'linear-gradient(90deg, hsla(0, 0%, 100%, 0.2), hsla(0, 0%, 100%, 0.05))',
    borderRadius: '70px'
  }}
>
```

### Header Section
```tsx
<CardHeader className="p-4 md:p-6">
  <div className="flex items-start justify-between">
    <div className="flex-1">
      <CardTitle className="flex items-center gap-2 text-lg md:text-xl font-[Orbitron]">
        <Heart className="text-accent" size={20} />
        Couples Tattoo Generator
      </CardTitle>
      <CardDescription className="mt-2 text-sm">
        Create matching or complementary tattoo designs for you and your partner
      </CardDescription>
      <div className="flex flex-wrap gap-2 mt-3">
        <Badge variant="outline" className="text-xs">Matching Designs</Badge>
        <Badge variant="outline" className="text-xs">Complementary</Badge>
        <Badge variant="outline" className="text-xs">Relationship Art</Badge>
      </div>
    </div>
    <AskTaTTTyButton context="couples" placeholder="Couples ideas..." />
  </div>
</CardHeader>
```

### Content Padding
- Mobile: `p-4`
- Desktop: `md:p-6`
- Spacing between sections: `space-y-4`

## Functionality

### File Upload Handler
```typescript
const handleFileUpload = (e: React.ChangeEvent<HTMLInputElement>) => {
  const files = e.target.files;
  if (!files) return;

  Array.from(files).forEach((file) => {
    // Validate file size
    if (file.size > 10 * 1024 * 1024) {
      toast.error('File size must be under 10MB');
      return;
    }

    // Validate file type
    if (!file.type.startsWith('image/')) {
      toast.error('Only image files are allowed');
      return;
    }

    const reader = new FileReader();
    reader.onload = (event) => {
      const newFile = {
        id: Math.random().toString(36).substr(2, 9),
        url: event.target?.result as string,
        name: file.name,
      };
      setUploadedFiles((prev) => [...prev, newFile]);
    };
    reader.readAsDataURL(file);
  });

  // Reset input to allow re-uploading same file
  e.target.value = '';
};
```

### Remove File Handler
```typescript
const removeFile = (id: string) => {
  setUploadedFiles((prev) => prev.filter((file) => file.id !== id));
};
```

### Example Concept Selection
```typescript
const exampleConcepts = [
  "Matching minimalist hearts",
  "Sun and moon pair",
  "Lock and key design",
  "Puzzle pieces"
];

{exampleConcepts.map((concept) => (
  <Button
    key={concept}
    variant="outline"
    size="sm"
    className="text-xs rounded-full"
    onClick={() => setRelationshipDescription(concept)}
  >
    {concept}
  </Button>
))}
```

## Integration with GeneratorPage

### Conditional Rendering
Located in `/components/GeneratorPage.tsx` line ~293:
```tsx
{selectedType === 'couples' && (
  <CouplesUploadCard />
)}
```

### Parent Context
- **No props required** - fully self-contained
- **State isolation** - manages its own uploads and description
- **Output integration** - main "Generate" button triggers parent handler

## Mobile Responsiveness

### Thumbnail Grid
- **Mobile**: `grid-cols-2` (2 images per row)
- **Desktop**: `md:grid-cols-4` (4 images per row)

### Upload Zone
- **Mobile**: Smaller padding `p-4`
- **Desktop**: Larger padding `p-6`
- **Icon**: Responsive sizing

### Touch Optimization
- Larger delete buttons for touch screens
- Tap to upload on mobile
- Drag-and-drop disabled on mobile (uses native picker)

## Use Cases

### Primary Use Cases
1. **Romantic Partners**: Matching designs for dating, engaged, or married couples
2. **Best Friends**: Friendship tattoos celebrating bond
3. **Siblings**: Brother/sister matching or complementary designs
4. **Parent-Child**: Mother/daughter, father/son coordinated tattoos
5. **Found Family**: Close friends who are "chosen family"

### Popular Couples Tattoo Concepts

#### Matching Designs (Identical)
- Matching hearts, stars, symbols
- Same quote or phrase
- Identical minimalist line art
- Same flower or animal

#### Complementary Designs (Two halves)
- Sun and moon
- King and queen crowns
- Lock and key
- Puzzle pieces that fit together
- Yin and yang
- Salt and pepper shakers
- Peanut butter and jelly

#### Coordinated Designs (Similar theme, different execution)
- Same flower, different colors
- Same animal, different poses
- Same quote, different fonts
- Same style, different subjects

### Example Descriptions

#### Example 1: Anniversary Tattoo
```
My wife and I are celebrating 10 years together. We met at a concert - 
our favorite band is The National. We want matching tattoos that incorporate 
music notes, maybe in a minimalist line art style. Our wedding was in autumn, 
so maybe autumn leaves intertwined with the notes? Something elegant and timeless 
that represents both our love of music and our relationship. We're thinking 
wrist or forearm placement.
```

#### Example 2: Best Friends
```
My best friend and I have been inseparable since high school - 15 years now. 
We call each other "sun" and "moon" because I'm a morning person and she's a 
night owl. We want complementary tattoos: I'll get a minimalist sun, she'll get 
a minimalist moon. Same style, same size, but designs that represent our 
different energies while showing we're two halves of a whole. Maybe fine line 
style behind the ear or on inner wrist.
```

#### Example 3: Sibling Tattoo
```
My brother and I grew up exploring the woods behind our childhood home. We'd 
build forts, catch fireflies, climb trees. Now we live in different states but 
want tattoos to remember those times. Maybe matching tree designs - could be 
the specific oak tree we used to climb? Or fireflies in jars? Something that 
captures the magic of childhood adventure. We both want something on our 
forearms that we can see and remember each other.
```

## Best Practices

### For Users
- **Upload clear photos**: Good lighting, in-focus images work best
- **Show meaningful moments**: Locations, shared activities, pets
- **Explain your bond**: What makes your relationship special?
- **Specify matching vs complementary**: Identical or two-part design?
- **Consider placement**: Will you show them side-by-side?

### For Developers
- **Implement face detection**: Suggest portrait-style tattoos when faces detected
- **Image analysis**: Extract colors, themes, objects from photos
- **Pairing logic**: Generate true "pairs" - two complementary designs
- **Size validation**: Compress large images client-side
- **Preview both designs**: Show Partner A and Partner B versions

## Admin Panel Configuration

### Editable Fields
- **Title**: "Couples Tattoo Generator"
- **Description**: "Create matching or complementary tattoo designs..."
- **Placeholder**: Relationship description example
- **Button Text**: "Generate Couple Designs"
- **AI Assist**: Toggle on/off
- **Max Images**: 1-4 (configurable)
- **Custom Instructions**: Backend AI instructions for pairing logic

### Default Settings
```typescript
{
  id: 'couples',
  enabled: true,
  title: 'Couples Tattoo Generator',
  description: 'Create matching or complementary tattoo designs for you and your partner',
  placeholder: 'Describe your relationship and what you want the tattoos to represent...',
  buttonText: 'Generate Couple Designs',
  aiAssistEnabled: true,
  maxImages: 4,
  customInstructions: 'Generate two complementary tattoo designs that work together. Consider: matching vs complementary styles, placement symmetry, size coordination, and visual harmony when placed side-by-side.'
}
```

## Technical Notes

### Performance
- **Image compression**: Use canvas API to resize large uploads
- **Lazy loading**: Only load thumbnails when visible
- **Memory management**: Clear FileReader after use

### Accessibility
- **Alt text**: Add descriptive alt text to uploaded images
- **Keyboard navigation**: Tab through upload zone and delete buttons
- **Screen reader**: Announce upload success and file count

### Security
- **File validation**: Check file type and size server-side too
- **Malicious files**: Scan uploads for malware
- **Private photos**: Ensure photos are not stored without consent

### Future Enhancements
- **Side-by-side preview**: Show Partner A and Partner B designs next to each other
- **Placement simulator**: AR preview on both people
- **Timeline tattoos**: Multiple designs telling relationship story over time
- **Group tattoos**: Extend to 3+ people (friend groups, families)
- **Anniversary updates**: Add elements to existing couples tattoo over years
- **Shared gallery**: Opt-in gallery of couples tattoos for inspiration