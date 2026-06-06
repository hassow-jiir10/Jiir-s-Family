# API Contracts - Jiir's Family Construction Website

## Backend Implementation Plan

### 1. MongoDB Models

#### ContactSubmission Model
```python
{
    id: UUID (auto-generated)
    name: string (required)
    email: string (required, validated)
    phone: string (optional)
    message: string (required)
    created_at: datetime (auto)
    status: string (default: "new")
}
```

#### QuoteRequest Model
```python
{
    id: UUID (auto-generated)
    name: string (required)
    email: string (required, validated)
    phone: string (required)
    project_type: string (required)
    budget: string (optional)
    timeline: string (optional)
    description: string (required)
    created_at: datetime (auto)
    status: string (default: "pending")
}
```

### 2. API Endpoints

#### POST /api/contact
**Request Body:**
```json
{
    "name": "John Doe",
    "email": "john@example.com",
    "phone": "+1 (555) 123-4567",
    "message": "I'm interested in your services..."
}
```
**Response (Success):**
```json
{
    "success": true,
    "message": "Thank you for contacting us! We will get back to you soon.",
    "data": { "id": "uuid" }
}
```

#### POST /api/quote
**Request Body:**
```json
{
    "name": "Jane Smith",
    "email": "jane@example.com",
    "phone": "+1 (555) 987-6543",
    "project_type": "residential",
    "budget": "100k-250k",
    "timeline": "short",
    "description": "Need to build a 3-bedroom house..."
}
```
**Response (Success):**
```json
{
    "success": true,
    "message": "Quote request received! Our team will contact you within 24 hours.",
    "data": { "id": "uuid" }
}
```

#### GET /api/contact (Optional - Admin View)
**Response:**
```json
{
    "success": true,
    "data": [...]
}
```

#### GET /api/quote (Optional - Admin View)
**Response:**
```json
{
    "success": true,
    "data": [...]
}
```

### 3. Frontend Integration Changes

**Files to Update:**
- Remove mock.js dependency from Contact.jsx
- Update submitContactForm to use axios POST to /api/contact
- Update submitQuoteRequest to use axios POST to /api/quote

**Current Mock Implementation (in mock.js):**
```javascript
export const submitContactForm = async (formData) => {
  // Mock implementation - to be replaced
}

export const submitQuoteRequest = async (quoteData) => {
  // Mock implementation - to be replaced
}
```

**New Implementation (in Contact.jsx):**
```javascript
import axios from 'axios';
const BACKEND_URL = process.env.REACT_APP_BACKEND_URL;
const API = `${BACKEND_URL}/api`;

const handleContactSubmit = async (e) => {
  e.preventDefault();
  setIsSubmittingContact(true);
  
  try {
    const response = await axios.post(`${API}/contact`, contactFormData);
    toast.success(response.data.message);
    // Clear form
  } catch (error) {
    toast.error(error.response?.data?.message || 'Failed to send message');
  } finally {
    setIsSubmittingContact(false);
  }
};
```

### 4. Validation Rules

**Backend Validation:**
- Email: Valid email format
- Required fields: name, email, message (for contact); name, email, phone, project_type, description (for quote)
- String length limits to prevent abuse

**Frontend Validation:**
- Already implemented via HTML5 required attributes
- Additional client-side validation for better UX

### 5. Error Handling

**Backend:**
- 400 Bad Request: Invalid data format
- 422 Unprocessable Entity: Validation errors
- 500 Internal Server Error: Database or server errors

**Frontend:**
- Display user-friendly error messages via toast
- Keep form data on error (don't clear)
- Show loading states during submission

### 6. Implementation Order

1. Create MongoDB models in backend
2. Create API endpoints with validation
3. Test endpoints with curl
4. Update frontend to use real APIs
5. Test full integration
6. Run backend testing agent
