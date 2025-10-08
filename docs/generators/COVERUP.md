# Cover-Up Generator

## Overview
The Cover-Up Generator helps users transform or hide existing tattoos they no longer want visible. It uses an upload-based interface where users upload photos of their current tattoo(s) and describe what they want to cover it with, allowing AI to design strategic cover-up tattoos that hide the old ink while creating something new and beautiful.

## Component Information

### File Location
`/components/generator/CoverupUploadCard.tsx`

### Component Type
**Upload-Based Interface** with text description

### Upload Required
**Yes** - 1 to 4 images (photos of existing tattoo from multiple angles)

## How It Works

### User Flow
1. User selects "Cover-Up" from the 10 generator type cards
2. Upload interface appears with drag-and-drop zone
3. User uploads 1-4 photos of existing tattoo (different angles, lighting)
4. Thumbnails appear in a grid with hover-to-delete functionality
5. User describes what they want to cover the old tattoo with
6. AI analyzes the existing tattoo (size, colors, darkness) and suggests strategic cover-up designs
7. User clicks "Generate Design" to create cover-up tattoo that effectively hides old ink

### Routing
- **Trigger**: `selectedType === 'coverup'`
- **State**: Managed locally within component
- **Parent State**: None required

## Component Structure

### Dependencies
```typescript
import { useState } from 'react';
import { RefreshCw, Upload, X } from 'lucide-react';
import { Card, CardContent, CardDescription, CardHeader, CardTitle } from '../ui/card';
import { Button } from '../ui/button';
import { Textarea } from '../ui/textarea';
import { Badge } from '../ui/badge';
import { Label } from '../ui/label';
import { AskTaTTTyButton } from './AskTaTTTyButton';
```

### State Management
```typescript
const [coverupDescription, setCoverupDescription] = useState('');
const [uploadedFiles, setUploadedFiles] = useState<Array<{
  id: string;
  url: string;
  name: string;
}>>([]);
```

### Key Features

#### 1. **Tattoo Upload Zone**
- **Component**: Hidden `<input type="file">` with custom label
- **Accept**: `image/*` (PNG, JPG, JPEG, WebP)
- **Multiple**: Yes (max 4 images - recommended for different angles)
- **Max File Size**: 10MB per image
- **Disabled**: When 4 images already uploaded
- **Cover-Up Specific Text**:
  ```tsx
  <p className="text-sm mb-1">
    {uploadedFiles.length >= 4 
      ? 'Maximum 4 images reached'
      : 'Click to upload photos of your existing tattoo'
    }
  </p>
  <p className="text-xs text-muted-foreground">
    PNG, JPG up to 10MB • Multiple angles recommended ({uploadedFiles.length}/4)
  </p>
  ```

#### 2. **Thumbnail Grid**
- **Layout**: `grid grid-cols-2 md:grid-cols-4 gap-3`
- **Aspect Ratio**: Square (`aspect-square`)
- **Styling**: Rounded corners, teal border, shows existing tattoo photos
- **Hover Effect**: Delete button appears on hover
- **Delete Button**: Red X icon in top-right corner

#### 3. **Cover-Up Description**
- **Component**: `<Textarea>`
- **Min Height**: `min-h-[120px]`
- **Cover-Up Specific Placeholder**: 
  ```
  Describe what you want to cover the tattoo with... What new design would 
  you like? Consider the size, colors, and darkness of your existing tattoo. 
  Darker, larger designs work best for cover-ups. Tell me your vision for 
  transforming this old ink into something new.
  ```
- **Expandable**: Grows with content
- **Styling**:
  ```css
  background: 'rgba(255, 255, 255, 0.05)'
  backdropFilter: 'blur(8px)'
  border-radius: '2xl'
  ```

#### 4. **Cover-Up Strategy Examples**
- **Location**: Below description textarea
- **Format**: Clickable button pills
- **Cover-Up Specific Examples**:
  - "Bold floral cover-up"
  - "Blackwork transformation"
  - "Japanese wave cover"
  - "Dark mandala design"
- **Action**: Fills description field with example
- **Strategy Focus**: Examples emphasize darker, larger designs that work for cover-ups

#### 5. **Ask TaTTTy Button**
- **Component**: `<AskTaTTTyButton context="coverup" />`
- **Position**: Top-right of card header
- **Dropdown Options** (context-aware):
  - "What makes a good cover-up?"
  - "Assess my tattoo's cover-up difficulty"
  - "Suggest cover-up designs"
  - "Dark vs light cover-up strategies"

#### 6. **Cover-Up Tips Section**
- **Location**: Below examples
- **Content**: Helper text explaining cover-up principles
- **Example**:
  ```tsx
  <p className="text-xs text-muted-foreground">
    💡 Cover-up tip: Darker designs with bold elements work best. 
    Consider designs 1.5-2x larger than the original tattoo.
  </p>
  ```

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
        <RefreshCw className="text-accent" size={20} />
        Cover-Up Generator
      </CardTitle>
      <CardDescription className="mt-2 text-sm">
        Transform old tattoos into beautiful new designs with strategic cover-ups
      </CardDescription>
      <div className="flex flex-wrap gap-2 mt-3">
        <Badge variant="outline" className="text-xs">Tattoo Transformation</Badge>
        <Badge variant="outline" className="text-xs">Strategic Design</Badge>
        <Badge variant="outline" className="text-xs">Second Chances</Badge>
      </div>
    </div>
    <AskTaTTTyButton context="coverup" placeholder="Cover-up help..." />
  </div>
