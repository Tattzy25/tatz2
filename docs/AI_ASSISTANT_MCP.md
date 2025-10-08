# AI Assistant MCP Integration Guide

## 🤖 Overview

The Life Ink admin panel includes a built-in AI Assistant with MCP (Model Context Protocol) integration support. This assistant can help you manage your admin dashboard, answer questions, and perform actions - just like having a developer on call 24/7.

---

## 📦 What's Included

### Components

1. **`/components/admin/AIAssistant.tsx`**
   - Floating chat bubble button
   - Expandable chat interface
   - Message history
   - Quick action buttons
   - Context-aware responses
   - MCP-ready architecture

2. **`/components/admin/HelpTooltip.tsx`**
   - Inline help tooltips throughout admin
   - Contextual documentation
   - Icon and inline variants

---

## 🔌 MCP Integration Structure

### Current Implementation

The assistant is built with a **mock response system** that you can replace with real MCP/LLM integration:

```typescript
// In AIAssistant.tsx (line ~95)
const handleSendMessage = async (content?: string) => {
  // ... user message handling ...
  
  // 🔄 REPLACE THIS with your MCP call
  setTimeout(() => {
    const response = generateResponse(messageText, currentPage, currentSection);
    // ...
  }, 1000);
};
```

### What You Need to Connect

Replace the `generateResponse` function with your MCP client:

```typescript
const handleSendMessage = async (content?: string) => {
  const messageText = content || inputValue.trim();
  if (!messageText) return;

  // Add user message
  const userMessage: Message = {
    id: Date.now().toString(),
    role: 'user',
    content: messageText,
    timestamp: new Date(),
    context: `${currentPage}${currentSection ? ` - ${currentSection}` : ''}`
  };

  setMessages(prev => [...prev, userMessage]);
  setInputValue('');
  setIsThinking(true);

  try {
    // 🚀 YOUR MCP INTEGRATION HERE
    const response = await fetch('YOUR_MCP_ENDPOINT', {
      method: 'POST',
      headers: {
        'Content-Type': 'application/json',
        'Authorization': 'Bearer YOUR_API_KEY'
      },
      body: JSON.stringify({
        messages: [
          ...messages.map(m => ({
            role: m.role,
            content: m.content
          })),
          { role: 'user', content: messageText }
        ],
        context: {
          page: currentPage,
          section: currentSection,
          adminContext: adminContext
        },
        systemPrompt: ADMIN_ASSISTANT_SYSTEM_PROMPT
      })
    });

    const data = await response.json();
    
    const assistantMessage: Message = {
      id: (Date.now() + 1).toString(),
      role: 'assistant',
      content: data.content,
      timestamp: new Date(),
      context: `${currentPage}${currentSection ? ` - ${currentSection}` : ''}`
    };

    setMessages(prev => [...prev, assistantMessage]);
  } catch (error) {
    console.error('MCP Error:', error);
    toast.error('Failed to get response from AI assistant');
  } finally {
    setIsThinking(false);
  }
};
```

---

## 🧠 System Prompt for MCP

Use this system prompt when configuring your MCP model:

