# Dashboard Guide - Life Ink Admin Panel

## Overview
The Dashboard tab now features a fully interactive, customizable analytics interface with drag-and-drop, resizable widgets, data connections, and automatic persistence.

## 🎯 Key Features

### 1. **Drag & Drop Reordering**
- **Click and hold** any widget to start dragging
- **Drop** the widget in a new position to reorder
- Visual feedback shows which widget is being dragged (opacity changes)
- Changes are **automatically saved** every second

### 2. **Resizable Widgets**
- Click the **3-dot menu** (⋮) on any widget
- Select **"Change Size"** from the dropdown
- Choose from 4 size options:
  - **Small** - 1 column width (ideal for stats)
  - **Medium** - 2 columns width (good for charts)
  - **Large** - 3 columns width (great for detailed charts)
  - **Full Width** - Spans entire row (perfect for tables/dashboards)

### 3. **Data Connection**
- Click the **3-dot menu** → **"Configure"**
- Opens the Widget Configuration Dialog with 2 tabs:

#### General Tab
- Change widget title
- View widget type and dimensions
- See current size settings

#### Data Source Tab
Choose from 4 data source types:

**Mock Data (Demo)**
- Uses sample/demonstration data
- Perfect for testing and prototypes
- No configuration needed

**API Endpoint**
- Connect to any REST API
- Configure:
  - Endpoint URL (e.g., `https://api.example.com/stats`)
  - Request method (GET/POST)
  - Headers (for authentication)
- Test connection before saving

**Database Query**
- Query your connected database
- Select table/collection
- Write SQL or NoSQL queries
- Test query execution

**Custom JSON**
- Paste your own data structure
- Must match widget's expected format
- Great for static or imported data

### 4. **Auto-Save & Persistence**
- All changes save automatically every 1 second
- Layout persists in browser localStorage
- Survives page refreshes and browser restarts
- Click **"Save Layout"** button for manual save confirmation
- Click **"Reset"** to restore default layout

### 5. **Widget Library**
Click **"Add Widget"** to open the library and choose from:

**Stat Cards:**
- User count
- Revenue
- Orders
- Subscriptions
- Custom metrics

**Charts:**
- Area charts (trends over time)
- Line charts (comparisons)
- Bar charts (categories)
- Pie charts (proportions)

**Tables & Lists:**
- Data tables
- Recent activity
- Custom lists

## 🎨 Visual Controls

### Widget Controls (3-dot menu)
1. **Configure** - Open data connection settings
2. **Change Size** - Resize widget (Small/Medium/Large/Full)
3. **Remove** - Delete widget from dashboard

### Dashboard Controls (Top bar)
1. **Reset** - Restore default layout (requires page refresh)
2. **Save Layout** - Manual save with confirmation
3. **Add Widget** - Open widget library

## 📊 Widget Data Formats

### Stat Card Data Structure
```json
{
  "value": "12,543",
  "change": "+12.5%",
  "icon": "users"
}
```

**Available icons:**
- `users` - User icon
- `credit-card` - Payment/subscription icon
- `shopping-cart` - Orders icon
- `dollar` - Revenue icon

### Chart Data Structure

**Area/Line/Bar Charts:**
```json
[
  { "name": "Jan", "value": 4000 },
  { "name": "Feb", "value": 3000 },
  { "name": "Mar", "value": 5000 }
]
```

**Pie Charts:**
```json
[
  { "name": "Category A", "value": 400 },
  { "name": "Category B", "value": 300 },
  { "name": "Category C", "value": 300 }
]
```

## 🔌 Connecting Real Data

### Option 1: API Integration

1. Click widget's **3-dot menu** → **Configure**
2. Go to **Data Source** tab
3. Select **"API Endpoint"**
4. Enter your API URL
5. Add headers if authentication required:
   ```json
   {
     "Authorization": "Bearer YOUR_TOKEN",
     "Content-Type": "application/json"
   }
   ```
6. Click **"Test Connection"**
7. Click **"Save Changes"**

**API Response Format:**
Your API should return data matching the widget's expected structure (see above).

### Option 2: Database Connection

1. Click widget's **3-dot menu** → **Configure**
2. Go to **Data Source** tab
3. Select **"Database Query"**
4. Choose your table/collection
5. Write your query:
   ```sql
   SELECT COUNT(*) as value, 
          '+12%' as change,
          'users' as icon
   FROM users 
   WHERE status = 'active'
   ```
6. Click **"Test Query"**
7. Click **"Save Changes"**

**Note:** Requires backend database connection to be configured.

### Option 3: Custom JSON

1. Click widget's **3-dot menu** → **Configure**
2. Go to **Data Source** tab
3. Select **"Custom JSON"**
4. Paste your data:
   ```json
   {
     "value": "8,932",
     "change": "+15.3%",
     "icon": "shopping-cart"
   }
   ```
5. Click **"Save Changes"**

## 🚀 Quick Start Examples

### Example 1: Simple User Count Widget

**Step 1:** Add a stat widget
- Click **"Add Widget"** → Select **"stat"**

**Step 2:** Configure it
- Click **3-dot menu** → **"Configure"**
- General tab: Change title to "Total Users"
- Data Source tab: Select "Custom JSON"
- Paste:
  ```json
  {
    "value": "12,543",
    "change": "+12.5%",
    "icon": "users"
  }
  ```
- Click **"Save Changes"**

**Step 3:** Resize if needed
- Click **3-dot menu** → **"Change Size"** → **"Small"**

### Example 2: API-Connected Revenue Chart

**Step 1:** Add a chart widget
- Click **"Add Widget"** → Select **"chart-area"**

