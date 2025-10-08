# Career Generator

## Overview
The Career Generator creates tattoo designs celebrating professional achievements, career milestones, vocational pride, or work-related identity. It uses a story-based input method where users describe their career journey, accomplishments, industry, or professional values to create meaningful work-inspired tattoo designs.

## Component Information

### File Location
`/components/generator/StoryInputCard.tsx` (**REUSED COMPONENT**)

### Component Type
**Story-Based Interface** (Long-form text input)

### Upload Required
**No** - Text input only

## How It Works

### User Flow
1. User selects "Career" from the 10 generator type cards
2. Large textarea appears prompting career story
3. User writes about their profession, achievements, industry, or vocational identity
4. AI analyzes the career narrative for symbolic professional elements
5. User clicks "Generate Design" to create career-themed tattoo
6. AI suggests industry-specific symbols, achievement markers, or tools of the trade

### Routing
- **Trigger**: `selectedType === 'career'`
- **State**: Shared with parent component
- **Parent State**: `const [story, setStory] = useState('')`

## Component Structure

### Component Reuse
The Career Generator **reuses** the `StoryInputCard.tsx` component, which is also used by:
- Life Story Generator
- Font Generator

This demonstrates efficient component reusability across thematically different generator types.

### Dependencies
```typescript
// Inherited from StoryInputCard.tsx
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

#### 1. **Career Story Textarea**
- **Component**: `<Textarea>`
- **Min Height**: `min-h-[300px]`
- **Career-Specific Placeholder**: 
  ```
  Share your career journey... Tell me about your profession, achievements, 
  challenges you've overcome, skills you've mastered, mentors who guided you, 
  or what your work means to you. Include industry-specific details, tools 
  you use, or symbols associated with your field.
  ```
- **Expandable**: Auto-grows with content
- **Styling**:
  ```css
  background: 'rgba(255, 255, 255, 0.05)'
  backdropFilter: 'blur(8px)'
  border-radius: '2xl'
  ```

#### 2. **Career Example Prompts**
- **Location**: Below textarea
- **Format**: Clickable button pills
- **Career-Specific Examples**:
  - "First responder pride"
  - "Creative industry journey"
  - "Entrepreneurial spirit"
  - "Medical profession honor"
- **Action**: Fills textarea with example career story

#### 3. **Ask TaTTTy Button**
- **Component**: `<AskTaTTTyButton context="story" />` (same as Life Story)
- **Position**: Top-right of card header
- **Context**: Uses "story" context since it's the same component
- **Dropdown Options**:
  - "What details make tattoos meaningful?"
  - "How to describe emotions visually?"
  - "What symbols represent growth?"
  - "Help me organize my story"

#### 4. **Visual Customization** (Context-specific)
While using the same component, the Career generator could have:
- Different header icon (Briefcase instead of Sparkles)
- Career-focused badges
- Industry-specific example stories
- Professional achievement focus

## Design System

### Card Styling (Inherited)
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

### Header Section (Career-Specific Context)
```tsx
<CardHeader className="p-4 md:p-6">
  <div className="flex items-start justify-between">
    <div className="flex-1">
      <CardTitle className="flex items-center gap-2 text-lg md:text-xl font-[Orbitron]">
        <Briefcase className="text-accent" size={20} />
        Career Tattoo Generator
      </CardTitle>
      <CardDescription className="mt-2 text-sm">
        Celebrate your professional journey and achievements in ink
      </CardDescription>
      <div className="flex flex-wrap gap-2 mt-3">
        <Badge variant="outline" className="text-xs">Professional Pride</Badge>
        <Badge variant="outline" className="text-xs">Achievement</Badge>
        <Badge variant="outline" className="text-xs">Vocational Identity</Badge>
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

### Controlled Component (Same as Life Story)
```typescript
export function StoryInputCard({ story, onStoryChange }: StoryInputCardProps) {
  return (
    <Textarea
      value={story}
      onChange={(e) => onStoryChange(e.target.value)}
      placeholder="Share your career journey..."
      className="min-h-[300px] text-sm rounded-2xl resize-none"
    />
  );
}
```

