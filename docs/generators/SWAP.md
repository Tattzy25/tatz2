# Swap Challenge Generator

## Overview
The Swap Challenge Generator transforms existing tattoo styles or swaps elements between designs to create reimagined versions. It uses an upload-based interface where users upload reference tattoos and describe how they want to transform the style, swap elements, or aesthetically reimagine the design. Perfect for exploring "what if" scenarios with tattoo aesthetics.

## Component Information

### File Location
`/components/generator/SwapUploadCard.tsx`

### Component Type
**Upload-Based Interface** with text description

### Upload Required
**Yes** - 1 to 4 images (tattoo references to transform or swap between)

## How It Works

### User Flow
1. User selects "Swap" from the 10 generator type cards
2. Upload interface appears with drag-and-drop zone
3. User uploads 1-4 reference tattoo images (can be their own or inspiration images)
4. Thumbnails appear in a grid with hover-to-delete functionality
5. User describes the transformation (style swap, element swap, aesthetic reimagining)
6. AI analyzes the uploaded designs and transformation description
7. User clicks "Generate Design" to create style-swapped or element-swapped tattoo

### Routing
- **Trigger**: `selectedType === 'swap'`
- **State**: Managed locally within component
- **Parent State**: None required

## Component Structure

### Dependencies
```typescript
import { useState } from 'react';
import { Shuffle, Upload, X } from 'lucide-react';
import { Card, CardContent, CardDescription, CardHeader, CardTitle } from '../ui/card';
import { Button } from '../ui/button';
import { Textarea } from '../ui/textarea';
import { Badge } from '../ui/badge';
import { Label } from '../ui/label';
import { AskTaTTTyButton } from './AskTaTTTyButton';
```

### State Management
```typescript
const [transformDescription, setTransformDescription] = useState('');
const [uploadedFiles, setUploadedFiles] = useState<Array<{
  id: string;
  url: string;
  name: string;
}>>([]);
```

### Key Features

#### 1. **Reference Upload Zone**
- **Component**: Hidden `<input type="file">` with custom label
- **Accept**: `image/*` (PNG, JPG, JPEG, WebP)
- **Multiple**: Yes (max 4 images - useful for swapping between multiple designs)
- **Max File Size**: 10MB per image
- **Disabled**: When 4 images already uploaded
- **Swap-Specific Text**:
  ```tsx
  <p className="text-sm mb-1">
    {uploadedFiles.length >= 4 
      ? 'Maximum 4 images reached'
      : 'Click to upload tattoo references'
    }
  </p>
  <p className="text-xs text-muted-foreground">
    PNG, JPG up to 10MB ({uploadedFiles.length}/4)
  </p>
  ```

#### 2. **Thumbnail Grid**
- **Layout**: `grid grid-cols-2 md:grid-cols-4 gap-3`
- **Aspect Ratio**: Square (`aspect-square`)
- **Styling**: Rounded corners, teal border, shows reference tattoos
- **Hover Effect**: Delete button appears on hover
- **Delete Button**: Red X icon in top-right corner

#### 3. **Transformation Description**
- **Component**: `<Textarea>`
- **Min Height**: `min-h-[120px]`
- **Swap-Specific Placeholder**: 
  ```
  Example: Transform this traditional rose tattoo into a geometric minimalist 
  style with clean lines and negative space. Keep the same composition but make 
  it more modern and abstract...
  ```
- **Expandable**: Grows with content
- **Purpose**: Describe style transformation, element swapping, or aesthetic reimagining
- **Styling**:
  ```css
  background: 'rgba(255, 255, 255, 0.05)'
  backdropFilter: 'blur(8px)'
  border-radius: '2xl'
  ```

#### 4. **Transformation Examples**
- **Location**: Below description textarea
- **Format**: Clickable button pills
- **Swap-Specific Examples**:
  - "Traditional → Watercolor"
  - "Realistic → Minimalist"
  - "Black & Grey → Full Color"
  - "Roses → Geometric shapes"
- **Action**: Fills description field with example transformation
- **Focus**: Style-to-style or element-to-element swaps

