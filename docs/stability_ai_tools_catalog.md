# Stability AI Tools Catalog & Integration Plan

## Overview
Complete catalog of Stability AI API tools for integration into Life Ink backend.

**Base URL:** `https://api.stability.ai`
**Authentication:** Bearer token in `authorization` header
**Rate Limit:** 150 requests per 10 seconds

---

## 1. GENERATION TOOLS

### SD 3.5 Models
**Endpoint:** `/v2beta/stable-image/generate/sd3`

| Model | Credits | Best For | Speed |
|-------|---------|----------|-------|
| `sd3.5-large` | 6.5 | Professional quality, 1MP output | Slow |
| `sd3.5-large-turbo` | 4 | High-quality, 4-step generation | Fast |
| `sd3.5-medium` | 3.5 | Balanced quality/performance | Medium |
| `sd3.5-flash` | 2.5 | Quick iterations, 4-step | Very Fast |

**Modes:**
- **Text-to-Image:** `prompt` only
- **Image-to-Image:** `prompt` + `image` + `strength`

**Key Parameters:**
- `prompt` (required): 1-10,000 chars
- `aspect_ratio`: 16:9, 1:1, 21:9, 2:3, 3:2, 4:5, 5:4, 9:16, 9:21
- `negative_prompt`: What to avoid
- `cfg_scale`: 1-10 (prompt adherence)
- `seed`: 0-4294967294
- `style_preset`: 3d-model, anime, cinematic, comic-book, etc.
- `output_format`: jpeg, png, webp

---

## 2. UPSCALE TOOLS

### 2.1 Conservative Upscaler
**Endpoint:** `/v2beta/stable-image/upscale/conservative`
**Credits:** 40 per generation
**Purpose:** Minimal alterations, preserve details

**Input:** 64x64 to 1MP → **Output:** 4MP

**Parameters:**
- `image` (required)
- `prompt` (required)
- `creativity`: 0.2-0.5 (default 0.35)
- `negative_prompt`
- `seed`
- `output_format`

### 2.2 Creative Upscaler (Async)
**Endpoint:** `/v2beta/stable-image/upscale/creative`
**Credits:** 60 per generation
**Purpose:** Enhance degraded images with creative reimagining

**Input:** 64x64 to 1MP → **Output:** 4MP

**Parameters:**
- `image` (required)
- `prompt` (required)
- `creativity`: 0.1-0.5 (default 0.3)
- `style_preset`
- `negative_prompt`
- `seed`
- `output_format`

**Note:** Returns generation ID, poll results at `/v2beta/stable-image/results/{id}`

### 2.3 Fast Upscaler
**Endpoint:** `/v2beta/stable-image/upscale/fast`
**Credits:** 2 per generation
**Purpose:** Quick 4x upscale (~1 second)

**Input:** 32-1536px per side → **Output:** 4x resolution (max 16MP)

**Parameters:**
- `image` (required)
- `output_format`

---

## 3. EDIT TOOLS

### 3.1 Erase
**Endpoint:** `/v2beta/stable-image/edit/erase`
**Credits:** 5 per generation
**Purpose:** Remove unwanted objects

**Parameters:**
- `image` (required)
- `mask` (optional, or use alpha channel)
- `grow_mask`: 0-20 pixels (default 5)
- `seed`
- `output_format`

### 3.2 Inpaint
**Endpoint:** `/v2beta/stable-image/edit/inpaint`
**Credits:** 5 per generation
**Purpose:** Fill/replace areas with new content

**Parameters:**
- `image` (required)
- `prompt` (required)
- `mask` (optional, or use alpha channel)
- `negative_prompt`
- `grow_mask`: 0-100 pixels (default 5)
- `seed`
- `output_format`
- `style_preset`

### 3.3 Outpaint
**Endpoint:** `/v2beta/stable-image/edit/outpaint`
**Credits:** 4 per generation
**Purpose:** Expand image in any direction

**Parameters:**
- `image` (required)
- `left`, `right`, `up`, `down`: 0-2000 pixels (at least one required)
- `prompt`
- `creativity`: 0-1 (default 0.5)
- `seed`
- `output_format`
- `style_preset`

### 3.4 Search and Replace
**Endpoint:** `/v2beta/stable-image/edit/search-and-replace`
**Credits:** 5 per generation
**Purpose:** Auto-segment and replace objects

**Parameters:**
- `image` (required)
- `prompt` (required): What to add
- `search_prompt` (required): What to replace
- `negative_prompt`
- `grow_mask`: 0-20 pixels (default 3)
- `seed`
- `output_format`
- `style_preset`

### 3.5 Search and Recolor
**Endpoint:** `/v2beta/stable-image/edit/search-and-recolor`
**Credits:** 5 per generation
**Purpose:** Change object colors via prompt

**Parameters:**
- `image` (required)
- `prompt` (required): Desired colors
- `select_prompt` (required): What to recolor
- `negative_prompt`
- `grow_mask`: 0-20 pixels (default 3)
- `seed`
- `output_format`
- `style_preset`

### 3.6 Remove Background
**Endpoint:** `/v2beta/stable-image/edit/remove-background`
**Credits:** 5 per generation
**Purpose:** Segment foreground, remove background

**Parameters:**
- `image` (required)
- `output_format`: png or webp

### 3.7 Replace Background and Relight (Async)
**Endpoint:** `/v2beta/stable-image/edit/replace-background-and-relight`
**Credits:** 8 per generation
**Purpose:** Swap backgrounds with lighting adjustments

