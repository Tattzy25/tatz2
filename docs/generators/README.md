# Generator System Documentation

## Overview
The Generator system is the core feature of Life Ink (formerly TaTTTy), allowing users to create AI-powered tattoo designs through 10 specialized generator types. Each generator has a unique input method (chat-based or upload-based) and serves a specific use case.

## System Architecture

### Routing & Navigation
- **Entry Point**: `/App.tsx` handles top-level routing
- **Main Component**: `/components/GeneratorPage.tsx`
- **State Management**: Uses React `useState` for tab switching between generator types
- **Route Trigger**: When user navigates to 'generate', 'login', 'pricing', 'about', 'contact', or 'settings' pages, it renders `<GeneratorPage />`

### Component Structure
```
GeneratorPage.tsx
├── Generator Type Selector (10 cards in 5-5 layout)
├── Main Generator Section
│   ├── Input Panel (Left side on desktop)
│   │   └── [Conditional Component based on selectedType]
│   └── Output Panel (Right side on desktop)
│       ├── Preview Area
│       ├── Style Selector
│       ├── Color Palette Selector
│       └── Generate Button
└── Pro Tips Section
```

### Generator Types Array
Located in `GeneratorPage.tsx` lines 50-111:
```typescript
const generatorTypes = [
  { id: 'freestyle', title: 'Freestyle', icon: Wand2 },
  { id: 'life-story', title: 'Life Story', icon: Sparkles },
  { id: 'couples', title: 'Couples', icon: Heart },
  { id: 'career', title: 'Career', icon: Briefcase },
  { id: 'coverup', title: 'Cover-Up', icon: RefreshCw },
  { id: 'extend', title: 'Extend', icon: Plus },
  { id: 'font', title: 'Font', icon: Type },
  { id: 'ideas', title: 'Ideas', icon: Lightbulb },
  { id: 'weird', title: 'Weird Shit', icon: Zap },
  { id: 'swap', title: 'Swap', icon: Shuffle }
];
```

## Input Component Types

### 1. **Chat-Based Components**
Conversational AI interface with scrollable message history:
- `FreestyleChatCard.tsx` (Freestyle)
- `IdeasChatCard.tsx` (Ideas)
- `WeirdChatCard.tsx` (Weird Shit)

**Features:**
- ScrollArea with message history
- User/AI message bubbles
- Text input with Enter-to-send
- Quick prompt suggestion buttons
- "Ask TaTTTy" AI assist button

### 2. **Story-Based Components**
Long-form text input for narrative descriptions:
- `StoryInputCard.tsx` (Life Story, Career, Font)

**Features:**
- Large expandable textarea
- Character count (optional)
- Example prompts
- "Ask TaTTTy" AI assist button

### 3. **Upload-Based Components**
Image upload with thumbnail management:
- `CouplesUploadCard.tsx` (Couples)
- `CoverupUploadCard.tsx` (Cover-Up)
- `ExtendUploadCard.tsx` (Extend)
- `SwapUploadCard.tsx` (Swap)

**Features:**
- 1-4 image upload limit
- Drag-and-drop zone
- Thumbnail grid (2x2 or 4 columns)
- Hover-to-delete functionality
- Additional text description field
- "Ask TaTTTy" AI assist button

## Shared Components

### AskTaTTTyButton
**Location**: `/components/generator/AskTaTTTyButton.tsx`

**Purpose**: Provides contextual AI assistance for each generator type

**Features:**
- Custom dropdown (no Radix UI)
- Context-aware suggestions based on generator type
- Z-index: 9999 for proper layering
- Click-outside detection
- Loading toast notifications
- No React ref warnings

**Props:**
```typescript
interface AskTaTTTyButtonProps {
  context: 'couples' | 'coverup' | 'extend' | 'swap' | 'freestyle' | 'ideas' | 'weird' | 'story';
  placeholder?: string;
}
```

## Design System

