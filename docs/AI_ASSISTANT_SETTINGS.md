# AI Assistant Settings Guide

## Overview
The AI Assistant now includes a comprehensive settings interface with two main tabs:
- **Chat Settings**: Configure AI model preferences and response style
- **MCP Connection**: Connect to Model Context Protocol servers for direct admin panel interaction

## Chat Settings

### Model Configuration

#### AI Model Selection
Choose from multiple AI models based on your needs:
- **GPT-4** (Recommended): Best balance of quality and speed
- **GPT-4 Turbo**: Faster responses, slightly less detailed
- **GPT-3.5 Turbo**: Quick responses, good for simple queries
- **Claude 3 Opus**: High-quality responses, excellent reasoning
- **Claude 3 Sonnet**: Balanced performance

#### Temperature Control (0.0 - 1.0)
Controls response creativity vs. precision:
- **0.0 - 0.3**: Precise, focused, deterministic responses
- **0.4 - 0.6**: Balanced (default: 0.7)
- **0.7 - 1.0**: Creative, varied, exploratory responses

#### Max Response Length (500 - 4000 tokens)
- **500-1000**: Quick, concise answers
- **1500-2500**: Standard detailed responses (default: 2000)
- **3000-4000**: Very detailed, comprehensive answers

### Response Style

#### Tone & Style Options
1. **Concise & Direct**: Short, to-the-point answers
2. **Balanced**: Mix of brevity and detail (Recommended)
3. **Detailed & Thorough**: Comprehensive explanations with examples
4. **Casual & Friendly**: Conversational, relaxed tone
5. **Professional**: Formal, business-appropriate language

#### System Prompt
Customize the AI's core behavior and role. The default prompt:
```
You are a helpful AI assistant for the Life Ink tattoo generator admin panel. 
Provide clear, concise guidance on managing sections, images, and content.
```

You can modify this to:
- Change the assistant's personality
- Add specific knowledge domains
- Set response formatting preferences
- Define specialized behaviors

#### Auto-save Chat History
Toggle ON to automatically save conversation history for later reference.

## MCP Connection

### What is Model Context Protocol (MCP)?

MCP allows the AI assistant to directly interact with your admin panel by:
- **Reading** current page/section data
- **Updating** content and settings
- **Managing** images and media
- **Analyzing** layouts and configurations
- **Executing** admin actions on your behalf

Think of it as giving the AI "hands" to actually perform the tasks you ask about, not just explain them.

### Setting Up MCP Connection

#### 1. Server URL
Enter your MCP server WebSocket URL:
```
ws://localhost:3000/mcp
```
or
```
wss://your-server.com/mcp
```

#### 2. API Key (Optional)
If your MCP server requires authentication, enter your API key:
```
sk-your-api-key-here
```

#### 3. Auto-connect on Launch
Toggle ON to automatically connect to the MCP server when you open the AI Assistant.

### Connection Status Indicators

| Status | Meaning |
|--------|---------|
| **Disconnected** | Not connected to MCP server |
| **Connecting** | Attempting to establish connection |
| **Connected** | Successfully connected, tools available |
| **Error** | Connection failed, check settings |

### Available MCP Tools

When connected, the AI can use these tools:

1. **get_sections**: Read current page sections and their content
2. **update_content**: Modify section fields and settings
3. **manage_images**: Add, remove, or update images in sections
4. **analyze_layout**: Get layout recommendations and optimization suggestions

### Using MCP Features

Once connected, you can ask the AI to perform actions:

**Instead of asking:**
> "How do I add a hero image to the homepage?"

**You can ask:**
> "Add this hero image to the homepage: https://example.com/hero.jpg"

The AI will:
1. Use the `update_content` tool
2. Modify the homepage hero section
3. Save the changes
4. Confirm completion

### Troubleshooting Connection Issues

If connection fails:

1. **Check Server URL**
   - Ensure the URL is correct
   - Verify protocol (ws:// or wss://)
   - Check port number

2. **Verify Server is Running**
   - Start your MCP server
   - Check server logs for errors
   - Ensure the server is accessible

3. **API Key Validation**
   - Confirm API key is correct
   - Check key hasn't expired
   - Verify key has proper permissions

4. **Network/Firewall**
   - Check firewall settings
   - Verify WebSocket connections are allowed
   - Test server accessibility from browser DevTools

### Security Best Practices

1. **Use WSS (WebSocket Secure)** in production
2. **Rotate API keys** regularly
3. **Limit MCP permissions** to only necessary actions
4. **Monitor MCP logs** for unusual activity
5. **Don't share API keys** in screenshots or documentation

## Quick Start Examples

### Example 1: Basic Chat Configuration
```
Model: GPT-4
Temperature: 0.7
Max Tokens: 2000
Style: Balanced
```

### Example 2: Precise Technical Assistant
```
Model: GPT-4 Turbo
Temperature: 0.2
Max Tokens: 1500
Style: Concise & Direct
System Prompt: "You are a technical expert for Life Ink admin panel. 
Provide precise, step-by-step instructions with code examples."
```

### Example 3: Creative Helper
```
Model: Claude 3 Opus
Temperature: 0.9
Max Tokens: 3000
Style: Casual & Friendly
System Prompt: "You are a creative partner for Life Ink. 
Suggest innovative ideas and design inspirations."
```

## Keyboard Shortcuts

While using the AI Assistant:
- **Enter**: Send message
- **Shift + Enter**: New line in message
- **Esc**: Close settings panel

## Tips for Best Results

1. **Be Specific**: "Add a hero section with dark background" vs "Make the page better"
2. **Use Context**: The AI knows which page/section you're viewing
3. **Ask Follow-ups**: Build on previous answers for deeper understanding
4. **Try Quick Actions**: Use the preset quick action buttons for common tasks
5. **Experiment with Temperature**: Lower for factual info, higher for creative suggestions

## Coming Soon

- **Chat History Export**: Save conversations as markdown or PDF
- **Custom Quick Actions**: Create your own preset prompts
- **Multi-language Support**: Chat in your preferred language
- **Voice Input/Output**: Talk to your AI assistant
- **Collaboration Mode**: Share AI conversations with team members

## Need Help?

If you encounter issues or have questions:
1. Check the AI Assistant's built-in help by asking "How do I..."
2. Review this documentation
3. Test connection with the "Test Connection" button
4. Check server logs for detailed error messages