### Career-Specific Example Stories
```typescript
const careerExamples = [
  {
    title: "First responder pride",
    story: "I've been a firefighter for 15 years. Every time I respond to a call, I'm reminded why I chose this profession - to save lives, protect my community, and stand shoulder-to-shoulder with my crew. I've seen the best and worst of humanity. My station is my second family. I want a tattoo that honors this calling: maybe a Maltese cross (the firefighter's symbol) with my station number, or crossed axes representing the tools of my trade. Something that shows I'm proud to serve."
  },
  {
    title: "Creative industry journey",
    story: "I started as a broke graphic designer working from my bedroom, taking any logo gig I could find. Ten years later, I run a creative agency with 20 employees, working with Fortune 500 brands. The journey taught me that creativity isn't just talent - it's persistence, evolution, and constantly pushing boundaries. I want a tattoo representing this transformation: perhaps a pencil morphing into a digital pen, symbolizing traditional art meeting technology, or a Phoenix made of design elements, showing how I rose from nothing to build something meaningful."
  },
  {
    title: "Medical profession honor",
    story: "Becoming a surgeon was my dream since childhood. Medical school, residency, countless sleepless nights, missing family events, sacrificing relationships - all to master the skill of healing with my hands. Every successful surgery reminds me why it was worth it. I want a tattoo honoring this commitment: maybe the Rod of Asclepius (medical symbol) intertwined with surgical instruments, or anatomical heart with EKG lines representing the lives I've helped save. Something that shows medicine isn't just my job - it's my purpose."
  }
];
```

## Integration with GeneratorPage

### Conditional Rendering
Located in `/components/GeneratorPage.tsx` line ~296:
```tsx
{selectedType === 'career' && (
  <StoryInputCard story={story} onStoryChange={setStory} />
)}
```

### Shared State
```typescript
// In GeneratorPage.tsx
const [story, setStory] = useState('');

// Used by Life Story, Career, and Font generators
<StoryInputCard story={story} onStoryChange={setStory} />
```

### Component Reusability Note
The same `story` state is shared across Life Story, Career, and Font generators. This means:
- Switching between these generators preserves the typed text
- **Design Decision**: Should each have independent state?
- **Current Behavior**: Text persists when switching between story-based generators

## Use Cases

### Primary Use Cases
1. **Professional Milestones**: Graduations, certifications, promotions, retirements
2. **Vocational Pride**: Honoring one's chosen profession or craft
3. **Industry Identity**: Representing specific professions (medical, creative, trade, service)
4. **Achievement Markers**: Celebrating career accomplishments or breakthroughs
5. **Tool of Trade**: Honoring the instruments or skills of one's work
6. **Work Legacy**: Marking the impact of one's professional life

### Industries & Professions

#### Medical & Healthcare
- **Symbols**: Rod of Asclepius, caduceus, stethoscope, EKG lines, anatomical heart
- **Common Elements**: "First do no harm" motto, medical cross, surgical instruments
- **Examples**: Nurse, doctor, paramedic, veterinarian, dentist tattoos

#### First Responders
- **Symbols**: Maltese cross (firefighter), thin blue line (police), star of life (EMS)
- **Common Elements**: Badge numbers, station numbers, "Protect and Serve"
- **Examples**: Firefighter, police officer, EMT, dispatcher tattoos

#### Military & Service
- **Symbols**: Branch emblems, rank insignias, dog tags, American flag
- **Common Elements**: Dates of service, unit numbers, "Semper Fi" mottos
- **Examples**: Army, Navy, Marines, Air Force, Coast Guard tattoos

#### Creative Professions
- **Symbols**: Pencils, brushes, cameras, musical notes, theater masks
- **Common Elements**: Tools of trade, inspirational quotes, artistic flourishes
- **Examples**: Artist, designer, musician, writer, photographer tattoos

#### Trades & Crafts
- **Symbols**: Hammers, wrenches, saws, compasses, measuring tools
- **Common Elements**: Blueprint designs, architectural elements, craft tools
- **Examples**: Carpenter, electrician, plumber, mechanic, architect tattoos

#### Education
- **Symbols**: Open books, graduation caps, apples, globes, pencils
- **Common Elements**: "Educate, inspire, empower", student quotes
- **Examples**: Teacher, professor, librarian, counselor tattoos

#### Technology
- **Symbols**: Code brackets, circuit boards, binary code, keyboards
- **Common Elements**: "<code>", algorithms, tech company logos
- **Examples**: Software engineer, programmer, IT professional tattoos

### Example Career Stories