</CardHeader>
```

### Content Padding
- Mobile: `p-4`
- Desktop: `md:p-6`
- Spacing between sections: `space-y-4`

## Functionality

### File Upload Handler (Same as Couples)
```typescript
const handleFileUpload = (e: React.ChangeEvent<HTMLInputElement>) => {
  const files = e.target.files;
  if (!files) return;

  Array.from(files).forEach((file) => {
    if (file.size > 10 * 1024 * 1024) {
      toast.error('File size must be under 10MB');
      return;
    }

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

  e.target.value = '';
};
```

### Remove File Handler
```typescript
const removeFile = (id: string) => {
  setUploadedFiles((prev) => prev.filter((file) => file.id !== id));
};
```

### Cover-Up Specific Example Selection
```typescript
const coverupExamples = [
  "Bold floral cover-up",
  "Blackwork transformation",
  "Japanese wave cover",
  "Dark mandala design"
];

{coverupExamples.map((example) => (
  <Button
    key={example}
    variant="outline"
    size="sm"
    className="text-xs rounded-full"
    onClick={() => setCoverupDescription(example)}
  >
    {example}
  </Button>
))}
```

## Integration with GeneratorPage

### Conditional Rendering
Located in `/components/GeneratorPage.tsx` line ~299:
```tsx
{selectedType === 'coverup' && (
  <CoverupUploadCard />
)}
```

### Parent Context
- **No props required** - fully self-contained
- **State isolation** - manages its own uploads and description
- **Output integration** - main "Generate" button triggers parent handler with cover-up context

## Mobile Responsiveness

### Thumbnail Grid
- **Mobile**: `grid-cols-2` (2 images per row)
- **Desktop**: `md:grid-cols-4` (4 images per row)

### Upload Zone
- **Mobile**: Smaller padding, larger touch targets
- **Desktop**: More spacious layout

### Touch Optimization
- Larger delete buttons for touch screens
- Clear photo capture option on mobile
- Pinch-to-zoom on thumbnails (optional enhancement)

## Cover-Up Principles & Strategies

### What Makes a Good Cover-Up?

#### 1. **Size Matters**
- New design should be **1.5-2x larger** than original
- Extends beyond old tattoo boundaries
- Provides "coverage buffer zone"

#### 2. **Darkness Strategy**
- **Dark inks cover light inks**: Black > Color > Light colors
- **Saturation**: Bold, saturated colors hide faded ink
- **Shading**: Heavy shading disguises old lines

#### 3. **Style Considerations**
- **Best Styles**: Blackwork, Japanese traditional, neo-traditional, realism with dark backgrounds
- **Difficult Styles**: Minimalist, fine line, watercolor (too light/transparent)
- **Strategic Styles**: Mandalas, florals, animals with dark fur, ocean waves, forests

#### 4. **Design Elements**
- **Busy patterns**: Complex designs hide old lines better
- **Strategic placement**: Position focal points away from darkest areas of old tattoo
- **Negative space**: Use carefully - old ink may show through

### Cover-Up Difficulty Levels

#### Easy (Light, Small, Faded Tattoos)
- Small texts or symbols
- Faded black ink
- Light color tattoos
- Single-line designs

#### Medium (Average Tattoos)
- Medium-sized designs
- Moderately dark ink
- Some color but not heavily saturated
- Visible but not bold

#### Hard (Dark, Large, Bold Tattoos)
- Large pieces
- Heavy black ink or tribal
- Saturated colors
- Bold outlines
- May require laser lightening first

### Common Cover-Up Scenarios

#### 1. **Name Cover-Ups**
- **Challenge**: Often in visible areas, emotionally loaded
- **Solutions**: Floral designs, birds, decorative elements that obscure letters
- **Strategy**: Incorporate shapes of letters into new design

#### 2. **Tribal Cover-Ups**
- **Challenge**: Very dark, heavy black coverage
- **Solutions**: Japanese sleeves, blackwork, dark mandalas, realistic animals
- **Strategy**: Use tribal as shading foundation for new design

#### 3. **Color Tattoo Cover-Ups**
- **Challenge**: Faded colors create splotchy appearance
- **Solutions**: Darker colors, bold neo-traditional, heavy shading
- **Strategy**: Use complementary colors to neutralize old hues

#### 4. **Line Work Cover-Ups**
- **Challenge**: Lines may be visible through new design
- **Solutions**: Busy patterns, heavy shading, strategic line incorporation
- **Strategy**: Turn old lines into part of new design (veins, branches, etc.)

## Use Cases

### Primary Use Cases
1. **Ex-Partner Names**: Most common cover-up request
2. **Regrettable Youthful Choices**: Tattoos from teenage years
3. **Poorly Done Tattoos**: Bad line work, poor shading, or amateur work
4. **Faded Tattoos**: Old ink that's lost vibrancy
5. **Style Evolution**: Old tattoo no longer matches aesthetic
6. **Life Changes**: Tattoos from past phases of life

### Example Cover-Up Descriptions

#### Example 1: Name Cover-Up
```
I have my ex's name "Jessica" tattooed on my forearm in script font, about 4 inches 
wide. The ink is still pretty dark (got it 3 years ago). I want to completely cover 
it with something beautiful and meaningful. I'm thinking a large rose or peony flower 
with leaves and vines that flow naturally and disguise the name completely. Dark reds, 
blacks, and greens. Neo-traditional style with bold outlines and solid shading. I 
want it to look like a standalone piece, not obviously a cover-up.
```

#### Example 2: Tribal Cover-Up
```
I have a tribal armband from the early 2000s - solid black, about 3 inches tall, 
wraps around my bicep. The ink is heavy and dark. I want to transform it into 
something with actual meaning. I'm thinking a Japanese-style dragon or koi fish 
that wraps around my arm, using the tribal as part of the shading/background. 
Dark blues, blacks, maybe some red accents. I want bold traditional Japanese 
style that makes the old tribal unrecognizable.
```

#### Example 3: Poorly Done Tattoo Cover-Up
```
I have a badly done skull tattoo on my shoulder blade - wonky proportions, shaky 
lines, uneven shading. It's about 5 inches tall. The ink isn't super dark, kind 
of faded. I want to cover it with a large mandala or geometric pattern - something 
intricate with lots of detail to hide the bad work underneath. Black and grey with 
maybe some subtle dotwork. I want it to look intentional and well-executed, the 
opposite of what's there now.
```

## Best Practices

### For Users
- **Upload multiple angles**: Different lighting reveals different aspects
- **Be realistic**: Very dark tattoos need very dark cover-ups
- **Consider laser**: Some tattoos need lightening before cover-up
- **Size up**: Willing to go 1.5-2x larger than original
- **Consult artist**: AI suggestions should be reviewed by tattoo professional

### For Developers
- **Image analysis AI**: Analyze tattoo darkness, size, ink density
- **Difficulty rating**: Automatically assess cover-up difficulty (easy/medium/hard)
- **Design filtering**: Only suggest designs that realistically work for cover-ups
- **Comparison view**: Show before (old tattoo) and after (cover-up design) side-by-side
- **Laser recommendation**: Suggest laser lightening for very dark tattoos

## Admin Panel Configuration

### Editable Fields
- **Title**: "Cover-Up Generator"
- **Description**: "Transform old tattoos into beautiful new designs..."
- **Placeholder**: Cover-up description example
- **Button Text**: "Generate Cover-Up Design"
- **AI Assist**: Toggle on/off
- **Max Images**: 1-4 (configurable)
- **Custom Instructions**: Backend AI instructions for cover-up strategy

### Default Settings
```typescript
{
  id: 'coverup',
  enabled: true,
  title: 'Cover-Up Generator',
  description: 'Transform old tattoos into beautiful new designs with strategic cover-ups',
  placeholder: 'Describe what you want to cover the tattoo with...',
  buttonText: 'Generate Cover-Up Design',
  aiAssistEnabled: true,
  maxImages: 4,
  customInstructions: 'Analyze the existing tattoo for size, darkness, and ink density. Suggest cover-up designs that: 1) Are 1.5-2x larger than original, 2) Use darker ink/colors, 3) Have strategic element placement, 4) Incorporate busy patterns or heavy shading, 5) Are realistically achievable for cover-up purposes.'
}
```

## Technical Notes

### Performance
- **Image analysis**: Use computer vision to detect tattoo boundaries, darkness
- **Color analysis**: Extract dominant colors from existing tattoo
- **Comparison rendering**: Generate side-by-side before/after views

### AI Analysis Features
```typescript
interface TattooAnalysis {
  size: { width: number; height: number }; // in pixels, convert to inches
  averageDarkness: number; // 0-255 scale
  colorPalette: string[]; // dominant colors
  estimatedAge: 'fresh' | 'recent' | 'old' | 'very old'; // based on fading
  difficulty: 'easy' | 'medium' | 'hard'; // cover-up difficulty
  recommendations: string[]; // AI suggestions
}
```

### Accessibility
- **Alt text**: "Photo of existing tattoo to be covered"
- **Contrast warning**: If photo is too dark/light for analysis
- **Clear instructions**: Explain ideal photo conditions

### Security & Privacy
- **Tattoo photos are sensitive**: May reveal body parts, personal info
- **Don't store without consent**: Clear data retention policy
- **No public gallery**: Cover-up photos should remain private

### Future Enhancements
- **AR overlay**: Preview cover-up design over existing tattoo using phone camera
- **Laser integration**: Partner with laser removal clinics for pre-cover-up lightening
- **Artist matching**: Connect users with cover-up specialists
- **Progress tracking**: Upload photos over time as cover-up heals
- **3D analysis**: Use depth mapping for uneven/raised scarred tattoos
- **Difficulty calculator**: Instant cover-up difficulty assessment on upload