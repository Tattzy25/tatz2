# Admin Panel Quick Reference Card

## 🎯 Quick Navigation

| Tab | Purpose | Key Actions |
|-----|---------|-------------|
| **Dashboard** | Analytics & widgets | Add widgets, view stats |
| **Content** | Manage pages & sections | Add/edit/delete sections, upload images |
| **Media** | Image library | Upload, organize, track usage |
| **Generators** | Configure creators | Edit generator settings |
| **Database** | View tables | Manage data |
| **Users** | User management | View, edit users |
| **Orders** | E-commerce | Track orders, update status |
| **Settings** | Global config | Colors, fonts, site settings |

---

## 📝 Common Tasks

### Add a Section
1. **Content** tab → Select page
2. Click **+ Add Section**
3. Choose template
4. Customize fields
5. Click **Save**

### Upload Image
**Option A: Media Library**
1. **Media** tab
2. Click **Add Image**
3. Enter URL
4. Click Add

**Option B: Section Background**
1. **Content** tab → Expand section
2. **Section Settings** card
3. Toggle **Background Image** ON
4. Enter URL → Add

### Adjust Section Height
1. Expand section
2. Find **Section Settings**
3. Drag **Height slider** (100-1200px)
4. Or click preset (Small/Medium/Large)
5. Click **Save Settings**

### Change Colors
**Per Section**:
1. Expand section → **Section Settings**
2. Use **Background Color** picker
3. Or enter hex code
4. Save

**Global**:
1. **Settings** tab
2. Edit **Primary Color** or **Background Color**
3. Click **Save Global Settings**

### Reorder Sections
1. **Content** tab → Select page
2. **Drag** section by the grip icon (⋮⋮)
3. Drop in new position
4. Auto-saves order

---

## 🤖 AI Assistant Commands

### Quick Prompts
- "How do I add a section?"
- "Show me image upload steps"
- "Adjust section height"
- "View documentation"

### Context-Aware
The AI knows:
- Which tab you're on
- Which page you're editing
- Which section is open

Just ask naturally!

---

## 🎨 Section Settings

| Setting | Range | Purpose |
|---------|-------|---------|
| **Height** | 100-1200px or Auto | Section vertical size |
| **Padding** | 0-200px | Internal spacing |
| **BG Color** | Hex or keyword | Background color |
| **BG Image** | URL | Background image |

**Presets Available**:
- Height: Auto, Small (400px), Medium (600px), Large (800px)
- Padding: None (0), Small (32px), Medium (64px), Large (96px)
- Color: Transparent, Dark (#0C0C0D), Card (#1a1a1b)

---

## 🖼️ Image Field Types

| Type | Use Case | How It Works |
|------|----------|--------------|
| **Single Image** | Hero image, logo | One image per field |
| **Image Gallery** | Portfolio, showcase | Multiple images |
| **Background** | Section backgrounds | Full-width behind content |

---

## ⌨️ Keyboard Shortcuts (Future)

| Shortcut | Action |
|----------|--------|
| `Cmd/Ctrl + S` | Save current section |
| `Cmd/Ctrl + Z` | Undo |
| `Cmd/Ctrl + Shift + Z` | Redo |
| `Esc` | Close modal/chat |
| `/` | Focus search |

*(Not yet implemented - see /docs/ADMIN_ENHANCEMENTS.md)*

---

## 🎨 Brand Colors

| Color | Hex | Usage |
|-------|-----|-------|
| **Teal/Cyan** | `#57f1d6` | Primary, accent, CTA buttons |
| **Dark** | `#0C0C0D` | Background |
| **Card** | `#1a1a1b` | Card backgrounds |
| **Muted** | `#2a2a2b` | Subtle elements |

---

## 📚 Documentation Map

| File | Topic |
|------|-------|
| `ADMIN_ARCHITECTURE.md` | System structure |
| `IMAGE_SECTION_MANAGEMENT.md` | Images & layout |
| `ADMIN_ENHANCEMENTS.md` | Future features (20+ ideas) |
| `AI_ASSISTANT_MCP.md` | Chatbot integration |
| `ADMIN_HELP_SYSTEM.md` | Using help features |
| `generators/*.md` | 10 generator docs |

---

## 🔧 Troubleshooting

### Section Won't Save
- Check all required fields filled
- Ensure valid image URLs (https://...)
- Toggle section ON
- Hard refresh browser

### Image Not Loading
- Verify URL is correct and accessible
- Check image is public (not private link)
- Try different image host
- Use Media Library to test

### Layout Looks Wrong
- Check height isn't set to 0
- Verify padding values
- Toggle section on/off
- Clear browser cache

### Can't Find Feature
- Ask AI Assistant
- Check relevant documentation
- Look in Settings tab for global options

---

## 💡 Pro Tips

1. **Use Media Library**: Central place for all images, tracks usage
2. **Drag to Reorder**: Fastest way to reorganize sections
3. **Toggle Instead of Delete**: Disable sections to hide without losing data
4. **Ask AI First**: Faster than searching docs
5. **Save Often**: Each section saves independently
6. **Preview Changes**: View Site button (top right)
7. **Start with Templates**: Faster than building from scratch
8. **Name Sections Clearly**: Easier to find later

---

## 🚨 Important Notes

### What Saves Automatically
- Section order (drag & drop)
- Widget additions/removals
- Dashboard layout

### What Needs Manual Save
- Section content fields
- Section settings (height, padding, etc.)
- Global settings
- Header/footer changes

### Safety
- No undo yet - be careful deleting
- Export backups regularly (future feature)
- Test changes before publishing
- Use toggle to hide vs delete

---

## 🎯 Daily Workflow

**Morning Check**:
1. Dashboard → Review analytics
2. Users → Check new signups
3. Orders → Process overnight orders

**Content Updates**:
1. Content → Select page
2. Expand section to edit
3. Update text/images
4. Save section
5. Preview on site

**Image Management**:
1. Media → Add new images
2. Delete unused images
3. Copy URLs for sections
4. Check usage badges

**Weekly Tasks**:
1. Settings → Review global colors
2. Database → Check table sizes
3. Generators → Update configs
4. Ask AI for optimization tips

---

## 📱 Mobile Admin (Future)

Currently desktop-optimized. Mobile admin panel coming soon.

For now:
- Use tablet (landscape) minimum
- Or desktop/laptop for best experience

---

## 🎉 Getting Started Checklist

First Time Setup:
- [ ] Review all tabs
- [ ] Add first section to home page
- [ ] Upload images to Media Library
- [ ] Customize brand colors (Settings)
- [ ] Test each generator
- [ ] Ask AI Assistant a question
- [ ] Preview site (View Site button)
- [ ] Configure SEO settings (Settings)
- [ ] Set up site location (Los Angeles, CA)
- [ ] Save all changes

---

## 🆘 Need Help?

1. **AI Assistant**: Click chat bubble (bottom-right)
2. **Tooltips**: Hover over (?) icons
3. **Documentation**: `/docs/` folder
4. **Context Menu**: Right-click sections (future)
5. **Support**: Ask in chat if confused

---

## 🚀 Next Steps

After mastering basics:
1. Explore advanced section settings
2. Create custom templates
3. Set up A/B testing (future)
4. Configure SEO per page
5. Connect MCP for AI Assistant
6. Add analytics integration

See `/docs/ADMIN_ENHANCEMENTS.md` for full roadmap!

---

**Print this card and keep it handy!** 📌

Or bookmark this file: `/docs/ADMIN_QUICK_REFERENCE.md`
