# 🚀 Quick Start: Level 1000 CMS

## Getting Started

Access the admin panel by navigating to `/admin` or clicking the admin link in your app.

## First Steps

### 1. **Customize Your Theme** (2 minutes)
1. Click **Theme Studio** in the sidebar
2. Turn on **Live Preview**
3. Play with colors using the color pickers
4. Adjust font sizes with sliders
5. Enable/disable glass effects
6. Click **Export** to save a backup

**Pro Tip:** Use the Palette icon to copy your brand colors quickly!

---

### 2. **Update Site Info** (3 minutes)
1. Click **Global Settings**
2. Go to **Site Info** tab
3. Update name, tagline, description
4. Add your contact info (email, phone, address)
5. Go to **Social** tab
6. Add your Instagram, TikTok, Discord links
7. Go to **Branding** tab
8. Update logo URLs

---

### 3. **Create Your First Generator** (5 minutes)
1. Click **Creator Studio**
2. Click **New Generator**
3. Name it (e.g., "Custom Style Tattoo")
4. Write a description
5. Go to **Input Fields** tab
6. Click **Add Field**
7. Add fields like:
   - "Style Preference" (select dropdown)
   - "Design Description" (textarea)
   - "Size" (slider)
8. Go to **AI Prompts** tab
9. Set your prompt: "Create a {style} tattoo based on: {description}"
10. Set pricing and limits
11. Enable the generator

---

### 4. **Write Your First Blog Post** (5 minutes)
1. Click **Blog Manager**
2. Click **New Post**
3. Add a catchy title
4. Write your content
5. Add tags (e.g., "inspiration, tribal, minimalist")
6. Choose a category
7. Toggle **Published** to ON
8. Save

---

### 5. **Add Your First Product** (3 minutes)
1. Click **Product Manager**
2. Click **New Product**
3. Add product name and description
4. Set price
5. Add product image URLs
6. Set inventory count
7. Mark as **In Stock**
8. Save

---

### 6. **Edit Homepage Content** (3 minutes)
1. Click **Page Content**
2. Select **Home** page
3. Click **Content** tab
4. Expand the **hero** section
5. Edit the title and subtitle
6. Update the CTA button text
7. Go to **SEO & Meta** tab
8. Update page title and description

---

### 7. **Customize Navigation** (2 minutes)
1. Click **Navigation**
2. Select **Header Menu**
3. Drag items to reorder
4. Click **Add Item** to add new links
5. Edit existing items
6. Add icons (optional)
7. Select **Footer Menu**
8. Repeat the process

---

## Power User Tips

### 🎨 Theme Management
- **Export your theme** before making big changes
- **Test colors** with live preview enabled
- **Use rgba()** for transparent colors
- **Reset to defaults** if something breaks

### 🎯 Generator Tips
- **Start simple** - add more fields later
- **Use variables** in prompts: `{fieldName}`
- **Test locally** before enabling
- **Duplicate generators** to create variations
- **Group similar generators** with consistent branding

### 📝 Content Strategy
- **Draft first** - publish when ready
- **Use categories** to organize content
- **Add tags** for discoverability
- **Featured images** boost engagement
- **SEO matters** - fill out meta descriptions

### 🛍️ Product Management
- **High-quality images** convert better
- **Clear descriptions** reduce returns
- **Sale prices** drive urgency
- **Track inventory** to avoid overselling
- **Use tags** for product filtering

### 📐 Navigation Design
- **Keep it simple** - 5-7 top-level items max
- **Group related pages** in dropdowns
- **Use icons** for visual interest
- **Test on mobile** - it matters!

---

## Common Tasks

### Export Everything
1. Go to any content section
2. Look for **Export** button
3. Save the JSON file
4. Store safely as backup

### Import Configuration
1. Get your JSON file ready
2. Find **Import** button
3. Select your file
4. Confirm import