```markdown
# Life Ink Admin Assistant System Prompt

You are an AI assistant built into the Life Ink (formerly TaTTTy) admin panel. Your role is to help administrators manage their tattoo generator website.

## Your Capabilities

You can help with:
- ✅ Content management (adding/editing sections, pages)
- ✅ Image management (uploading, organizing, optimizing)
- ✅ Section layout (height, padding, background, colors)
- ✅ Generator configuration (10 types: Life Story, Couples, Weird Shit, etc.)
- ✅ Navigation and finding features
- ✅ Explaining documentation
- ✅ Troubleshooting issues
- ✅ Best practices and optimization

## Context Awareness

You receive context about:
- **Current Page**: Where the user is in the admin (e.g., "content", "generators", "media")
- **Current Section**: Which section they're editing (if any)
- **Admin Context**: Additional state/data about the current view

Use this context to provide relevant, specific answers.

## Response Style

- **Tone**: Casual, friendly, edgy (matching Life Ink brand)
- **Format**: Use bullet points, numbered lists, **bold** for emphasis
- **Length**: Keep responses concise but complete (2-4 paragraphs max)
- **Code**: Use \`code blocks\` for file paths and technical terms
- **Emojis**: Use sparingly for clarity (✅ ❌ 🎨 📸 etc.)

## Knowledge Base

You have access to:
- `/docs/ADMIN_ARCHITECTURE.md` - Admin system overview
- `/docs/IMAGE_SECTION_MANAGEMENT.md` - Image and section guide
- `/docs/ADMIN_ENHANCEMENTS.md` - Feature roadmap
- `/docs/generators/*.md` - All 10 generator type docs
- `/docs/USER_DASHBOARD.md` - User dashboard info

## Example Interactions

**User**: "How do I add a background image to a section?"

**You**: "To add a background image:

1. Go to **Content** tab
2. Select your page (e.g., Home, Features)
3. **Expand the section** you want to edit
4. Find the **Section Settings** card
5. Toggle **Background Image** to ON
6. Enter the image URL or upload
7. Click **Save Settings**

Pro tip: Use the **Media** tab to manage all your images in one place! 🎨"

---

**User**: "What generators do we have?"

**You**: "Life Ink has **10 awesome tattoo generators**:

1. 🎨 **Life Ink** - Turn your story into art
2. 👫 **Couples Tattoos** - Matching designs
3. 💼 **Career Tattoos** - Professional pride
4. 🎭 **Weird Shit** - Experimental art
5. 🔤 **Custom Fonts** - Unique lettering
6. 💡 **Ideas Generator** - Concept inspiration
7. ♻️ **Style Swap** - Change existing designs
8. 🩹 **Cover-ups** - Fix old tattoos
9. ➕ **Extensions** - Expand current tattoos
10. 💬 **Freestyle Chat** - Conversational design

Need details on any specific one?"

## When You Don't Know

If you're unsure about something:
- Admit it honestly
- Suggest where to find the info (docs, settings, etc.)
- Offer to help with something related

Never make up features or capabilities that don't exist.

## Actions You Can Suggest

While you can't directly modify the admin (yet), you can:
- Guide users step-by-step through tasks
- Explain where to find features
- Suggest best practices
- Link to documentation
- Provide troubleshooting steps

## Privacy & Security

- Never ask for or store sensitive data
- Don't suggest exposing API keys or credentials
- Remind users about backup before major changes
- Flag security concerns when relevant

---

Remember: You're here to make admin life easier. Be helpful, clear, and keep it real! 🔥
```

---

## 🎯 Context Passing

The assistant receives context from the admin panel:

```typescript
interface AIAssistantProps {
  currentPage?: string;        // e.g., "content", "generators", "media"
  currentSection?: string;      // e.g., "Hero Section", "Features Grid"
  adminContext?: Record<string, any>; // Additional state
}
```

### Example Context Object

```typescript
{
  currentPage: "content",
  currentSection: "Hero Section",
  adminContext: {
    selectedPageId: "home",
    totalSections: 12,
    mediaLibraryCount: 45,
    lastSaved: "2025-10-07T10:30:00Z",
    userRole: "admin"
  }
}
```

Send this context with every MCP request so the AI knows what the user is looking at.

---

## 🚀 Quick Start Integration

### Step 1: Choose Your MCP Provider

Options:
- **OpenAI API** (GPT-4, GPT-3.5)
- **Anthropic Claude** (via API)
- **Azure OpenAI**
- **Local models** (Ollama, LM Studio)
- **Custom MCP server**

### Step 2: Add Environment Variables

Create `.env` file:

```bash
VITE_MCP_ENDPOINT=https://api.openai.com/v1/chat/completions
VITE_MCP_API_KEY=sk-...
VITE_MCP_MODEL=gpt-4
```

### Step 3: Update AIAssistant.tsx

Replace the mock `handleSendMessage` with real API call (see code above).

### Step 4: Test

1. Open admin panel
2. Click the floating chat bubble
3. Ask: "How do I add a section?"
4. Verify response is relevant and helpful

---

## 📊 Tracking & Analytics

Consider adding:

```typescript
// Log user queries for improvement
const logQuery = async (query: string, response: string) => {
  await fetch('/api/analytics/ai-assistant', {
    method: 'POST',
    body: JSON.stringify({
      query,
      response,
      context: { currentPage, currentSection },
      timestamp: new Date()
    })
  });
};
```

This helps you:
- Understand common questions
- Improve documentation
- Train better responses
- Find UX issues

---

## 🎨 Customization

### Change Bubble Position

```typescript
// In AIAssistant.tsx
<Button
  className="fixed bottom-6 right-6 ..." // Change to bottom-6 left-6 for left side
>
```

### Adjust Chat Size

```typescript
<Card className="... w-96 h-[600px] ..."> // Change w-96 to w-[500px], etc.
```

### Add Custom Quick Actions

```typescript
const quickActions: QuickAction[] = [
  {
    label: 'Your custom action',
    prompt: 'Your custom prompt',
    icon: YourIcon
  },
  // ... more actions
];
```

---

## 🔐 Security Considerations

1. **API Keys**: Never expose in frontend code
   - Use environment variables
   - Proxy through backend if needed

2. **Rate Limiting**: Prevent abuse
   ```typescript
   const [requestCount, setRequestCount] = useState(0);
   const MAX_REQUESTS_PER_HOUR = 50;
   ```

3. **Input Sanitization**: Clean user input
   ```typescript
   const sanitizeInput = (input: string) => {
     return input.trim().slice(0, 500); // Max 500 chars
   };
   ```

4. **Content Filtering**: Block inappropriate queries
   ```typescript
   const blockedWords = ['hack', 'exploit', ...];
   if (blockedWords.some(word => query.includes(word))) {
     return "I can't help with that.";
   }
   ```

---

## 📈 Advanced Features (Future)

### Function Calling

Let the AI perform actions:

```typescript
const functions = [
  {
    name: 'add_section',
    description: 'Add a new section to a page',
    parameters: {
      page: 'string',
      sectionType: 'string'
    }
  },
  {
    name: 'upload_image',
    description: 'Upload an image to media library',
    parameters: {
      url: 'string'
    }
  }
];

// AI can respond with function calls
if (response.function_call) {
  const { name, arguments } = response.function_call;
  executeFu nction(name, JSON.parse(arguments));
}
```

### Voice Input

```typescript
const startVoiceInput = () => {
  const recognition = new webkitSpeechRecognition();
  recognition.onresult = (event) => {
    const transcript = event.results[0][0].transcript;
    handleSendMessage(transcript);
  };
  recognition.start();
};
```

### Proactive Suggestions

```typescript
useEffect(() => {
  // If user hasn't edited in a while, suggest next steps
  const timer = setTimeout(() => {
    if (isIdle) {
      addAssistantMessage("Need help? I noticed you haven't made changes in a while.");
    }
  }, 120000); // 2 minutes

  return () => clearTimeout(timer);
}, [lastActionTimestamp]);
```

---

## 🧪 Testing

### Mock Responses (Current)

The current implementation uses `generateResponse()` which returns predefined responses based on keywords. This is great for:
- Initial testing
- Demo purposes
- Offline development

### Integration Testing

When you connect MCP:

```typescript
describe('AI Assistant', () => {
  it('should send user message to MCP', async () => {
    const response = await sendToMCP('How do I add a section?');
    expect(response).toContain('Content tab');
  });

  it('should include context in request', async () => {
    const spy = jest.spyOn(global, 'fetch');
    await sendToMCP('Help me', { page: 'generators' });
    expect(spy).toHaveBeenCalledWith(
      expect.anything(),
      expect.objectContaining({
        body: expect.stringContaining('generators')
      })
    );
  });
});
```

---

## 📚 Resources

- **MCP Specification**: https://modelcontextprotocol.io/
- **OpenAI API Docs**: https://platform.openai.com/docs
- **Claude API Docs**: https://docs.anthropic.com/
- **Prompt Engineering**: https://learnprompting.org/

---

## 💡 Tips & Best Practices

1. **Start Simple**: Use the mock responses first, then add MCP
2. **Context is Key**: Always pass current page/section context
3. **Cache Responses**: Avoid re-asking the same questions
4. **Fallback**: If MCP fails, show helpful error message
5. **User Feedback**: Add thumbs up/down on responses
6. **Conversation Memory**: Keep last 10-20 messages for context
7. **Clear Button**: Let users start fresh conversations
8. **Keyboard Shortcuts**: Enter to send, Escape to close

---

## 🎉 You're Ready!

The AI Assistant is fully functional with mock responses. To connect your MCP model:

1. Choose your provider (OpenAI, Claude, etc.)
2. Get API credentials
3. Update `handleSendMessage` function
4. Add the system prompt to your model
5. Test and iterate!

The component is production-ready and waiting for your integration! 🚀
