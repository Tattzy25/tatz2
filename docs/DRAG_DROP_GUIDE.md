# Drag & Drop Guide - Dashboard Widgets

## How to Reorder Widgets

### Step-by-Step Instructions

1. **Hover over any widget card**
   - A grip icon (☰) will appear on the left side of the card
   - The icon has an accent color background (teal/cyan)

2. **Click and hold the grip icon**
   - The card will become semi-transparent (30% opacity)
   - This shows you're actively dragging it

3. **Drag to the desired position**
   - Move your mouse to where you want the widget
   - As you hover over other widgets, they'll scale up slightly
   - A pulsing accent border shows where the widget will drop

4. **Release to drop**
   - The widget moves to the new position
   - You'll see a success toast: "Widget repositioned"
   - Changes auto-save after 1 second

## Visual Feedback

### During Drag
- **Dragged widget**: 30% opacity (semi-transparent)
- **Drop target**: Scales to 105% size, accent border pulses
- **Grip icon**: Bright accent color when hovering

### After Drop
- **Toast notification**: "Widget repositioned"
- **Auto-save**: Background save to localStorage
- **Grid reflow**: Widgets automatically adjust positions

## Tips for Best Results

### 1. Use the Grip Icon
❌ **Don't** try to drag the card itself  
✅ **Do** click the grip icon (☰) on the left

The grip icon only appears when you hover over a widget, making it clear where to click.

### 2. Watch for Visual Feedback
- **Transparent card** = You're dragging successfully
- **Scaled-up card with border** = Valid drop zone
- **No feedback** = Not dragging correctly (use grip icon)

### 3. Grid-Based Layout
Widgets snap to the grid automatically. You can't position them pixel-perfect, but they'll always align properly.

### 4. Different Sized Widgets
- **Small** widgets (1 column) can go anywhere
- **Medium** widgets (2 columns) need more space
- **Large** widgets (3 columns) need even more space
- **Full Width** widgets always span the entire row

The grid adjusts automatically based on screen size:
- Mobile: 1 column (all widgets stack)
- Tablet: 2 columns
- Desktop: 4 columns

## Common Scenarios

### Moving a Small Widget Up
```
Before:              After:
[1] [2] [3] [4]     [2] [1] [3] [4]
[5] [6] [7] [8]     [5] [6] [7] [8]

1. Hover widget [2]
2. Click grip icon
3. Drag left (hover [1])
4. Drop (border appears on [1])
```

### Moving a Widget Down
```
Before:              After:
[1] [2] [3] [4]     [2] [3] [4] [5]
[5] [6] [7] [8]     [1] [6] [7] [8]

1. Hover widget [1]
2. Click grip icon
3. Drag down (hover [5])
4. Drop (border appears on [5])
```

### Reorganizing Multiple Widgets
Want to rearrange several widgets? Do them one at a time:
1. Move first widget to desired position
2. Wait for auto-save toast
3. Move next widget
4. Repeat

Each move saves automatically, so you can't lose your changes.

## Troubleshooting

### Problem: Grip icon doesn't appear
**Solution:**
- Make sure you're hovering directly over the widget card
- The icon appears on the left side, outside the card slightly
- Try moving your mouse slowly over the card