#### 5. **Ask TaTTTy Button**
- **Component**: `<AskTaTTTyButton context="swap" />`
- **Position**: Top-right of card header
- **Dropdown Options** (context-aware):
  - "What styles pair well together?"
  - "How to maintain design integrity in swaps?"
  - "Element vs style swaps - what's the difference?"
  - "Show me transformation examples"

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
        <Shuffle className="text-accent" size={20} />
        Swap Challenge
      </CardTitle>
      <CardDescription className="mt-2 text-sm">
        Transform tattoo styles or swap elements between designs - reimagine existing tattoos
      </CardDescription>
      <div className="flex flex-wrap gap-2 mt-3">
        <Badge variant="outline" className="text-xs">Style Transform</Badge>
        <Badge variant="outline" className="text-xs">Element Swap</Badge>
        <Badge variant="outline" className="text-xs">Aesthetic Reimagining</Badge>
      </div>
    </div>
    <AskTaTTTyButton context="swap" placeholder="Transform this to..." />
  </div>
</CardHeader>
```

### Content Padding
- Mobile: `p-4`
- Desktop: `md:p-6`
- Spacing between sections: `space-y-4`

## Functionality

### File Upload Handler (Same as Other Upload Components)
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

### Transformation Example Selection
```typescript
const transformExamples = [
  "Traditional → Watercolor",
  "Realistic → Minimalist",
  "Black & Grey → Full Color",
  "Roses → Geometric shapes"
];