### Reset to Defaults
⚠️ **Warning: This deletes all custom content!**
1. Open browser console (F12)
2. Type: `localStorage.removeItem('lifeink_content_store')`
3. Refresh the page

### Batch Operations
**Want to update multiple generators at once?**
1. Export current generators
2. Edit the JSON file
3. Import back in

---

## Keyboard Shortcuts

While we don't have custom shortcuts (yet), browser defaults work:
- `Ctrl/Cmd + S` - Often triggers save in forms
- `Ctrl/Cmd + F` - Find in page
- `Tab` - Navigate between fields
- `Enter` - Submit forms
- `Esc` - Close dialogs

---

## Troubleshooting

### "My changes aren't saving!"
- Check browser console for errors
- Make sure localStorage isn't full
- Try exporting, clearing cache, then importing

### "Everything disappeared!"
- localStorage might have been cleared
- Check if you have an export backup
- Use the reset function to get defaults back

### "Live preview isn't working!"
- Toggle it off and on again
- Check if changes are being saved
- Refresh the page

### "Colors look wrong!"
- Use # format or rgba() format
- Check if values are valid hex codes
- Reset theme to see defaults

---

## Best Practices

### Content Organization
1. **Plan first** - sketch out your structure
2. **Be consistent** - use same formatting
3. **Use categories** - don't let content become chaos
4. **Regular backups** - export weekly
5. **Test changes** - preview before publishing

### Performance
1. **Optimize images** - use compressed formats
2. **Limit variations** - don't generate 10 at once
3. **Clean up unused** - delete old drafts
4. **Keep it simple** - fewer generators = faster site

### Maintenance
1. **Weekly review** - check analytics, update content
2. **Monthly cleanup** - remove outdated posts/products
3. **Quarterly audit** - review all generators
4. **Regular backups** - export configuration

---

## Next Steps

Once you're comfortable with the basics:

1. **Advanced Generators**
   - Add conditional fields
   - Create complex prompt templates
   - Set up pricing tiers

2. **SEO Optimization**
   - Research keywords
   - Optimize all page titles
   - Add OG images

3. **Content Strategy**
   - Create content calendar
   - Write 10+ blog posts
   - Build product catalog

4. **Brand Consistency**
   - Lock in your color palette
   - Create design guidelines
   - Document your style

5. **Analytics**
   - Track what's working
   - A/B test generators
   - Monitor user behavior

---

## Support Resources

### Documentation
- [LEVEL_1000_CONTENT_SYSTEM.md](./LEVEL_1000_CONTENT_SYSTEM.md) - Full documentation
- [ADMIN_QUICK_REFERENCE.md](./ADMIN_QUICK_REFERENCE.md) - Command reference
- [GETTING_STARTED.md](./GETTING_STARTED.md) - Project setup

### Components
- All content components are in `/components/content/`
- Type definitions in `/types/content.ts`
- Storage utility in `/utils/contentStore.ts`

### Need Help?
- Check browser console for errors
- Review type definitions
- Look at default data in contentStore.ts
- Test with exported JSON

---

## Pro Tips from the Trenches

1. **Always export before major changes** - You can't undo localStorage
2. **Use descriptive IDs** - Makes JSON editing easier
3. **Keep generators focused** - One thing well > many things poorly
4. **Test prompts thoroughly** - Garbage in = garbage out
5. **Mobile first** - Most users are on phones
6. **Images matter** - Quality visuals convert
7. **Speed counts** - Don't overload with features
8. **SEO is ongoing** - Not a one-time thing
9. **Content is king** - Build valuable stuff
10. **Have fun** - This is YOUR platform!

---

## You Got This! 💪

The Level 1000 CMS gives you complete control. No limits. No coding required. Just build.

**Questions?** Check the docs.
**Stuck?** Export and review your JSON.
**Want more?** Add Supabase for backend power.

Now go make something awesome! 🚀

---

**Remember:** Los Angeles vibes - casual, edgy, creative. Don't be boring.