### Frosted Glass Cards
All generator input cards use consistent styling:
```css
backdropFilter: 'blur(12px)'
WebkitBackdropFilter: 'blur(12px)'
background: 'linear-gradient(90deg, hsla(0, 0%, 100%, 0.2), hsla(0, 0%, 100%, 0.05))'
borderRadius: '70px'
border: '2px solid rgba(87, 241, 214, 0.2)' /* Teal accent */
```

### Color Scheme
- **Base**: #0C0C0D (dark background)
- **Accent**: #57f1d6 (teal)
- **Borders**: rgba(87, 241, 214, 0.2-0.3)
- **Text**: #ffffff (primary), #9ca3af (muted)

### Typography
- **Titles**: Orbitron font family
- **Body**: System default
- **Section Headers**: Rock Salt with teal echo effect

## Generator Layout (5-5 Configuration)

### Top Row (5 cards)
1. Freestyle
2. Life Story
3. Couples
4. Career
5. Cover-Up

### Bottom Row (5 cards, centered)
6. Extend
7. Font
8. Ideas
9. Weird Shit
10. Swap

**Implementation:**
```tsx
{/* Top Row */}
<div className="grid grid-cols-2 sm:grid-cols-3 md:grid-cols-5 gap-3 md:gap-4">
  {generatorTypes.slice(0, 5).map(...)}
</div>

{/* Bottom Row - Centered */}
<div className="flex justify-center">
  <div className="grid grid-cols-2 sm:grid-cols-3 md:grid-cols-5 gap-3 md:gap-4 max-w-5xl">
    {generatorTypes.slice(5, 10).map(...)}
  </div>
</div>
```

## Conditional Rendering Logic

Located in `GeneratorPage.tsx` around line 287-320:
```tsx
{selectedType === 'life-story' && <StoryInputCard />}
{selectedType === 'freestyle' && <FreestyleChatCard />}
{selectedType === 'couples' && <CouplesUploadCard />}
{selectedType === 'career' && <StoryInputCard />}
{selectedType === 'coverup' && <CoverupUploadCard />}
{selectedType === 'extend' && <ExtendUploadCard />}
{selectedType === 'font' && <StoryInputCard />}
{selectedType === 'ideas' && <IdeasChatCard />}
{selectedType === 'weird' && <WeirdChatCard />}
{selectedType === 'swap' && <SwapUploadCard />}
```

## Admin Panel Integration

### Generator Management
**Location**: `/components/admin/GeneratorManagement.tsx`

**Features:**
- Enable/disable any of the 10 generators
- Edit content (title, description, placeholder, button text)
- Configure behavior (AI Assist toggle, max images)
- Set advanced options (custom AI instructions)
- Frosted glass cards with teal accents
- Toast notifications for saving changes

**Data Structure:**
```typescript
interface GeneratorConfig {
  id: string;
  enabled: boolean;
  title: string;
  description: string;
  placeholder: string;
  buttonText: string;
  aiAssistEnabled: boolean;
  maxImages?: number;
  customInstructions?: string;
}
```

## Mobile Responsiveness

All generator components are mobile-first:
- **Grid**: `grid-cols-2` (mobile) → `sm:grid-cols-3` (tablet) → `md:grid-cols-5` (desktop)
- **Card Padding**: `p-2 sm:p-3 md:p-4`
- **Icon Sizes**: `w-10 h-10` → `sm:w-12 sm:h-12` → `md:w-14 md:h-14`
- **Text Sizes**: `text-xs` → `sm:text-sm` → `md:text-base`
- **Spacing**: `gap-3` → `md:gap-4`

## State Management

### Local State (per component)
Each input component manages its own state:
- Text inputs: `const [input, setInput] = useState('')`
- File uploads: `const [uploadedFiles, setUploadedFiles] = useState([])`
- Chat messages: `const [messages, setMessages] = useState([])`

