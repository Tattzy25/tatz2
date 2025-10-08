# Freestyle Generator

## Overview
The Freestyle Generator provides a conversational AI interface for creating any type of tattoo design without constraints. It's the most flexible generator, allowing users to describe any tattoo concept in natural language through a chat-based interface.

## Component Information

### File Location
`/components/generator/FreestyleChatCard.tsx`

### Component Type
**Chat-Based Interface**

### Upload Required
**No** - Text input only

## How It Works

### User Flow
1. User selects "Freestyle" from the 10 generator type cards
2. Chat interface loads with AI welcome message
3. User types their tattoo idea in the message input
4. User presses Enter or clicks "Generate Design" button
5. AI responds with clarifying questions or confirmations
6. Conversation continues until user is ready to generate
7. User clicks main "Generate" button to create tattoo image

### Routing
- **Trigger**: `selectedType === 'freestyle'`
- **State**: Managed locally within component
- **Parent State**: None required

## Component Structure

### Dependencies
```typescript
import { useState } from 'react';
import { Wand2, Send, Sparkles } from 'lucide-react';
import { Card, CardContent, CardDescription, CardHeader, CardTitle } from '../ui/card';
import { Button } from '../ui/button';
import { Textarea } from '../ui/textarea';
import { Badge } from '../ui/badge';
import { ScrollArea } from '../ui/scroll-area';
import { AskTaTTTyButton } from './AskTaTTTyButton';
```

### State Management
```typescript
const [input, setInput] = useState('');
const [messages, setMessages] = useState<Array<{ role: 'user' | 'ai', content: string }>>([
  {
    role: 'ai',
    content: "Hi! I'm TaTTTy, your AI tattoo designer. Tell me about any tattoo idea you have in mind - style, subject, placement, size - and I'll help bring it to life!"
  }
]);
```

### Key Features

#### 1. **Chat Message History**
- **Component**: `<ScrollArea>` with `h-[300px]`
- **Layout**: Flexbox with `justify-end` (user) or `justify-start` (AI)
- **Styling**: 
  - User messages: `bg-accent/20 border border-accent/30`
  - AI messages: `bg-muted/50 border border-border/50`
- **Max Width**: 80% per message bubble

#### 2. **Message Input**
- **Component**: `<Textarea>`
- **Min Height**: `min-h-[100px]`
- **Placeholder**: "Example: I want a phoenix rising from flames with vibrant colors, half-sleeve placement, neo-traditional style with bold lines and shading..."
- **Enter to Send**: `onKeyDown` handler (Shift+Enter for new line)
- **Styling**:
  ```css
  background: 'rgba(255, 255, 255, 0.05)'
  backdropFilter: 'blur(8px)'
  border-radius: '2xl' (1rem)
  ```

#### 3. **Quick Prompt Suggestions**
- **Location**: Below input area
- **Prompts**:
  - "Minimalist floral"
  - "Geometric animal"
  - "Traditional skull"
  - "Watercolor abstract"
- **Action**: Clicking fills input field with prompt text

#### 4. **Generate Button**
- **Text**: "Generate Design"
- **Icon**: `<Sparkles>` (16px)
- **Styling**: `rounded-full`, full width
- **State**: Disabled when input is empty

#### 5. **Ask TaTTTy Button**
- **Component**: `<AskTaTTTyButton context="freestyle" />`
- **Position**: Top-right of card header
- **Dropdown Options** (context-aware):
  - "Suggest popular tattoo styles"
  - "Help me refine my concept"
  - "What details should I add?"
  - "Show me similar examples"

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
  <CardTitle className="flex items-center gap-2 text-lg md:text-xl font-[Orbitron]">
    <Wand2 className="text-accent" size={20} />
    Freestyle Generator
  </CardTitle>
  <CardDescription className="mt-2 text-sm">
    Create any tattoo design - describe your vision and let AI bring it to life
  </CardDescription>
  <div className="flex flex-wrap gap-2 mt-3">
    <Badge variant="outline" className="text-xs">Any Style</Badge>
    <Badge variant="outline" className="text-xs">Any Subject</Badge>
    <Badge variant="outline" className="text-xs">Full Flexibility</Badge>
  </div>