#### Example 1: Chef's Journey
```
I've been a chef for 20 years. Started washing dishes at 16, worked my way up through 
every station, learned from masters, traveled to study cuisine in France, Italy, Japan. 
Now I have my own restaurant, a Michelin star, and I teach young chefs the craft. 
Cooking isn't just my career - it's my art, my meditation, my legacy. I want a tattoo 
representing this journey: maybe crossed chef's knives with flames (the heart of the 
kitchen), or a whisk forming a fleur-de-lis (honoring French culinary tradition), 
incorporating elements from all the cuisines I've mastered. Something that shows 
cooking is both craft and passion.
```

#### Example 2: Teacher's Impact
```
I've taught elementary school for 25 years. Thousands of students have passed through 
my classroom. Some are now doctors, artists, teachers themselves. I've watched kids 
struggle with reading and seen their faces light up when they finally "get it." I've 
comforted crying children, celebrated their triumphs, and shaped young minds. Teaching 
isn't about content - it's about inspiring curiosity and building confidence. I want 
a tattoo honoring this life's work: maybe an open book with children's silhouettes 
emerging like birds, representing how education helps kids fly. Or a tree with many 
branches, each representing a student I've helped grow.
```

#### Example 3: Mechanic's Craft
```
I'm a third-generation auto mechanic. My grandfather taught my father, my father taught 
me. Our shop has been fixing cars in this town for 60 years. There's something honest 
about working with your hands, diagnosing problems, making things run smoothly again. 
I've rebuilt countless engines, restored classic cars, kept families safe on the road. 
It's blue-collar work but I'm proud of it. I want a tattoo celebrating this family 
legacy: maybe crossed wrenches with my grandfather's name, or a vintage engine schematic 
with "3 Generations" incorporated. Something that shows this isn't just a job - it's 
family tradition and craftsmanship.
```

## Best Practices

### For Users
- **Name your profession**: Specific titles help AI understand context
- **Mention tools/symbols**: Industry-specific elements make tattoos unique
- **Share milestones**: Graduations, certifications, years of service
- **Explain impact**: How does your work matter to you or others?
- **Include achievements**: Awards, promotions, breakthrough moments

### For Developers
- **Industry database**: Maintain list of profession-specific symbols
- **Symbol recognition**: AI should know Maltese cross = firefighter, etc.
- **Achievement highlighting**: Extract career milestones from narrative
- **Tool visualization**: Convert profession names to visual representations
- **Pride vs humility balance**: Celebrate achievement without arrogance

## Admin Panel Configuration

### Editable Fields
- **Title**: "Career Tattoo Generator"
- **Description**: "Celebrate your professional journey and achievements in ink"
- **Placeholder**: Career-specific example text
- **Button Text**: "Generate Career Tattoo"
- **AI Assist**: Toggle on/off
- **Custom Instructions**: Backend AI instructions for career symbolism

### Default Settings
```typescript
{
  id: 'career',
  enabled: true,
  title: 'Career Tattoo Generator',
  description: 'Celebrate your professional journey and achievements in ink',
  placeholder: 'Share your career journey... Tell me about your profession...',
  buttonText: 'Generate Career Tattoo',
  aiAssistEnabled: true,
  maxImages: 0,
  customInstructions: 'Extract professional symbols, industry-specific elements, achievement markers, and vocational pride from the career narrative. Focus on: profession type, tools of trade, milestones, impact, legacy, and professional identity. Suggest tattoo designs that honor the work while being visually compelling and appropriate.'
}
```

## Technical Notes

### Performance
Same as Life Story generator (shared component)

### Accessibility
Same as Life Story generator (shared component)

### Privacy Considerations
- **Professional info**: Users may mention real companies, colleagues, locations
- **Data sensitivity**: Career info can be identifying
- **Public sharing**: Be cautious about work-related tattoo gallery

### Differentiation from Life Story
While using the same component, Career generator has different:
- **Placeholder text**: Career-focused vs life-focused
- **Example prompts**: Professional vs personal
- **AI instructions**: Industry symbols vs life symbols
- **Badge labels**: "Professional Pride" vs "Personal Journey"

### Future Enhancements
- **Industry templates**: Pre-filled prompts for specific professions
- **Symbol library**: Visual selector of profession-specific symbols
- **Certification badges**: Upload images of certifications/awards
- **Retirement tattoos**: Special focus for career-ending tattoos
- **Company logo integration**: (with permission) incorporate employer branding
- **Colleague collaboration**: Group career tattoos for teams/departments