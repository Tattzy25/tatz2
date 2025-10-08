# Widget Resize Guide

## How to Resize Widgets

There are now **TWO ways** to resize widgets:

### Method 1: Manual Drag-to-Resize (NEW!)

1. **Hover over any widget**
   - Resize handles appear on the right edge, bottom edge, and bottom-right corner
   - Handles are semi-transparent but become visible on hover

2. **Drag from the resize handle**
   - **Right edge**: Resize width only
   - **Bottom edge**: Resize height only
   - **Bottom-right corner**: Resize both width and height simultaneously

3. **Release to apply**
   - Widget saves new dimensions automatically
   - Toast notification confirms: "Widget resized"
   - Changes persist in localStorage

### Method 2: Preset Sizes (Original)

1. **Click the 3-dot menu** on any widget
2. **Select "Resize"** from the dropdown
3. **Choose a preset size:**
   - **Small** - Compact, single column (300x200px default)
   - **Medium** - Double width (400x300px default)
   - **Large** - Triple width (600x400px default)
   - **Full Width** - Spans entire width (1200x400px default)

## Visual Feedback

### Resize Handles
- **Appearance**: Invisible by default, visible on hover
- **Locations**: Right, bottom, and bottom-right corner
- **Cursor Changes**:
  - `↔` Left-right arrows (horizontal resize)
  - `↕` Up-down arrows (vertical resize)
  - `↘` Diagonal arrows (both dimensions)

### During Resize
- Widget border becomes visible
- Real-time size adjustment
- Respects minimum/maximum constraints

### After Resize
- Toast notification appears
- Auto-saves after 1 second
- Other widgets reflow accordingly

## Size Constraints

### Minimum Size
- **Width**: 200px
- **Height**: 150px
- Prevents widgets from becoming unusably small

### Maximum Size
- **Width**: 1200px
- **Height**: No limit (grows with content)

### Best Practices
- **Stat cards**: 250-400px wide, 180-250px tall
- **Charts**: 400-800px wide, 300-500px tall
- **Full-width charts**: 1000-1200px wide, 400-600px tall

## Common Scenarios

### Make a Stat Card Bigger
```
1. Hover over the stat card
2. Drag from bottom-right corner
3. Expand to desired size (e.g., 350x220px)
4. Release to save
```

### Create a Wide Chart
```
1. Hover over the chart widget
2. Drag from right edge
3. Expand width to 700-800px
4. Keep height at 350-400px
```

### Perfect Square Widget
```
1. Note the current dimensions (shown in config dialog)
2. Drag from bottom-right corner
3. Adjust until width = height
4. Example: 400x400px for a square chart
```

## Tips for Best Results

### 1. Use Grid Layout Wisely
Widgets now use flex-wrap instead of strict grid, so:
- Manual sizes work alongside preset sizes
- Widgets flow naturally based on their dimensions
- Larger widgets push smaller ones to next row

### 2. Combine Both Methods
```
Step 1: Use preset "Large" size (quick)
Step 2: Fine-tune with drag handles (precise)
Result: Perfect custom size
```

### 3. Check Responsiveness
After resizing:
- Test on different screen sizes
- Widgets adapt to mobile automatically
- Consider using presets for mobile-first design

### 4. Save Often
- Manual saves: Click "Save Layout" button
- Auto-saves: Happens every 1 second
- Backup: Export your layout (coming soon)

## Keyboard Shortcuts (Coming Soon)

Planned features:
- Hold `Shift` while dragging = snap to 50px increments
- Hold `Alt` = resize from center
- Arrow keys = nudge size by 10px
- `Ctrl+Z` = undo resize

## Troubleshooting

### Problem: Resize handles not visible
**Solution:**
- Make sure you're hovering directly over the widget
- Handles appear only on hover (group-hover effect)
- Check that widget has `group` className

### Problem: Can't resize smaller than expected
**Solution:**
- Minimum constraints: 200px wide, 150px tall
- This prevents widgets from breaking
- Use the 3-dot menu → Remove if too large

### Problem: Widget snaps back after resize
**Solution:**
- Wait for auto-save (1 second)
- Look for "Widget resized" toast
- Manually click "Save Layout" if needed

### Problem: Other widgets look weird after resize
**Solution:**
- Flex-wrap layout adjusts automatically
- Refresh page to see final layout
- Use "Reset" button if layout breaks

### Problem: Chart doesn't fit new size
**Solution:**
- Charts use Recharts responsive container
- They adapt to parent dimensions
- May need to refresh chart after resize

## Data Persistence

### What Gets Saved
```json
{
  "id": "widget-123",
  "dimensions": {
    "width": 450,    // Your custom width
    "height": 280    // Your custom height
  }
}
```

### Where It's Saved
- **localStorage** key: `dashboard-widgets`
- **Auto-save**: Every 1 second after change
- **Manual save**: "Save Layout" button

### Backup Your Layout
```javascript
// Get your layout
const layout = localStorage.getItem('dashboard-widgets');

// Copy to clipboard
console.log(layout);

// Restore later
localStorage.setItem('dashboard-widgets', yourBackup);
```

## Comparison: Manual vs Preset Resize

| Feature | Manual Drag | Preset Sizes |
|---------|-------------|--------------|
| **Precision** | Exact pixel control | Fixed options |
| **Speed** | Slower (requires dragging) | Faster (one click) |
| **Flexibility** | Any size within constraints | 4 preset sizes only |
| **Use Case** | Fine-tuning, custom layouts | Quick setup, consistency |
| **Learning Curve** | Intuitive (drag & drop) | Simple (menu select) |

**Recommendation**: Use presets first, then fine-tune with manual resize!

## Advanced Tips

### 1. Create Custom Widget Layouts
```
Row 1: 3 small stats (300px each) = 900px total
Row 2: 1 large chart (700px) + 1 medium stat (350px)
Row 3: 1 full-width chart (1200px)
```

### 2. Maintain Aspect Ratios
For charts, keep these ratios:
- **16:9** - Wide charts (800x450px)
- **4:3** - Standard charts (600x450px)
- **1:1** - Square charts (400x400px)

### 3. Responsive Breakpoints
Consider these screen sizes:
- **Desktop**: 1200px+ (use large sizes)
- **Tablet**: 768-1199px (use medium sizes)
- **Mobile**: <768px (all widgets stack)

### 4. Performance Optimization
- Don't make widgets unnecessarily large
- Charts with huge dimensions = slower rendering
- Keep most widgets under 800px wide

## Future Enhancements

### Planned Features
- [ ] **Snap to grid** - Align widgets perfectly
- [ ] **Aspect ratio lock** - Maintain proportions
- [ ] **Copy size** - Apply one widget's size to another
- [ ] **Size templates** - Save favorite sizes
- [ ] **Undo/redo** - Revert resize changes
- [ ] **Size inspector** - See exact dimensions while dragging

### Wishlist
- [ ] Resize multiple widgets at once
- [ ] Proportional resize (all widgets scale together)
- [ ] Mobile-specific sizes
- [ ] Collision detection (prevent overlaps)

## Related Documentation

- **Drag & Drop Guide** - `/docs/DRAG_DROP_GUIDE.md`
- **Dashboard Guide** - `/docs/DASHBOARD_GUIDE.md`
- **Data Sources** - Configure widget data connections

---

**Last Updated:** October 7, 2025  
**Version:** 2.0 (Manual Resize Added)  
**Component:** DashboardGrid.tsx with re-resizable
