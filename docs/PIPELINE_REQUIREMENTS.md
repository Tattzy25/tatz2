# Life Ink AI Pipeline - Requirements Analysis

## 📊 Information Received

### ✅ Part 1: Stability AI Complete Documentation
- **15+ Tools documented** in `docs/stability_ai_tools_catalog.md`
- All endpoints, parameters, credits costs catalogued
- Generation, Upscale, Edit, Control (ControlNet) tools

### ✅ Part 2: Frontend Documentation (Multiple Files)
Extensive frontend documentation reveals the system structure:

**10 Generator Types Confirmed:**
1. **Life Story** (`life-story`) - Personal journey narratives
2. **Freestyle** (`freestyle`) - Open-ended creative chat
3. **Couples** (`couples`) - Matching/complementary designs
4. **Career** (`career`) - Professional milestones
5. **Cover-Up** (`coverup`) - Transform old tattoos
6. **Extend** (`extend`) - Expand existing tattoos
7. **Font** (`font`) - Custom lettering
8. **Ideas** (`ideas`) - Brainstorming concepts
9. **Weird Shit** (`weird`) - Experimental/surreal
10. **Style Swap** (`swap`) - Style transformation

**Input Types Identified:**
- **Story Input** (Life Story, Career, Font) - Text-based narratives
- **Chat Interface** (Freestyle, Ideas, Weird) - Conversational
- **Image Upload** (Couples, Cover-Up, Extend, Swap) - 1-4 photo uploads

**Frontend Architecture:**
- React + TypeScript
- TailwindCSS v4
- Comprehensive state management
- Multiple specialized input cards already built:
  - `StoryInputCard.tsx`
  - `FreestyleChatCard.tsx`
  - `CouplesUploadCard.tsx`
  - `CoverupUploadCard.tsx`
  - `ExtendUploadCard.tsx`
  - `IdeasChatCard.tsx`
  - `WeirdChatCard.tsx`
  - `SwapUploadCard.tsx`

---

## 🎯 What I NOW Understand

### Your System Architecture
```
FRONTEND (React - Nearly Complete)
    ├── 10 Generator Pages with Input Cards
    ├── User Dashboard
    ├── Admin CMS Panel
    └── Community/Blog/Shop Pages

              ↓ (API calls to backend)

BACKEND (FastAPI - To Be Built)
    ├── REST API Endpoints
    ├── Authentication (JWT)
    ├── Database (Neon PostgreSQL - Already configured ✅)
    └── AI PIPELINE (To Be Built)
              ↓
         AI ORCHESTRATOR
              ├── Groq Integration (LLM for prompts)
              └── Stability AI Integration (Image generation)
```

### Your Current Database Status
- ✅ **Neon PostgreSQL**: Connected and working
- ✅ **106 tables**: Including all analytics/tracking
- ✅ **PostGIS enabled**: Geographic features ready
- ✅ **Core tables**: users, artists, designs, etc.
- ⚠️ **No RLS policies**: Expected (application-layer security)

### Your Backend Status
- ✅ **FastAPI server running**: Port 8000
- ✅ **Database connected**: Working
- ✅ **Basic routes**: Likely exist
- ⏳ **AI Integration**: To be built

---

## ⏳ STILL WAITING FOR

### Critical Information Needed:

#### 1. **Groq API Documentation/Specs**
What I need:
- Available models (e.g., llama-3.1-70b, mixtral, etc.)
- Endpoints and authentication
- Rate limits and costs
- Your use case for each model (which generator uses which model)

#### 2. **Workflow Specifications for Each Generator**
For EACH of the 10 generators, I need:

**Example Template:**
```markdown
## Life Story Generator Workflow

### Input:
- Story text (string)
- Keywords (array)
- Style preference (string)
- Mood (string)

### Pipeline Steps:
1. Groq LLM (Model: llama-3.1-70b)
   - Analyze story for themes
   - Extract symbolic elements
   - Generate detailed prompt
   
2. Stability AI (Model: sd3.5-large)
   - Generate 4 variations
   - Use Control: Structure if reference image
   - Apply style_preset based on user preference

3. Post-processing:
   - Upscale with Fast Upscaler
   - Remove background for stencil version
   - Save all variations to database

### Conditional Logic:
- IF style == "realistic" THEN use sd3.5-large
- IF style == "minimalist" THEN use sd3.5-flash
- IF has_reference_image THEN use Control: Structure
- IF mood == "dark" THEN add negative_prompt adjustments

### Output:
- 4 image variations (URLs)
- Primary image (best)
- Stencil version (background removed)
- Generation metadata
```

#### 3. **Your Notebook Tests**
- Show me working examples
- Actual API calls you've tested
- Response formats
- Error handling patterns