**Step 2:** Configure data source
- Click **3-dot menu** → **"Configure"**
- General tab: Title = "Revenue Overview"
- Data Source tab: Select "API Endpoint"
- URL: `https://api.yoursite.com/revenue`
- Headers:
  ```json
  {"Authorization": "Bearer YOUR_API_KEY"}
  ```
- Click **"Test Connection"**
- Click **"Save Changes"**

**Step 3:** Adjust size
- Click **3-dot menu** → **"Change Size"** → **"Large"**

### Example 3: Database-Driven Analytics

**Step 1:** Add a stat widget
- Click **"Add Widget"** → Select **"stat"**

**Step 2:** Connect to database
- Click **3-dot menu** → **"Configure"**
- Data Source tab: Select "Database Query"
- Table: `orders`
- Query:
  ```sql
  SELECT 
    COUNT(*) as value,
    CONCAT('+', ROUND(((COUNT(*) - prev_count) / prev_count * 100), 1), '%') as change,
    'shopping-cart' as icon
  FROM orders
  WHERE created_at >= DATE_SUB(NOW(), INTERVAL 30 DAY)
  ```
- Click **"Test Query"**
- Click **"Save Changes"**

## 💡 Tips & Best Practices

### Layout Organization
1. **Top Row** - Put your most important KPIs (Total Users, Revenue, etc.)
2. **Middle Rows** - Charts showing trends and comparisons
3. **Bottom Rows** - Detailed tables or secondary metrics
4. Use **Full Width** for tables and detailed dashboards
5. Use **Small** for quick stat snapshots

### Data Refresh
- Set up API endpoints that return fresh data
- Configure refresh intervals in your backend
- Use database queries that aggregate in real-time
- For static data, use Custom JSON

### Performance
- **Limit widgets** to 10-15 for optimal performance
- Use **smaller sizes** for frequently updated widgets
- **Lazy load** chart data when possible
- Consider **caching** API responses

### Data Security
- **Never expose API keys** in frontend code
- Use **server-side proxies** for API calls
- Implement **proper authentication** on all endpoints
- **Sanitize** all database queries
- Use **HTTPS** for all API connections

## 🔧 Troubleshooting

### Problem: Dropdown menu freezes
**Solution:** 
- Fixed in latest update - dropdown now uses `modal={false}` prop
- Restart if issue persists

### Problem: Widgets don't save position
**Solution:**
- Check browser console for localStorage errors
- Ensure browser allows localStorage
- Click **"Save Layout"** button manually
- Check that auto-save is working (watch for toast notifications)

### Problem: API data not showing
**Solution:**
- Click **"Test Connection"** to verify endpoint
- Check browser console for CORS errors
- Verify API response format matches expected structure
- Ensure API returns JSON

### Problem: Can't resize widget
**Solution:**
- Click **3-dot menu** → **"Change Size"**
- Select desired size from submenu
- Changes apply immediately

### Problem: Drag & drop not working
**Solution:**
- Click and **hold** for 200ms before dragging
- Ensure you're dragging the card itself, not the 3-dot menu
- Try refreshing the page

## 📈 Advanced Use Cases

### Multi-Source Dashboard
Combine different data sources in one view:
- **Mock widgets** for placeholders
- **API widgets** for live external data
- **Database widgets** for internal metrics
- **Custom JSON** for imported reports

### Real-Time Analytics
Set up API endpoints with webhooks:
1. Configure API endpoint widget
2. Backend sends updates via WebSocket
3. Widget auto-refreshes with new data
4. Use optimistic UI updates

### Export & Import Layouts
```javascript
// Export current layout
const layout = localStorage.getItem('dashboard-widgets');
console.log(JSON.parse(layout));

// Import saved layout
const savedLayout = '...'; // Your saved JSON
localStorage.setItem('dashboard-widgets', savedLayout);
location.reload();
```

### Custom Widget Development
Create your own widget types:
1. Add type to `DashboardWidget` interface
2. Create widget component in `/components/dashboard/`
3. Add rendering logic to `DashboardGrid.tsx`
4. Update `WidgetLibraryDialog` to include new type

## 🎯 Roadmap

### Coming Soon
- [ ] **Drag handles** on cards for easier dragging
- [ ] **Grid snapping** for precise alignment
- [ ] **Widget templates** for quick setup
- [ ] **Share layouts** with team members
- [ ] **Scheduled data refresh** intervals
- [ ] **Widget groups** and folders
- [ ] **Export to PDF/PNG**
- [ ] **Mobile-optimized** dashboard view
- [ ] **Dark/Light themes** per widget
- [ ] **Advanced filters** for data

### Planned Features
- [ ] Collaborative editing (multiple admins)
- [ ] Version history for layouts
- [ ] A/B testing for different arrangements
- [ ] Automated insights and suggestions
- [ ] Natural language queries for data
- [ ] Integration with external BI tools
- [ ] Custom CSS styling per widget
- [ ] Widget marketplace

## 📚 Related Documentation

- **AI Assistant Settings** - `/docs/AI_ASSISTANT_SETTINGS.md`
- **Admin Architecture** - `/docs/ADMIN_ARCHITECTURE.md`
- **Image Management** - `/docs/IMAGE_SECTION_MANAGEMENT.md`
- **Generator Types** - `/docs/GENERATOR_TYPES.md`

## 🆘 Support

If you encounter issues:
1. Check this documentation first
2. Review browser console for errors
3. Test with mock data before connecting real sources
4. Use the AI Assistant for quick help
5. Check `/docs/RECENT_UPDATES.md` for latest changes

---

**Last Updated:** October 7, 2025  
**Version:** 2.0  
**Components:** DashboardGrid, StatCard, ChartCard, WidgetConfigDialog
