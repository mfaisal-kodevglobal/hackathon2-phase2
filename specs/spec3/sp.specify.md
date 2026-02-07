# Spec 3: Frontend Application (Next.js + Better Auth)

## Target Audience
- End users interacting with the Todo application
- Hackathon reviewers evaluating UX, frontend architecture, and integration

## Focus
- User-facing web interface for the Todo system
- Integration with Better Auth for authentication
- Secure communication with FastAPI backend
- Responsive and usable UI

## Success Criteria
- Users can sign up and sign in via frontend UI
- Authenticated users can:
  - View their task list
  - Create new tasks
  - Update existing tasks
  - Delete tasks
  - Toggle task completion
- JWT token is automatically attached to every API request
- Unauthorized users are redirected to login
- UI reflects loading, error, and empty states
- Each user only sees their own tasks

## Constraints
- Framework: Next.js 16+ (App Router)
- Authentication: Better Auth
- API style: REST
- Backend: FastAPI (external service)
- Styling: Tailwind CSS
- Must be responsive (desktop + mobile)
- Timeline: Hackathon Phase-2 scope

## Not Building
- Mobile-native app
- Offline support
- Real-time updates
- Advanced animations
- Admin dashboard
- Team or shared task views

## Technical Implementation Details

### Pages Structure
- `/` - Home page (redirects to dashboard if logged in, login if not)
- `/login` - Login/signup page
- `/dashboard` - Main task management interface
- `/profile` - User profile page (optional)

### Components
- Header with navigation and user controls
- Task list component
- Task item component with completion toggle
- Task creation form
- Loading spinner component
- Error display component
- Empty state component

### State Management
- Authentication state via Better Auth context
- Task state managed in dashboard component
- Form state for task creation/editing

### Styling
- Tailwind CSS for responsive styling
- Component-based styling approach
- Mobile-first responsive design
- Consistent design system