#### 4. **Conditional Logic Rules**
For each generator:
- When to use which Stability model (large vs medium vs flash)
- When to use which Groq model
- When to use ControlNet tools
- When to apply specific style_presets
- How to handle errors/retries

---

## 🎯 My Analysis So Far

### Common Pattern I See:
```
User Input → Groq (Prompt Engineering) → Stability AI (Image Gen) → Post-process → Save
```

### Likely Conditional Routing:

**By Style Preference:**
- `realistic/photographic` → sd3.5-large (best quality)
- `traditional/neo-traditional` → sd3.5-medium (balanced)
- `minimalist/geometric` → sd3.5-flash (clean, fast)
- `watercolor/abstract` → sd3.5-large-turbo (creative)

**By Generator Type:**
- **Text-based** (Life Story, Career, Font) → Direct text-to-image
- **Upload-based** (Couples, Cover-Up, Extend, Swap) → Image-to-image + inpaint/outpaint
- **Chat-based** (Freestyle, Ideas, Weird) → Multi-turn conversation → final generation

**ControlNet Usage:**
- **Sketch** → When user uploads hand-drawn sketch
- **Structure** → For Cover-Up (maintain structure, change style)
- **Style Transfer** → For Swap (apply new style to existing)
- **Inpaint** → For Extend (fill in new areas)

---

## 📋 Proposed Pipeline Architecture (DRAFT)

### Option A: Direct API Integration (Recommended)

```python
# FastAPI Backend Structure

app/ai/
├── orchestrator.py              # Main coordinator
│   └── class TattooOrchestrator:
│         - route_generator()    # Determines workflow
│         - execute_pipeline()   # Runs steps
│         - handle_errors()      # Error recovery
│
├── clients/
│   ├── groq_client.py          # Groq LLM wrapper
│   │   ├── analyze_story()
│   │   ├── build_prompt()
│   │   └── enhance_description()
│   │
│   └── stability_client.py     # Stability AI wrapper
│       ├── generate()          # SD 3.5 models
│       ├── upscale()           # 3 upscaler types
│       ├── edit()              # 7 edit tools
│       ├── control()           # 4 ControlNet tools
│       └── poll_async()        # Async result polling
│
├── workflows/
│   ├── base.py                 # Abstract base workflow
│   ├── life_story.py           # Story-specific pipeline
│   ├── couples.py              # Multi-image handling
│   ├── coverup.py              # Inpaint workflow
│   ├── extend.py               # Outpaint workflow
│   ├── swap.py                 # Style transfer
│   ├── font.py                 # Typography focus
│   ├── freestyle.py            # Chat-based
│   ├── ideas.py                # Brainstorm mode
│   ├── weird.py                # Experimental
│   └── career.py               # Professional focus
│
└── utils/
    ├── prompt_builder.py       # Dynamic prompt generation
    ├── image_processor.py      # Image prep/post-process
    ├── conditional_router.py   # Model selection logic
    ├── error_handler.py        # Retry/fallback
    └── cache_manager.py        # Response caching
```

### Key Components Needed:

**1. Orchestrator** - Routes requests to appropriate workflow
**2. Groq Client** - LLM for prompt engineering
**3. Stability Client** - All 15+ image generation tools
**4. Workflow Classes** - One per generator with specific logic
**5. Conditional Router** - Model selection based on user input
**6. Error Handler** - Retry logic, fallbacks, user feedback

---

## ❓ Questions for You

### High Priority:

1. **Groq Models**: Which models do you have access to? Which should be used for what?

2. **For Life Story Generator**: Can you describe the EXACT pipeline?
   ```
   User enters story → [What happens with Groq?] → [What happens with Stability?] → Result
   ```

3. **For Couples Generator**: How should it handle 2 separate images?
   ```
   User uploads 2 photos → [Groq analysis?] → [Stability merge?] → Result
   ```

4. **For Cover-Up**: What's the process?
   ```
   User uploads old tattoo → [Groq understands what to cover?] → [Stability inpaint?] → Result
   ```

5. **Conditional Rules**: When do you switch models?
   ```
   IF condition_X THEN use model_Y
   ```

---

## 📝 Next Steps (When You're Ready)

1. **Share remaining documentation/workflows**
2. **I'll create detailed pipeline blueprint** with:
   - Exact API call sequences
   - Conditional logic flow
   - Error handling strategy
   - Model routing rules
   
3. **Build the infrastructure**:
   - Groq client
   - Stability client  
   - Orchestrator
   - Workflows

4. **Implement & test**

---

## 💬 Ready When You Are!

I'm ready to receive:
- ✅ Your Groq documentation
- ✅ Workflow specifications
- ✅ Notebook tests
- ✅ Any other details

Then I'll design the **surgical, precise pipeline** you need! 🎯

**Status:** Analyzing requirements, waiting for workflow specs...