### Parent State (GeneratorPage)
```typescript
const [selectedType, setSelectedType] = useState('freestyle');
const [story, setStory] = useState('');
const [style, setStyle] = useState('Traditional');
const [colorPalette, setColorPalette] = useState('black-grey');
const [generated, setGenerated] = useState(false);
```

## Output Panel

**Location**: Right side of generator (desktop) / Below input (mobile)

**Components:**
1. **Preview Area**: Shows "Your design will appear here" or generated tattoo
2. **Style Selector**: Dropdown with 20+ tattoo styles
3. **Color Palette Selector**: Radio group (Black & Grey, Full Color, Minimalist Color)
4. **Generate Button**: Triggers 3-second loading simulation

**Styles Available:**
- Traditional, Neo-Traditional, Japanese, Watercolor
- Realism, Blackwork, Dotwork, Geometric
- Tribal, Polynesian, Biomechanical, New School
- American Traditional, Fine Line, Sketch Style
- Abstract, Minimalist, Surrealism, Portrait
- Cover-Up Specialist, Custom Lettering

## Dependencies

### UI Components (ShadCN)
- `Card`, `CardContent`, `CardHeader`, `CardTitle`, `CardDescription`
- `Button`
- `Textarea`
- `Label`
- `Badge`
- `ScrollArea`
- `Select`
- `RadioGroup`
- `Toaster` (Sonner)

### Icons (Lucide React)
- `Wand2`, `Sparkles`, `Heart`, `Briefcase`, `RefreshCw`
- `Plus`, `Type`, `Lightbulb`, `Zap`, `Shuffle`
- `Upload`, `X`, `Send`, `Sparkles`, `MessageCircle`

### External Libraries
- `sonner@2.0.3` for toast notifications
- React 18+ for hooks and state management
- Tailwind CSS v4 for styling

## File Locations

### Main Files
- `/components/GeneratorPage.tsx` - Main generator page component
- `/App.tsx` - Top-level routing

### Input Cards
- `/components/generator/FreestyleChatCard.tsx`
- `/components/generator/StoryInputCard.tsx`
- `/components/generator/CouplesUploadCard.tsx`
- `/components/generator/CoverupUploadCard.tsx`
- `/components/generator/ExtendUploadCard.tsx`
- `/components/generator/IdeasChatCard.tsx`
- `/components/generator/WeirdChatCard.tsx`
- `/components/generator/SwapUploadCard.tsx`

### Shared Components
- `/components/generator/AskTaTTTyButton.tsx`

### Admin
- `/components/admin/GeneratorManagement.tsx`

### Documentation
- `/docs/generators/` - This directory
- Individual README files for each generator (see subdirectories)

## Next Steps

For detailed information about each generator type, see:
- [Freestyle Generator](./FREESTYLE.md)
- [Life Story Generator](./LIFE_STORY.md)
- [Couples Generator](./COUPLES.md)
- [Career Generator](./CAREER.md)
- [Cover-Up Generator](./COVERUP.md)
- [Extend Generator](./EXTEND.md)
- [Font Generator](./FONT.md)
- [Ideas Generator](./IDEAS.md)
- [Weird Shit Generator](./WEIRD.md)
- [Swap Challenge Generator](./SWAP.md)

## Troubleshooting

### Common Issues

**Generator cards not showing:**
- Check if generator is enabled in Admin Panel → Generators tab
- Verify `generatorTypes` array has correct IDs

**Upload not working:**
- Check file input `accept="image/*"` attribute
- Verify FileReader API is supported
- Check max file limit (4 images)

**Chat not scrolling:**
- Verify ScrollArea component is imported
- Check height constraint: `h-[300px]`

**Ask TaTTTy button not visible:**
- Check z-index: 9999
- Verify click-outside detection is working
- Check button positioning: `absolute top-4 right-4`

## Performance Considerations

- **Image optimization**: Compress uploads client-side before storing
- **Chat history**: Limit to last 50 messages
- **State updates**: Use functional updates to avoid race conditions
- **File validation**: Check file size (max 10MB) and type before upload