### Problem: Widget won't drag
**Solution:**
- Click and **hold** the grip icon (don't just click)
- Make sure you're clicking the grip icon, not the card
- Check that the card becomes transparent when dragging

### Problem: Widget snaps back to original position
**Solution:**
- Make sure you drop on another widget (with the accent border)
- Don't drop in empty space
- Ensure you see the drop indicator (pulsing border) before releasing

### Problem: Changes don't save
**Solution:**
- Wait 1 second after dropping (auto-save delay)
- Look for "Widget repositioned" toast
- Manually click "Save Layout" button for immediate save
- Check browser console for localStorage errors

### Problem: Grid looks weird after dropping
**Solution:**
- This can happen with mixed widget sizes
- Try the "Reset" button to restore default layout
- Refresh the page to see the saved layout
- Resize widgets to better fit the grid

## Keyboard Shortcuts

Currently, drag and drop requires mouse/touch. Keyboard support coming soon:
- [ ] Arrow keys to move selected widget
- [ ] Enter to "pick up" widget
- [ ] Escape to cancel drag
- [ ] Tab to select widgets

## Mobile/Touch Support

On mobile devices:
1. **Tap and hold** the grip icon
2. **Drag** with your finger
3. **Lift finger** to drop

Touch feedback:
- Haptic feedback on drag start (if supported)
- Visual feedback same as desktop
- May need to disable page scrolling while dragging

## Technical Details

### How It Works
1. **HTML5 Drag & Drop API** - Native browser support
2. **React State Management** - Tracks drag/drop indices
3. **Array Manipulation** - Reorders widget array
4. **LocalStorage Persistence** - Auto-saves after 1 second
5. **CSS Transitions** - Smooth visual feedback

### State Flow
```
1. onDragStart → Set draggedIndex
2. onDragOver → Set dragOverIndex (show feedback)
3. onDrop → Reorder array, update state
4. onDragEnd → Clear indices
5. useEffect → Auto-save to localStorage
```

### Performance
- **Lightweight**: No heavy drag libraries
- **60fps**: CSS transforms for smooth animation
- **Debounced**: Auto-save prevents excessive writes
- **Optimized**: Only re-renders affected widgets

## Comparison with Alternatives

### Why Not react-beautiful-dnd?
- Adds 50kb+ to bundle size
- Overkill for simple reordering
- Native API is more performant

### Why Not react-dnd?
- Complex setup for simple use case
- More code to maintain
- Native API works great here

### Why Not Sortable.js?
- Non-React library
- Harder to integrate with React state
- Native API is simpler

### Our Approach: Native HTML5
✅ Zero dependencies  
✅ Smaller bundle size  
✅ Better performance  
✅ Works everywhere  
✅ Easy to customize  

## Future Enhancements

### Planned Features
- [ ] **Multi-select** - Drag multiple widgets at once
- [ ] **Snap to grid** - Precise alignment guides
- [ ] **Undo/Redo** - Revert layout changes
- [ ] **Layout templates** - Save/load preset layouts
- [ ] **Copy/Duplicate** - Clone widgets quickly
- [ ] **Keyboard navigation** - Full keyboard support
- [ ] **Animation** - Smooth reordering animation
- [ ] **Touch improvements** - Better mobile experience

### Wishlist
- [ ] Drag to resize (instead of dropdown menu)
- [ ] Nested drag groups (widget containers)
- [ ] Drag from widget library to dashboard
- [ ] Cross-page widget dragging
- [ ] Collaborative editing (multiple users)

## Examples

### Example 1: Move Revenue Widget to Top
```
Goal: Make "Revenue" the first widget

1. Find the "Revenue" widget (shows $45,231)
2. Hover over it → Grip icon appears
3. Click and hold the grip icon
4. Drag to the first position (top-left)
5. Drop when you see the accent border
6. Success! Widget is now first
```

### Example 2: Group Related Widgets
```
Goal: Put all stat cards together

Current layout:
[Stat1] [Chart1] [Stat2] [Chart2]
[Stat3] [Stat4] [Chart3] [Chart4]

Desired layout:
[Stat1] [Stat2] [Stat3] [Stat4]
[Chart1] [Chart2] [Chart3] [Chart4]

Steps:
1. Drag Stat2 next to Stat1
2. Drag Stat3 next to Stat2
3. Drag Stat4 next to Stat3
4. Charts automatically move down
```

### Example 3: Featured Chart
```
Goal: Make one chart full-width at top

1. Resize chart to "Full Width" (3-dot menu)
2. Drag to top position
3. Chart spans entire row
4. Other widgets flow below
```

## Related Documentation

- **Dashboard Guide** - `/docs/DASHBOARD_GUIDE.md`
- **Widget Configuration** - `/docs/DASHBOARD_GUIDE.md#connecting-real-data`
- **Admin Architecture** - `/docs/ADMIN_ARCHITECTURE.md`

## Support

Having issues with drag and drop?
1. Check this guide first
2. Look for console errors
3. Try the "Reset" button
4. Refresh the page
5. Clear localStorage and start fresh

---

**Last Updated:** October 7, 2025  
**Version:** 1.0  
**Component:** DashboardGrid.tsx