**Parameters:**
- `subject_image` (required)
- `background_reference` or `background_prompt` (at least one required)
- `foreground_prompt`
- `negative_prompt`
- `preserve_original_subject`: 0-1 (default 0.6)
- `original_background_depth`: 0-1 (default 0.5)
- `keep_original_background`: true/false
- `light_source_direction`: above, below, left, right
- `light_reference` (image)
- `light_source_strength`: 0-1 (default 0.3)
- `seed`
- `output_format`

---

## 4. CONTROL TOOLS (ControlNet)

### 4.1 Sketch
**Endpoint:** `/v2beta/stable-image/control/sketch`
**Credits:** 5 per generation
**Purpose:** Upgrade sketches to refined outputs

**Parameters:**
- `image` (required): Sketch or edge image
- `prompt` (required)
- `control_strength`: 0-1 (default 0.7)
- `negative_prompt`
- `seed`
- `output_format`
- `style_preset`

**Output:** Matches input resolution

### 4.2 Structure
**Endpoint:** `/v2beta/stable-image/control/structure`
**Credits:** 5 per generation
**Purpose:** Maintain structure, change style

**Parameters:**
- `image` (required): Structure reference
- `prompt` (required)
- `control_strength`: 0-1 (default 0.7)
- `negative_prompt`
- `seed`
- `output_format`
- `style_preset`

**Output:** Matches input resolution

### 4.3 Style Guide
**Endpoint:** `/v2beta/stable-image/control/style`
**Credits:** 5 per generation
**Purpose:** Extract & apply style from reference

**Parameters:**
- `image` (required): Style reference
- `prompt` (required)
- `negative_prompt`
- `aspect_ratio`: 16:9, 1:1, etc.
- `fidelity`: 0-1 (default 0.5) - style similarity
- `seed`
- `output_format`
- `style_preset`

**Output:** 1MP, configurable aspect ratio

### 4.4 Style Transfer
**Endpoint:** `/v2beta/stable-image/control/style-transfer`
**Credits:** 8 per generation
**Purpose:** Transfer style between existing images

**Parameters:**
- `init_image` (required): Content to restyle
- `style_image` (required): Style source
- `prompt`
- `negative_prompt`
- `seed`
- `style_strength`: 0-1 (default 1)
- `composition_fidelity`: 0-1 (default 0.9)
- `change_strength`: 0.1-1 (default 0.9)
- `output_format`

**Output:** 1MP, matches init_image aspect ratio

---

## 5. ASYNC RESULTS

### Fetch Result
**Endpoint:** `/v2beta/stable-image/results/{id}`
**Method:** GET
**Purpose:** Poll async generation status

**Status Codes:**
- `202`: In progress (keep polling, wait 10s between requests)
- `200`: Complete (returns image)
- `404`: Not found or expired (24hr retention)

**Headers:**
- `authorization`: API key
- `accept`: `*/*` (bytes) or `application/json` (base64)

---

## INTEGRATION ARCHITECTURE

### Proposed Structure
```
app/ai/
├── clients/
│   ├── stability_client.py       # Base client with retry logic
│   ├── stability_generate.py     # SD 3.5 generation
│   ├── stability_upscale.py      # All upscale tools
│   ├── stability_edit.py         # All edit tools
│   ├── stability_control.py      # All control tools
│   └── stability_async.py        # Async result polling
├── orchestrator.py               # Main pipeline coordinator
├── workflows/
│   ├── life_story.py             # Workflow implementations
│   ├── couples.py
│   ├── career.py
│   ├── coverup.py
│   ├── extend.py
│   ├── swap.py
│   ├── font.py
│   ├── freestyle.py
│   ├── ideas.py
│   └── weird.py
└── utils/
    ├── prompt_builder.py
    ├── image_processor.py
    └── conditional_logic.py
```

### Tool Categories by Use Case

**Life Ink Core Workflows:**
1. **Life Story** - Primary feature
2. **Couples** - Dual subject generation
3. **Career** - Professional themes
4. **Coverup** - Existing tattoo modification
5. **Extend** - Design expansion
6. **Swap** - Element replacement
7. **Font** - Text/lettering focus
8. **Freestyle** - Open-ended creative
9. **Ideas** - Inspiration/concepts
10. **Weird** - Experimental/unique

**Likely Tool Mappings:**
- Text-to-Image: SD 3.5 models
- Style variations: Control tools
- Refinement: Upscale + Edit tools
- Modifications: Edit tools (Inpaint, Replace, etc.)

---

## NEXT STEPS

1. ✅ Document all Stability AI tools (COMPLETE - Part 1)
2. ⏳ Receive Groq documentation
3. ⏳ Receive workflow specifications for 10 features
4. ⏳ Map tools to specific workflows
5. ⏳ Design conditional logic flows
6. ⏳ Implement base clients
7. ⏳ Build orchestrator
8. ⏳ Implement workflows
9. ⏳ Add error handling & retry logic
10. ⏳ Testing & optimization

---

## NOTES

- All async endpoints (Creative Upscaler, Replace Background) require polling
- Max request size: 10MiB
- Common image formats: JPEG, PNG, WebP
- Most tools output 1-4MP images
- Style presets available: 3d-model, analog-film, anime, cinematic, comic-book, digital-art, enhance, fantasy-art, isometric, line-art, low-poly, modeling-compound, neon-punk, origami, photographic, pixel-art, tile-texture

**Waiting for:**
- Part 2 of Stability AI docs (if any)
- Groq model specifications
- Feature workflow requirements
