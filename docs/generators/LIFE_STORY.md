# Life Story Generator

## Overview
The Life Story Generator transforms users' personal narratives, life experiences, and meaningful moments into symbolic tattoo designs. It uses a story-based input method where users write about their journey, values, or significant events, and AI interprets these into visual tattoo concepts.

## Component Information

### File Location
`/components/generator/StoryInputCard.tsx`

### Component Type
**Story-Based Interface** (Long-form text input)

### Upload Required
**No** - Text input only

## How It Works

### User Flow
1. User selects "Life Story" from the 10 generator type cards
2. Large textarea appears with prompt to share their story
3. User writes their narrative (childhood memories, relationships, achievements, losses, etc.)
4. AI analyzes the story for symbolic elements, emotions, and themes
5. User clicks "Generate Design" to create tattoo based on their story
6. AI suggests symbolic elements that represent their journey

### Routing
- **Trigger**: `selectedType === 'life-story'`
- **State**: Shared with parent component
- **Parent State**: `const [story, setStory] = useState('')`

## Component Structure

### Dependencies
```typescript
import { Sparkles } from 'lucide-react';
import { Card, CardContent, CardDescription, CardHeader, CardTitle } from '../ui/card';
import { Label } from '../ui/label';
import { Textarea } from '../ui/textarea';
import { Badge } from '../ui/badge';
import { Button } from '../ui/button';
import { AskTaTTTyButton } from './AskTaTTTyButton';
```

### Props Interface
```typescript
interface StoryInputCardProps {
  story: string;
  onStoryChange: (story: string) => void;
}
```

### State Management
- **Local State**: None - uses controlled component pattern
- **Parent State**: 
  ```typescript
  const [story, setStory] = useState('');
  ```
- **Props**:
  ```tsx
  <StoryInputCard story={story} onStoryChange={setStory} />
  ```

### Key Features

#### 1. **Story Textarea**
- **Component**: `<Textarea>`
- **Min Height**: `min-h-[300px]` - Large enough for detailed stories
- **Expandable**: `resize-none` but uses `rows` attribute
- **Placeholder**: 
  ```
  Share your story... Tell me about significant moments in your life, 
  people who shaped you, challenges you've overcome, values you hold dear, 
  or dreams you're pursuing. The more details you share, the more 
  meaningful and personalized your tattoo will be.
  ```
- **Styling**:
  ```css
  background: 'rgba(255, 255, 255, 0.05)'
  backdropFilter: 'blur(8px)'
  border-radius: '2xl' (1rem)
  ```

#### 2. **Example Stories**
- **Location**: Below textarea
- **Format**: Clickable button pills
- **Examples**:
  - "My grandmother's garden"
  - "Overcoming adversity"
  - "Journey to parenthood"
  - "Career transformation"
- **Action**: Fills textarea with example story

#### 3. **Ask TaTTTy Button**
- **Component**: `<AskTaTTTyButton context="story" />`
- **Position**: Top-right of card header
- **Dropdown Options** (context-aware):
  - "What details make tattoos meaningful?"
  - "How to describe emotions visually?"
  - "What symbols represent growth?"
  - "Help me organize my story"

#### 4. **Character Count** (Optional)
- **Location**: Bottom-right of textarea
- **Display**: `text-xs text-muted-foreground`
- **Format**: "450 / 2000 characters"
- **Warning**: Changes color when approaching limit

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
        <Sparkles className="text-accent" size={20} />
        Life Story Generator
      </CardTitle>
      <CardDescription className="mt-2 text-sm">
        Transform your personal journey into a meaningful tattoo design
      </CardDescription>
      <div className="flex flex-wrap gap-2 mt-3">
        <Badge variant="outline" className="text-xs">Personal Journey</Badge>
        <Badge variant="outline" className="text-xs">Symbolic</Badge>
        <Badge variant="outline" className="text-xs">Meaningful</Badge>
      </div>
    </div>
    <AskTaTTTyButton context="story" />
  </div>
</CardHeader>
```

### Content Padding
- Mobile: `p-4`
- Desktop: `md:p-6`
- Spacing between elements: `space-y-4`

## Functionality

### Controlled Component Pattern
```typescript
export function StoryInputCard({ story, onStoryChange }: StoryInputCardProps) {
  return (
    <Textarea
      value={story}
      onChange={(e) => onStoryChange(e.target.value)}
      placeholder="Share your story..."
      className="min-h-[300px] text-sm rounded-2xl resize-none"
    />
  );
}
```

### Example Story Selection
```typescript
const exampleStories = [
  {
    title: "My grandmother's garden",
    story: "My grandmother's rose garden was where I learned about patience, beauty, and the cycle of life. Every summer I'd help her tend to dozens of roses - red, pink, white, yellow. She taught me that beautiful things take time to grow, and that sometimes you need to prune away what doesn't serve you to make room for new growth. After she passed, I inherited her garden tools. I want a tattoo that captures this memory - maybe roses intertwined with vintage garden shears, representing both growth and the bittersweet nature of inheritance."
  },
  {
    title: "Overcoming adversity",
    story: "I spent 5 years battling an illness that doctors said would define my life. Instead, I chose to define myself. Through physical therapy, mental resilience, and unwavering support from my family, I not only recovered but became stronger than before. I want a tattoo representing this transformation - a phoenix, perhaps, but with elements that show the struggle: broken chains, a rising sun, and my family's initials woven into the design. This tattoo will remind me that I am not what happened to me, but who I chose to become."
  }
];
```

### Character Count Implementation
```typescript
const [charCount, setCharCount] = useState(0);