</CardHeader>
```

### Content Padding
- Mobile: `p-4`
- Desktop: `md:p-6`
- Spacing between elements: `space-y-4`

## Functionality

### Message Handling
```typescript
const handleSend = () => {
  if (!input.trim()) return;
  
  // Add user message
  setMessages(prev => [...prev, { role: 'user', content: input }]);
  setInput('');
  
  // Simulate AI response (replace with actual API call)
  setTimeout(() => {
    setMessages(prev => [...prev, { 
      role: 'ai', 
      content: "Great idea! I can see this working beautifully. Would you like me to emphasize the flames or the phoenix itself? Also, what's your preferred color palette?" 
    }]);
  }, 1500);
};
```

### Enter Key Handler
```typescript
onKeyDown={(e) => {
  if (e.key === 'Enter' && !e.shiftKey) {
    e.preventDefault();
    handleSend();
  }
}}
```

### Quick Prompt Selection
```typescript
{["Minimalist floral", "Geometric animal", "Traditional skull", "Watercolor abstract"].map((prompt) => (
  <Button
    key={prompt}
    variant="outline"
    size="sm"
    className="text-xs rounded-full"
    onClick={() => setInput(prompt)}
  >
    {prompt}
  </Button>
))}
```

## Integration with GeneratorPage

### Conditional Rendering
Located in `/components/GeneratorPage.tsx` line ~290:
```tsx
{selectedType === 'freestyle' && (
  <FreestyleChatCard />
)}
```

### Parent Context
- **No props required** - fully self-contained
- **State isolation** - manages its own conversation history
- **Output integration** - main "Generate" button triggers parent handler

## Mobile Responsiveness

### Breakpoints
- **Mobile**: `grid-cols-2`, `p-4`, `text-xs`
- **Tablet**: `sm:grid-cols-3`, `sm:p-5`
- **Desktop**: `md:grid-cols-5`, `md:p-6`, `md:text-base`

### Touch Optimization
- Larger touch targets for buttons (min 44px)
- Scrollable message area with momentum scrolling
- Auto-focus on input after sending message

## Use Cases

### Primary Use Cases
1. **Open-ended concepts**: "I want something meaningful but not sure what"
2. **Mixed styles**: "Combining traditional with geometric elements"
3. **Experimental ideas**: "What if a tiger was made of flowers?"
4. **Quick iterations**: "Make it more minimal" / "Add more detail"

### Example Prompts
- "A minimalist mountain range with a tiny moon, fine line style, forearm placement"
- "Phoenix rising from flames, neo-traditional, vibrant oranges and reds, half-sleeve"
- "Geometric wolf head with sacred geometry background, blackwork style"
- "Watercolor lotus flower with ink splashes, no outlines, shoulder blade"

## Best Practices

### For Users
- Be specific about style, placement, size
- Mention colors if important
- Describe mood/feeling you want
- Reference other tattoos for inspiration

### For Developers
- Implement actual AI API instead of setTimeout mock
- Add message persistence (localStorage or database)
- Implement conversation export/save feature
- Add image generation preview in chat
- Implement rate limiting for API calls

## Admin Panel Configuration

### Editable Fields
- **Title**: "Freestyle Generator"
- **Description**: "Create any tattoo design - describe your vision..."
- **Placeholder**: Example prompt text
- **Button Text**: "Generate Design"
- **AI Assist**: Toggle on/off
- **Custom Instructions**: Backend AI prompt customization

### Default Settings
```typescript
{
  id: 'freestyle',
  enabled: true,
  title: 'Freestyle Generator',
  description: 'Create any tattoo design - describe your vision and let AI bring it to life',
  placeholder: 'Example: I want a phoenix rising from flames...',
  buttonText: 'Generate Design',
  aiAssistEnabled: true,
  maxImages: 0, // No upload for freestyle
  customInstructions: 'You are a creative tattoo designer...'
}
```

## Technical Notes

### Performance
- **Message limit**: Consider capping at 50 messages for performance
- **Scroll behavior**: Auto-scroll to bottom on new messages
- **Input debouncing**: Not needed for this component

### Accessibility
- **ARIA labels**: Add to chat container and input
- **Keyboard navigation**: Tab through buttons, Enter to send
- **Screen reader**: Announce new messages

### Future Enhancements
- Voice input for prompts
- Image reference upload
- Style suggestion carousel
- Real-time preview as you type
- Multi-language support
- Tattoo artist collaboration mode