{transformExamples.map((example) => (
  <Button
    key={example}
    variant="outline"
    size="sm"
    className="text-xs rounded-full"
    onClick={() => setTransformDescription(example)}
  >
    {example}
  </Button>
))}
```

## Integration with GeneratorPage

### Conditional Rendering
Located in `/components/GeneratorPage.tsx` line ~315:
```tsx
{selectedType === 'swap' && (
  <SwapUploadCard />
)}
```

### Parent Context
- **No props required** - fully self-contained
- **State isolation** - manages its own uploads and description
- **Output integration** - main "Generate" button triggers parent handler with swap context

## Mobile Responsiveness

### Thumbnail Grid
- **Mobile**: `grid-cols-2` (2 images per row)
- **Desktop**: `md:grid-cols-4` (4 images per row)

### Upload Zone
- **Mobile**: Touch-optimized
- **Desktop**: Spacious layout

## Swap Types & Transformation Strategies

### Type 1: **Style Transformation**
Convert one tattoo style to another while maintaining composition

#### Popular Style Swaps

**Traditional → Neo-Traditional**
- Add more color gradients
- Increase detail and shading complexity
- Maintain bold outlines
- Expand color palette

**Realistic → Geometric**
- Extract key shapes from realistic image
- Convert curves to straight lines/polygons
- Use sacred geometry patterns
- Simplify to essential forms

**Traditional → Watercolor**
- Soften bold outlines or remove entirely
- Add color splashes and drips
- Create painterly brushstroke effects
- Increase color vibrancy

**Black & Grey → Full Color**
- Add vibrant color palette
- Maintain existing shading as foundation
- Choose complementary color scheme
- Consider skin tone interaction

**Realistic → Minimalist**
- Reduce to essential lines
- Remove detail and shading
- Use single-weight line work
- Focus on silhouette and form

**Tribal → Geometric**
- Convert organic curves to angular shapes
- Add sacred geometry elements
- Maintain bold black coverage
- Create pattern symmetry

**Japanese Traditional → Modern Abstract**
- Extract color palette
- Convert waves/clouds to abstract shapes
- Maintain compositional flow
- Add contemporary elements

### Type 2: **Element Swapping**
Replace specific subjects while maintaining style

#### Element Swap Examples

**Animal Swaps** (Same style, different animal)
- Tiger → Wolf (same fierce energy)
- Bird → Butterfly (same freedom symbolism)
- Koi fish → Shark (same water element)
- Snake → Dragon (same serpentine form)

**Floral Swaps** (Same style, different flower)
- Rose → Peony (same fullness)
- Lotus → Sunflower (same radial symmetry)
- Cherry blossom → Magnolia (same delicate petals)

**Symbol Swaps** (Same placement, different meaning)
- Anchor → Compass (both navigation symbols)
- Crown → Laurel wreath (both victory symbols)
- Heart → Brain (organ swap)

**Natural Element Swaps**
- Mountains → Ocean waves (landscape swap)
- Sun → Moon (celestial swap)
- Fire → Water (elemental opposite)
- Trees → Crystals (vertical element swap)

### Type 3: **Aesthetic Reimagining**
Transform the overall vibe while keeping subject

#### Aesthetic Transformations

**Realistic → Surreal**
- Add impossible elements
- Distort proportions
- Include dream logic
- Melt or morph subjects

**Modern → Vintage**
- Add aged/worn effects
- Use vintage color palettes (sepia, muted)
- Include period-appropriate elements
- Add ornamental borders

**Dark → Light**
- Invert color scheme
- Soften hard edges
- Add ethereal glows
- Change mood from ominous to hopeful

**Organic → Mechanical**
- Add biomechanical elements
- Convert curves to gears/circuits
- Include technical drawings
- Merge nature with technology

**Sacred → Profane** (or vice versa)
- Religious imagery → secular equivalent
- Transform reverent to playful
- Maintain respect while changing context

### Type 4: **Composition Swaps**
Same elements, different arrangement

- Horizontal → Vertical orientation
- Circular → Linear composition
- Symmetrical → Asymmetrical
- Dense → Spacious (negative space)
- Foreground/background reversal

## Use Cases

### Primary Use Cases
1. **Exploring Alternatives**: "What would my tattoo idea look like in a different style?"
2. **Inspiration Transformation**: "I love this tattoo but want it in my preferred style"
3. **Element Substitution**: "Same design but different subject matter"
4. **Aesthetic Evolution**: "Update my old tattoo concept to modern tastes"
5. **Style Experimentation**: Testing how designs translate across styles
6. **Artist Style Matching**: Adapt design to match specific artist's style

### Example Swap Descriptions

#### Example 1: Style Transformation
```
I'm uploading a traditional American rose tattoo - bold black outlines, solid red/green 
colors, simple shading. I want to see this transformed into a watercolor style. Soften 
or remove the bold outlines, add paint splashes and drips, make the colors blend and 
bleed into each other, add brushstroke texture. Keep the same rose composition but 
make it look like it was painted with watercolors on canvas. I want to see if I prefer 
the lighter, more artistic aesthetic.
```

#### Example 2: Element Swap
```
I have a realistic wolf portrait tattoo reference. I love the composition and style 
(black and grey realism with incredible detail) but I want to swap the wolf for a bear 
instead. Keep the same fierce, direct gaze, same level of detail and shading technique, 
same portrait composition, but make it a grizzly bear. Maintain that powerful, majestic 
energy but change the animal to represent my personal totem.
```

#### Example 3: Color Transformation
```
Uploading a black and grey geometric mandala tattoo. It's beautiful but I want to see 
what it would look like with color. Add a sunset gradient palette - oranges, pinks, 
purples - working from center outward. Keep all the geometric precision and line work 
exactly the same, just add strategic color fills in certain sections. I want it to feel 
more vibrant and alive while maintaining the sacred geometry structure.
```

#### Example 4: Aesthetic Swap
```
I'm uploading a realistic clock tattoo - very traditional "time passing" symbolism with 
Roman numerals and ornate clock hands. I want to transform this into a more surreal, 
Dalí-inspired melting clock aesthetic. Keep it recognizable as a clock but make it melt, 
distort the numbers, add impossible angles, maybe have parts floating or fragmenting. 
Transform from straightforward realism to dreamlike surrealism. Represents how time 
feels fluid and distorted in memory.
```

#### Example 5: Multiple Style Fusion
```
Uploading two reference tattoos: 1) A traditional Japanese wave (Hokusai style) and 
2) A modern geometric mountain. I want you to merge these - create a design that has 
Japanese-style waves but they're geometric/angular instead of organic curves, and the 
wave is crashing over geometric low-poly mountains. Blend traditional Japanese composition 
with modern geometric aesthetic. Blue geometric waves + black line mountains.
```

## Best Practices

### For Users
- **Clear references**: Upload high-quality images showing what you want transformed
- **Specific transformation**: Exactly which style/element are you swapping?
- **Style knowledge**: Name the styles accurately (research if unsure)
- **Reasoning**: Why do you want this transformation? Helps AI understand goals
- **Multiple angles**: Upload references showing different aspects if complex

### For Developers
- **Style detection**: AI should recognize styles in uploaded images
- **Feasibility check**: Some swaps work better than others - warn users
- **Before/after comparison**: Show original and swapped versions side-by-side
- **Partial swaps**: Allow swapping only certain elements while keeping others
- **Style preservation**: Ensure enough of original intent survives transformation

## Admin Panel Configuration

### Editable Fields
- **Title**: "Swap Challenge"
- **Description**: "Transform tattoo styles or swap elements between designs..."
- **Placeholder**: Transformation description example
- **Button Text**: "Generate Swapped Design"
- **AI Assist**: Toggle on/off
- **Max Images**: 1-4 (configurable)
- **Custom Instructions**: Backend AI instructions for style analysis and transformation

### Default Settings
```typescript
{
  id: 'swap',
  enabled: true,
  title: 'Swap Challenge',
  description: 'Transform tattoo styles or swap elements between designs - reimagine existing tattoos',
  placeholder: 'Example: Transform this traditional rose tattoo into a geometric minimalist style...',
  buttonText: 'Generate Swapped Design',
  aiAssistEnabled: true,
  maxImages: 4,
  customInstructions: 'Analyze uploaded tattoo references for style, composition, elements, and aesthetic. Execute transformations that: 1) Maintain design integrity while changing style/elements, 2) Understand style characteristics (line weight, shading, color approach), 3) Preserve composition when only changing style, 4) Adapt composition when swapping elements, 5) Create feasible transformations that real tattoo artists can execute.'
}
```

## Technical Notes

### Performance
- **Image analysis**: Detect style, elements, composition in uploaded images
- **Style transfer AI**: Use neural style transfer for some transformations
- **Element detection**: Identify swappable elements (animals, flowers, etc.)

### AI Analysis Features
```typescript
interface SwapAnalysis {
  uploadedImages: {
    id: string;
    detectedStyle: string;
    mainElements: string[];
    composition: 'portrait' | 'landscape' | 'circular' | 'abstract';
    colorScheme: 'blackgrey' | 'fullcolor' | 'limitedpalette';
    complexity: 'simple' | 'moderate' | 'detailed';
  }[];
  transformation: {
    type: 'style' | 'element' | 'aesthetic' | 'composition';
    fromStyle?: string;
    toStyle?: string;
    fromElement?: string;
    toElement?: string;
    difficulty: 'easy' | 'moderate' | 'challenging';
    feasibility: number; // 0-100%
    warnings?: string[];
  };
}
```

### Accessibility
- **Alt text**: Describe uploaded references clearly
- **Transformation clarity**: Explain what will change vs what stays
- **Preview comparison**: Show before/after side-by-side

### Security & Privacy
- **Copyright respect**: Uploaded images may be others' work - watermark appropriately
- **Artist credit**: If transforming recognizable artist's work, credit them
- **Fair use**: Transformations should be substantially different

### Future Enhancements
- **Style library**: Visual library of tattoo styles for easy selection
- **Multi-stage swaps**: Swap style, then elements, then colors in sequence
- **Percentage slider**: Control how much transformation (50% traditional, 50% watercolor)
- **AR preview**: See transformation on actual body
- **Community challenges**: Monthly style swap challenges with voting
- **Artist collaboration**: Partner with artists to create impossible swaps
- **Video transformation**: Animated morphing from style A to style B
- **Batch processing**: Upload multiple references and swap all to same style