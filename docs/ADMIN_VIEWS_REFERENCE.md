# Admin Views Quick Reference

## View Components Directory
All view components are located in `/components/admin/views/`

## Available Views

### 1. DatabaseView
**File:** `DatabaseView.tsx` | **Lines:** ~50

**Purpose:** Manage database tables and records

**Features:**
- Table list with row counts
- Status indicators (healthy/warning)
- Last updated timestamps
- Help tooltip integration

**Dependencies:**
- `mockDatabaseTables` from utils/adminConstants
- HelpTooltip component

---

### 2. UsersView
**File:** `UsersView.tsx` | **Lines:** ~95

**Purpose:** User management interface

**Features:**
- User list with avatars
- Search functionality
- Role badges
- Status indicators
- Edit/Delete actions

**Dependencies:**
- `mockRecentUsers` from utils/adminConstants
- Avatar component
- HelpTooltip component

---

### 3. OrdersView
**File:** `OrdersView.tsx` | **Lines:** ~78

**Purpose:** Order management and tracking

**Features:**
- Order list with IDs
- Customer information
- Amount and status tracking
- Export functionality
- View details action

**Dependencies:**
- `mockRecentOrders` from utils/adminConstants
- HelpTooltip component

---

### 4. MediaView
**File:** `MediaView.tsx` | **Lines:** ~24

**Purpose:** Media asset management

**Features:**
- MediaLibrary integration
- Upload management
- Asset browsing

**Dependencies:**
- MediaLibrary component
- HelpTooltip component

---

### 5. GeneratorsView
**File:** `GeneratorsView.tsx` | **Lines:** ~25

**Purpose:** Legacy generator configuration

**Features:**
- Generator settings management
- Legacy system indicator
- Deprecation notice

**Dependencies:**
- GeneratorManagement component
- HelpTooltip component

---

### 6. SettingsView
**File:** `SettingsView.tsx` | **Lines:** ~99

**Purpose:** General site configuration

**Features:**
- Site information (name, tagline, description)
- Contact details
- Maintenance mode toggle
- User registration toggle
- Timezone selection
- Save configuration

**Dependencies:**
- Toast notifications
- HelpTooltip component

---

### 7. CustomTabView
**File:** `CustomTabView.tsx` | **Lines:** ~107

**Purpose:** Render dynamic custom tabs

**Props:**
```typescript
{
  tab: CustomTab;           // Tab configuration
  onAddWidget?: () => void; // Widget addition handler
  onManageTab?: () => void; // Tab configuration handler
}
```

**Supported Content Types:**
- `dashboard` - Dashboard with widgets
- `custom-widgets` - Custom widget canvas  
- `content` - Content editor
- `media` - Media library
- `blank` - Empty canvas

**Dependencies:**
- DashboardGrid component
- ImageManager component
- MediaLibrary component
- CustomTab type

---

## Import Pattern

### Individual Import
```typescript
import { UsersView } from '../components/admin/views/UsersView';
```

### Batch Import (Recommended)
```typescript
import { 
  DatabaseView, 
  UsersView, 
  OrdersView 
} from '../components/admin/views';
```

## Component Structure Pattern

All views follow this consistent structure:

```tsx
export function ViewName() {
  return (
    <div className="space-y-6">
      {/* Header Section */}
      <div className="flex items-center justify-between">
        <div>
          <h2 className="text-2xl font-bold">View Title</h2>
          <p className="text-muted-foreground">Description</p>
        </div>
        <HelpTooltip content="Help text" />
      </div>

      {/* Content Section */}
      <Card>
        <CardHeader>
          <CardTitle>Section Title</CardTitle>
          <CardDescription>Section description</CardDescription>
        </CardHeader>
        <CardContent>
          {/* Main content */}
        </CardContent>
      </Card>
    </div>
  );
}
```

## Common UI Components Used

- **Card** - Container for content sections
- **Table** - Data display
- **Badge** - Status indicators
- **Button** - Actions
- **Input** - Form fields
- **HelpTooltip** - Contextual help

## State Management

Views are **stateless** - they receive data and callbacks from AdminPage.tsx:

```tsx
// In AdminPage.tsx
const renderContent = () => {
  switch (activeSection) {
    case 'users':
      return <UsersView />;
    // ...
  }
};
```

## Adding a New View

1. **Create the file** in `/components/admin/views/YourView.tsx`
2. **Export it** in `/components/admin/views/index.ts`
3. **Import it** in `/pages/AdminPage.tsx`
4. **Add case** in `renderContent()` switch statement

Example:
```tsx
// 1. Create YourView.tsx
export function YourView() {
  return <div>Your content</div>;
}

// 2. Add to index.ts
export { YourView } from './YourView';

// 3. Use in AdminPage.tsx
import { YourView } from '../components/admin/views';

case 'your-view':
  return <YourView />;
```

## Design Guidelines

### Spacing
- Use `space-y-6` for vertical spacing
- Use `gap-4` for flex/grid gaps

### Headers
- Main title: `text-2xl font-bold`
- Subtitle: `text-muted-foreground`

### Actions
- Primary actions: Default Button
- Secondary actions: Outline Button
- Destructive actions: Destructive Button

### Status Indicators
- Active/Success: `variant="default"`
- Pending/Warning: `variant="secondary"`
- Error/Inactive: `variant="destructive"`

## Help Tooltips

Every view should include a HelpTooltip:

```tsx
<HelpTooltip content="Explain what this view does and key features" />
```

## Mock Data

Views use mock data from `/utils/adminConstants.ts`:

- `mockDatabaseTables` - Database table data
- `mockRecentUsers` - User list data
- `mockRecentOrders` - Order list data

## TypeScript Types

Import types from `/types/admin.ts`:

```typescript
import type { 
  CustomTab, 
  DashboardWidget,
  GlobalSettings 
} from '../types/admin';
```

## Testing Checklist

When creating/modifying views:

- [ ] Component renders without errors
- [ ] Help tooltip is present and helpful
- [ ] Responsive on mobile/tablet
- [ ] Proper spacing and alignment
- [ ] Icons are appropriate
- [ ] Actions have proper labels
- [ ] No console errors/warnings
- [ ] TypeScript types are correct
- [ ] Follows existing patterns

## Performance Tips

- Keep views under 100 lines
- Avoid complex state in views
- Use memoization for expensive operations
- Lazy load heavy components if needed

## Common Issues

### Issue: View not rendering
**Solution:** Check that case statement in AdminPage matches navigation item id

### Issue: Import errors
**Solution:** Verify export in index.ts and import path in AdminPage

### Issue: Styling inconsistencies
**Solution:** Follow the component structure pattern above

## Support

For questions or issues:
1. Check this reference guide
2. Review ADMIN_MODULARIZATION.md
3. Examine existing view components
4. Check AdminPage.tsx integration