<div className="flex justify-between items-center">
  <p className="text-xs text-muted-foreground">
    The more details you share, the more personalized your design
  </p>
  <p className={`text-xs ${charCount > 1800 ? 'text-accent' : 'text-muted-foreground'}`}>
    {charCount} / 2000
  </p>
</div>
```

## Integration with GeneratorPage

### Conditional Rendering
Located in `/components/GeneratorPage.tsx` line ~287:
```tsx
{selectedType === 'life-story' && (
  <StoryInputCard story={story} onStoryChange={setStory} />
)}
```

### Shared State
```typescript
// In GeneratorPage.tsx
const [story, setStory] = useState('');

// Passed as props to StoryInputCard
<StoryInputCard story={story} onStoryChange={setStory} />
```

### Also Used By
The `StoryInputCard` component is **reused** by:
- **Career Generator** (`selectedType === 'career'`)
- **Font Generator** (`selectedType === 'font'`)

This demonstrates component reusability across different generator types.

## Mobile Responsiveness

### Textarea Height
- **Mobile**: `min-h-[250px]` (shorter for smaller screens)
- **Tablet/Desktop**: `min-h-[300px]`

### Font Sizes
- **Mobile**: `text-xs` for placeholder/helper text
- **Desktop**: `text-sm` for better readability

### Touch Optimization
- Larger touch targets for example buttons
- Auto-resize textarea on mobile keyboards
- Scroll to input when focused

## Use Cases

### Primary Use Cases
1. **Milestone Tattoos**: Births, marriages, graduations, career achievements
2. **Memorial Tattoos**: Honoring loved ones who passed away
3. **Transformation Stories**: Overcoming addiction, illness, trauma, or hardship
4. **Family Heritage**: Cultural roots, immigration stories, family traditions
5. **Life Philosophy**: Core values, mantras, guiding principles

### Example Stories

#### Example 1: Family Heritage
```
I'm third-generation Japanese-American. My grandparents were interned during WWII 
but never lost their culture. They taught me origami, ikebana, and the importance 
of gaman (endurance). My grandmother's favorite flower was the chrysanthemum - 
the imperial flower of Japan. I want a design that honors their resilience while 
celebrating my dual heritage. Maybe chrysanthemums with origami cranes, blending 
traditional Japanese art with elements that represent freedom and new beginnings 
in America.
```

#### Example 2: Personal Growth
```
At 25, I quit my corporate job to pursue art. Everyone said I was crazy. I struggled 
for 3 years - lived in a tiny studio, ate ramen, questioned everything. But I kept 
creating. Now at 30, I'm a full-time artist with my own gallery. I want a tattoo 
that represents this leap of faith. Maybe a figure jumping off a cliff, but instead 
of falling, they're flying. Or paint brushes crossed like swords, symbolizing that 
creating art is my battle, my purpose.
```

#### Example 3: Relationship Journey
```
My wife and I met in a coffee shop in Seattle. It was raining (of course). She was 
reading my favorite book. We got married under a cherry blossom tree in spring. 
We've weathered storms - infertility, job losses, my cancer diagnosis - but our 
love only grew stronger. I want a couples tattoo that tells our story: coffee cups, 
rain, cherry blossoms, maybe a lighthouse representing guidance through storms. 
Something that's uniquely ours.
```

## Best Practices

### For Users
- **Be specific**: Names, dates, places add personal meaning
- **Include emotions**: How did it feel? What changed?
- **Add sensory details**: Colors, smells, sounds make stories vivid
- **Explain symbolism**: What symbols already mean something to you?
- **Show growth**: Where you started vs. where you are now

### For Developers
- **Implement AI story analysis**: Extract themes, symbols, emotions
- **Add story templates**: Structured prompts for different story types
- **Save drafts**: Auto-save to localStorage
- **Story privacy**: Ensure stories aren't stored without consent
- **Moderation**: Filter inappropriate content

## Admin Panel Configuration

### Editable Fields
- **Title**: "Life Story Generator"
- **Description**: "Transform your personal journey into a meaningful tattoo design"
- **Placeholder**: Full example story text
- **Button Text**: "Generate from Story"
- **AI Assist**: Toggle on/off
- **Custom Instructions**: "Extract symbolic elements from this personal narrative..."

### Default Settings
```typescript
{
  id: 'life-story',
  enabled: true,
  title: 'Life Story Generator',
  description: 'Transform your personal journey into a meaningful tattoo design',
  placeholder: 'Share your story... Tell me about significant moments...',
  buttonText: 'Generate from Story',
  aiAssistEnabled: true,
  maxImages: 0,
  customInstructions: 'Extract meaningful symbols, themes, and visual metaphors from the user story. Focus on: key people, places, moments, emotions, transformations, and cultural elements. Suggest tattoo designs that honor the narrative while being visually compelling.'
}
```

## Technical Notes

### Performance
- **Debounce updates**: If character count is live, debounce to 300ms
- **Large text handling**: Test with 5000+ character stories
- **State persistence**: Consider saving to localStorage

### Accessibility
- **ARIA labels**: `aria-label="Share your life story"`
- **Required field**: `aria-required="true"`
- **Error states**: Show validation messages
- **Screen reader**: Announce character count changes

### Privacy Considerations
- **Data storage**: Be transparent about where stories are stored
- **Anonymization**: Don't require real names/dates
- **Export option**: Let users save their story as text file
- **Delete option**: Clear story data completely

### Future Enhancements
- **Story templates**: "Memorial", "Celebration", "Transformation", etc.
- **Guided prompts**: Step-by-step story builder
- **Voice-to-text**: Record your story verbally
- **Story sharing**: Optional public gallery of tattoo stories
- **Collaborative stories**: Multiple people contribute to one tattoo design
- **Timeline view**: Visual timeline of life events before generating