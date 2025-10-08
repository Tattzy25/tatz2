# Admin Panel Help System

## 🎯 Overview

Your Life Ink admin panel now includes a **comprehensive help system** with:

1. **AI Assistant Chatbot** - Floating bubble with full chat interface
2. **Contextual Tooltips** - Inline help throughout the interface
3. **MCP Integration Ready** - Connect your own AI model

---

## 🤖 AI Assistant Features

### Floating Chat Bubble

Located in the **bottom-right corner** of the admin panel:

- **Red pulse indicator**: Shows the assistant is ready
- **Click to expand**: Opens full chat interface
- **Always available**: Accessible from any admin tab

### Chat Interface

**Header**:
- Current context (shows which page/section you're on)
- Clear chat button (trash icon)
- Close button (X)

**Messages**:
- Your messages appear on the right (teal)
- Assistant responses on the left (gray)
- Timestamps on each message
- Typing indicator when thinking

**Quick Actions** (bottom of chat):
- Pre-written prompts for common tasks
- Context-aware suggestions
- One-click to ask

**Input Area**:
- Type your question
- Press Enter to send
- Send button (paper plane icon)

---

## 💬 What You Can Ask

### Content Management
- "How do I add a new section to the home page?"
- "Show me how to edit existing content"
- "How do I delete a section?"
- "How can I reorder sections?"

### Image Management
- "How do I add images to sections?"
- "Where is the media library?"
- "How do I change a background image?"
- "Can I upload multiple images at once?"

### Layout & Design
- "How do I adjust section height?"
- "How can I change padding?"
- "How do I set a background color?"
- "What's the difference between height and padding?"

### Generators
- "What generators do we have?"
- "How do I configure the Life Ink generator?"
- "Tell me about the Couples Tattoos creator"

### General Help
- "Show me the documentation"
- "What features are available?"
- "I'm stuck, can you help?"
- "What changed recently?"

---

## 📍 Context Awareness

The AI Assistant knows:

- **Current Tab**: Dashboard, Content, Generators, Media, etc.
- **Current Page**: Which page you're editing (Home, Features, etc.)
- **Current Section**: Which section is expanded
- **Admin Stats**: Number of sections, widgets, media items

This means it gives **relevant, specific answers** based on where you are!

**Example**:

If you're on the **Content tab**, editing the **Home page**, with the **Hero Section** expanded, and you ask "How do I change the height?", it will give you exact steps for the Hero Section.

---

## 🎨 Tooltips Throughout

Look for the **help icon** (?) next to labels and titles:

### Where You'll Find Tooltips:

1. **Content Management**
   - Page selector
   - Section list
   - Field types

2. **Image Manager**
   - URL vs upload tabs
   - Image gallery mode

3. **Section Settings**
   - Height slider
   - Padding controls
   - Background options

4. **Media Library**
   - Grid/list views
   - Search functionality

### How to Use Tooltips:

- **Hover** over the help icon
- Read the quick tip
- Tooltip disappears when you move away

---

## 🔌 MCP Integration (For Developers)

### Current State

The assistant uses **mock responses** that work offline. Perfect for:
- Testing the interface
- Demoing to clients
- Understanding capabilities

### Connecting Your AI Model

See `/docs/AI_ASSISTANT_MCP.md` for complete integration guide.

**Quick steps**:

1. Choose provider (OpenAI, Claude, custom)
2. Add API credentials
3. Update `handleSendMessage` in `/components/admin/AIAssistant.tsx`
4. Use the provided system prompt
5. Test and iterate!

### What Gets Sent to MCP

```typescript
{
  messages: [...conversationHistory],
  context: {
    page: "content",
    section: "Hero Section",
    adminContext: {
      selectedPage: "home",
      totalSections: 12,
      // ... more context
    }
  },
  systemPrompt: "You are a Life Ink admin assistant..."
}
```

---

## 🎯 Sample Conversations

### Adding a Section

**You**: "How do I add a testimonials section to the community page?"

**AI**: "To add a testimonials section to the Community page:

1. Go to **Content** tab
2. Click **Community** from the page selector
3. Click **+ Add Section** button (top right)
4. Choose **Testimonials Grid** from the template library
5. Customize the fields:
   - Number of testimonials
   - Show ratings (toggle)
   - Background color
6. Click **Save Section**

The section will appear at the bottom. Drag it to reorder!

Need help customizing the testimonials content?"

---

### Image Upload

**You**: "I want to add a background image to the hero"

**AI**: "To add a background image to the Hero section:

1. Go to **Content** tab
2. Select **Home** page
3. **Expand Hero Section** (click the arrow)
4. Find the **Section Settings** card at the top
5. Toggle **Background Image** to ON
6. Two options:
   - **URL tab**: Paste image URL → Click Add
   - **Upload tab**: Click to browse (requires backend setup)
7. Preview appears below
8. Click **Save Settings**

**Pro tip**: Use the **Media** tab to manage all your images in one place! You can upload there and copy URLs to use anywhere.

Want me to show you how to optimize the image for performance?"

---

### Troubleshooting

**You**: "My section won't save"

**AI**: "Let's troubleshoot the save issue:

**Quick checks**:
1. Are all required fields filled out?
2. Is the section enabled (toggle switch)?
3. Are you clicking the **Save Section** button at the bottom?

**Common issues**:
- **Empty fields**: Some fields don't allow empty values
- **Invalid URLs**: Image URLs must be complete (https://...)
- **Browser cache**: Try hard refresh (Cmd+Shift+R)

If it's still not saving:
1. Check browser console (F12) for errors
2. Try a different browser
3. Clear cache and cookies

What error message (if any) are you seeing?"

---

## 🎨 Customization

### Change Bubble Position

Edit `/components/admin/AIAssistant.tsx` line ~186:

```typescript
// Bottom right (default)
className="fixed bottom-6 right-6 ..."

// Bottom left
className="fixed bottom-6 left-6 ..."

// Top right
className="fixed top-20 right-6 ..."
```

### Adjust Chat Size

Line ~210:

```typescript
// Current: 384px wide, 600px tall
<Card className="... w-96 h-[600px] ...">

// Larger
<Card className="... w-[500px] h-[700px] ...">

// Compact
<Card className="... w-80 h-[500px] ...">
```

### Add Custom Quick Actions

Line ~40:

```typescript
const quickActions: QuickAction[] = [
  {
    label: 'Your action',
    prompt: 'Your custom prompt here',
    icon: YourIcon  // from lucide-react
  },
  // ... existing actions
];
```

### Change Colors

```typescript
// User messages (line ~292)
className="bg-accent text-accent-foreground"

// Change to different color
className="bg-primary text-primary-foreground"

// Assistant messages (line ~294)
className="bg-muted text-foreground"
```

---

## 📊 Analytics & Tracking

Consider tracking:

- **Most asked questions**: Improve docs for popular topics
- **Conversation length**: How many messages until resolved?
- **Satisfaction**: Add thumbs up/down buttons
- **Context usage**: Are users finding help in right places?

**Implementation example**:

```typescript
const logConversation = async (messages: Message[]) => {
  await fetch('/api/analytics/ai-chat', {
    method: 'POST',
    body: JSON.stringify({
      messages,
      context: { currentPage, currentSection },
      timestamp: new Date(),
      resolved: true  // Ask user before logging
    })
  });
};
```

---

## 🚀 Best Practices

### For Admins

1. **Ask specific questions**: "How do I..." works better than "Help"
2. **Mention context**: "On the home page, how do I..."
3. **Use quick actions**: They're pre-written for best results
4. **Clear chat**: Start fresh if switching topics
5. **Try variations**: Rephrase if answer isn't helpful

### For Developers

1. **Train on your docs**: Feed your documentation to the AI
2. **Update system prompt**: Customize for your specific features
3. **Add function calling**: Let AI actually perform actions
4. **Monitor usage**: Track what users ask to improve UX
5. **Fallback gracefully**: Show helpful error messages

---

## 🎓 Advanced Features (Future)

### Voice Input

Add speech recognition:

```typescript
const [isListening, setIsListening] = useState(false);

const startVoiceInput = () => {
  const recognition = new webkitSpeechRecognition();
  recognition.onresult = (event) => {
    const transcript = event.results[0][0].transcript;
    handleSendMessage(transcript);
  };
  recognition.start();
  setIsListening(true);
};
```

### Screenshot Help

Let users send screenshots:

```typescript
const captureScreenshot = async () => {
  const canvas = await html2canvas(document.body);
  const screenshot = canvas.toDataURL();
  // Send to AI with "What's wrong with this?"
};
```

### Guided Tours

Proactive suggestions:

```typescript
useEffect(() => {
  if (isFirstVisit) {
    addAssistantMessage(
      "Welcome! Want a quick tour of the admin panel? I can show you around! 👋"
    );
  }
}, []);
```

### Multi-language

Detect and respond in user's language:

```typescript
const detectLanguage = (text: string) => {
  // Use language detection API
  return 'es'; // Spanish, for example
};

// System prompt includes: "Respond in the user's language"
```

---

## 📚 Related Documentation

- **`/docs/AI_ASSISTANT_MCP.md`** - MCP integration guide
- **`/docs/ADMIN_ARCHITECTURE.md`** - System overview
- **`/docs/IMAGE_SECTION_MANAGEMENT.md`** - Image & layout guide
- **`/docs/ADMIN_ENHANCEMENTS.md`** - Feature roadmap

---

## ✅ Checklist: Is It Working?

- [ ] Chat bubble appears in bottom-right corner
- [ ] Red pulse indicator is visible
- [ ] Clicking bubble opens chat interface
- [ ] Can type and send messages
- [ ] Assistant responds (with mock data for now)
- [ ] Quick action buttons work
- [ ] Clear chat button works
- [ ] Close button works
- [ ] Context shows current page
- [ ] Tooltips appear on hover
- [ ] Help icons visible next to labels

---

## 🎉 You're All Set!

Your admin panel now has:

✅ **AI-powered help** - Available 24/7  
✅ **Context awareness** - Knows where you are  
✅ **Quick actions** - Common tasks one click away  
✅ **Inline tooltips** - Help right where you need it  
✅ **MCP ready** - Connect your model anytime  

**Try it out**: Click the chat bubble and ask "How do I add a section?" 🚀
