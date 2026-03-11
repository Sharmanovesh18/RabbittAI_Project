# Architecture & Design Documentation

Technical deep-dive into Sales Insight Automator's system design.

## System Overview

```
┌─────────────────────────────────────────────────────────────────────┐
│                       Client Browser (User)                         │
└────────────────────────────────┬────────────────────────────────────┘
                                 │ HTTPS
                    ┌────────────▼────────────┐
                    │   Next.js 16 Frontend   │
                    │   (Vercel CDN/Edge)     │
                    └────────────┬────────────┘
                                 │
                    ┌────────────▼────────────┐
                    │   FastAPI Backend       │
                    │   (Render Container)    │
                    └────────────┬────────────┘
                                 │
                ┌────────────────┼────────────────┐
                │                │                │
        ┌───────▼──────┐ ┌──────▼──────┐ ┌───────▼──────┐
        │ Google Gemini│ │ SMTP Service│ │ File Storage │
        │   (AI API)   │ │  (Email)    │ │   (Temp)     │
        └──────────────┘ └─────────────┘ └──────────────┘
```

---

## Frontend Architecture

### Technology Stack

- **Framework**: Next.js 16 with React 19
- **Styling**: Tailwind CSS + shadcn/ui
- **Type Safety**: TypeScript
- **HTTP Client**: Fetch API + SWR pattern
- **State Management**: React hooks (useState, useCallback)

### Component Hierarchy

```
Page (app/page.tsx)
├── Header Section (title, description, features)
├── Upload Form (components/upload-form.tsx)
│   ├── File Upload (components/file-upload.tsx)
│   │   └── Drag-drop area
│   ├── Email Input (components/email-input.tsx)
│   └── Submit Button
├── Status Messages (Alert components)
├── Summary Preview (if available)
└── Footer (info text)
```

### Data Flow

```
User Input
    ↓
Validation (validateFile, validateEmail)
    ↓
uploadSalesFile() [api-client.ts]
    ↓
FormData → POST /upload
    ↓
Response handling
    ↓
Display result (success/error/summary)
```

### Key Components

**UploadForm** (176 lines)
- Manages form state (file, email, status, errors)
- Handles file selection and validation
- Submits to backend
- Displays loading/success/error states
- Shows summary preview if available

**FileUpload** (99 lines)
- Drag-and-drop file input
- File size and type validation
- Visual feedback
- Clear button to reset selection

**EmailInput** (43 lines)
- Email input field with icon
- Email validation feedback
- Error message display
- Accessibility attributes

### API Client (lib/api-client.ts)

```typescript
// Main upload function
uploadSalesFile(file: File, email: string): Promise<UploadResponse>

// Validation helpers
validateFile(file: File): { valid: boolean; error?: string }
validateEmail(email: string): { valid: boolean; error?: string }

// Types
interface UploadResponse { success, message, summary?, error? }
```

---

## Backend Architecture

### Technology Stack

- **Framework**: FastAPI (Python)
- **Server**: Uvicorn (async)
- **File Parsing**: Pandas + openpyxl
- **AI**: Google Generative AI SDK
- **Email**: smtplib (Python stdlib)
- **Rate Limiting**: slowapi
- **CORS**: FastAPI middleware

### Module Breakdown

#### main.py (177 lines)
**Responsibilities:**
- FastAPI application setup
- Route definitions
- Request validation
- File size/type checking
- Email validation
- Response formatting
- Error handling
- CORS configuration
- Rate limiting

**Key Routes:**
- `GET /health` - Health check
- `POST /upload` - Main file upload endpoint
- `GET /docs` - Swagger documentation

**Request Processing:**
```python
POST /upload
├── Receive multipart form data
├── Validate email format
├── Check file size (max 10MB)
├── Validate file type (CSV/XLSX/XLS)
├── Parse file (file_parser.py)
├── Generate summary (ai_service.py)
├── Send email (email_service.py)
└── Return JSON response
```

#### file_parser.py (87 lines)
**Functions:**
- `parse_upload_file()` - Main parser
- `_dataframe_to_text()` - Convert DataFrame to text

**Process:**
```
File bytes
├── Read with Pandas (CSV/Excel)
├── Validate not empty
├── Convert to markdown table
├── Add summary statistics
└── Return formatted text + row count
```

**Limits:**
- Max 100 rows in table (prevents huge text)
- Shows row count if exceeds limit
- Includes column names and data type info

#### ai_service.py (94 lines)
**Functions:**
- `initialize_ai_service()` - Setup Gemini API
- `generate_sales_summary()` - Generate summary
- `_build_summary_prompt()` - Build AI prompt

**Process:**
```
Sales data text
├── Create detailed prompt
├── Send to Gemini API
├── Get response
└── Return formatted summary
```

**Prompt Template:**
```
Analyze sales dataset and produce executive summary
- Revenue trends
- Best performers
- Anomalies
- Insights
- Metrics and percentages
```

#### email_service.py (178 lines)
**Functions:**
- `send_summary_email()` - Send email
- `_create_email_body()` - Generate HTML

**Process:**
```
Summary text
├── Create MIME message
├── Generate HTML email body
│   ├── Header (title)
│   ├── Metadata (file, rows)
│   ├── Summary (in colored box)
│   └── Footer
├── Connect to SMTP
├── Send via TLS
└── Handle errors gracefully
```

**Email Features:**
- HTML formatted with inline CSS
- Professional styling
- File metadata included
- Responsive for mobile

---

## Data Flow Diagrams

### Complete Upload Flow

```
┌─────────────────────────────────────────────────────────────┐
│                    User Browser                             │
│  1. Select file + enter email                              │
│  2. Client validates input                                 │
└────────────────────────┬────────────────────────────────────┘
                         │
                         │ POST /upload
                         │ multipart/form-data
                         │
┌────────────────────────▼────────────────────────────────────┐
│                   FastAPI Server                            │
│  3. Receive and validate request                           │
│  4. Check email, file type, file size                      │
└────────────────────────┬────────────────────────────────────┘
                         │
                         │
         ┌───────────────┴───────────────┐
         │                               │
         ▼                               ▼
    ┌──────────┐                  ┌────────────┐
    │ Parse    │                  │ Validate   │
    │ CSV/XLSX │                  │ File Size  │
    │ (Pandas) │                  │ (10MB max) │
    └──────────┘                  └────────────┘
         │                               │
         └───────────────┬───────────────┘
                         │
┌────────────────────────▼────────────────────────────────────┐
│            File Parsing Complete (Pandas)                  │
│  Text representation + row count                           │
└────────────────────────┬────────────────────────────────────┘
                         │
┌────────────────────────▼────────────────────────────────────┐
│              Send to Gemini API                            │
│  • Build detailed prompt                                   │
│  • Call generativeai.generate_content()                   │
│  • Get AI-generated summary                               │
└────────────────────────┬────────────────────────────────────┘
                         │
┌────────────────────────▼────────────────────────────────────┐
│           Generate Email & Send via SMTP                   │
│  • Format HTML email                                       │
│  • Connect to SMTP server                                  │
│  • Send to recipient email                                 │
└────────────────────────┬────────────────────────────────────┘
                         │
┌────────────────────────▼────────────────────────────────────┐
│                Return JSON Response                         │
│  {success, message, summary, filename, rows_processed}    │
└────────────────────────┬────────────────────────────────────┘
                         │
                         │ Response
                         │
┌────────────────────────▼────────────────────────────────────┐
│                    User Browser                             │
│  5. Display success message + summary preview              │
│  6. User receives email with full analysis                 │
└─────────────────────────────────────────────────────────────┘
```

---

## Security Architecture

### Input Validation Layer

```
Request arrives
├── File type check (whitelist: CSV, XLSX, XLS)
├── File size check (max 10MB)
├── Email format validation (regex)
├── MIME type verification
└── File extension verification
```

### API Protection

```
Request Rate Limiting
├── 10 requests per minute per IP
├── Implemented via slowapi
└── Returns 429 on limit exceeded

CORS Protection
├── Allow only frontend domain
├── No wildcard origins
├── Credentials required
└── Specific methods allowed (POST, GET, OPTIONS)

Error Handling
├── No sensitive data in error messages
├── Generic error responses
├── Detailed logging (server-side only)
└── Request ID tracking
```

### Data Protection

```
File Processing
├── Files never persisted to disk
├── Processed in memory only
├── Immediate cleanup after analysis
└── No backup copies

Environment Variables
├── All secrets in .env files
├── Never committed to git
├── Managed via deployment platform
└── Rotated regularly

Email Transmission
├── SMTP with TLS/SSL
├── Secure credentials
├── No email content logged
└── Delivery confirmation
```

---

## Performance Considerations

### Frontend Optimization

```
Code Splitting
├── Next.js automatic route splitting
├── Component lazy loading (if needed)
└── API call optimization (SWR caching)

Bundle Size
├── shadcn/ui: tree-shaken components
├── Tailwind: purged unused CSS
├── Next.js: server components where possible
└── Image optimization: automatic via Next.js

Rendering
├── Server components for static content
├── Client components for interactivity
├── No unnecessary re-renders
└── Memoization where needed
```

### Backend Optimization

```
File Processing
├── Pandas efficient parsing
├── Streaming where possible
├── Limit data rows (first 100)
└── Memory-efficient operations

API Calls
├── Async processing with Uvicorn
├── Connection pooling
├── Request timeout management
└── Efficient error handling

Caching Strategy
├── API responses (short TTL)
├── Static responses (longer TTL)
├── Gemini API calls (consider caching duplicates)
└── Email templates (pre-compiled)
```

---

## Scalability Architecture

### Current Architecture (Single Server)

**Limitations:**
- Sequential processing
- Single backend instance
- No persistent storage
- Limited concurrent requests

**Capacity:**
- ~50 concurrent requests
- File size limited to 10MB
- Processing time: 10-30 seconds per file
- Memory: depends on file size

### Scaling Strategy

**Phase 1: Caching Layer**
```
Add Redis
├── Cache Gemini responses
├── Cache email templates
├── Rate limit tracking
└── Session storage (future)
```

**Phase 2: Queue System**
```
Add Message Queue (Celery + Redis)
├── Async file processing
├── Scheduled tasks
├── Retry failed emails
└── Better concurrency
```

**Phase 3: Database**
```
Add PostgreSQL
├── Store results
├── User history
├── Analytics
└── Audit logs
```

**Phase 4: Microservices**
```
Separate Services
├── File service
├── AI service
├── Email service
├── API gateway
└── Load balancer
```

---

## Deployment Architecture

### Local Development

```
Docker Compose (Single Machine)
├── Frontend container (Next.js)
├── Backend container (FastAPI)
├── Shared network
├── Volume mounts for hot reload
└── Exposed ports (3000, 8000)
```

### Production

```
Vercel (Frontend)
├── Serverless functions
├── Global CDN
├── Automatic scaling
├── SSL/TLS included
└── Preview deployments

Render (Backend)
├── Containerized service
├── Auto-scaling (optional)
├── Load balancer included
├── Health checks
└── Automatic redeploys

External Services
├── Google Gemini API
├── SMTP (Gmail)
├── DNS provider
└── Domain registrar
```

---

## Database Schema (Future Enhancement)

```sql
-- User table
CREATE TABLE users (
  id UUID PRIMARY KEY,
  email VARCHAR UNIQUE,
  created_at TIMESTAMP
);

-- Upload history
CREATE TABLE uploads (
  id UUID PRIMARY KEY,
  user_id UUID REFERENCES users(id),
  filename VARCHAR,
  row_count INT,
  file_hash VARCHAR UNIQUE,
  summary TEXT,
  created_at TIMESTAMP
);

-- Email logs
CREATE TABLE email_logs (
  id UUID PRIMARY KEY,
  upload_id UUID REFERENCES uploads(id),
  recipient VARCHAR,
  sent_at TIMESTAMP,
  status VARCHAR
);

-- Indexes
CREATE INDEX idx_uploads_user ON uploads(user_id);
CREATE INDEX idx_emails_upload ON email_logs(upload_id);
```

---

## Error Handling Strategy

### Frontend Error Handling

```typescript
Client Validation
├── File type check
├── File size check
├── Email format check
└── Display user-friendly errors

API Error Handling
├── Network errors → retry
├── 4xx errors → user error
├── 5xx errors → server error
└── Timeout errors → user message
```

### Backend Error Handling

```python
Input Validation
├── 400 Bad Request
├── Detailed error messages
└── Sanitized responses

Processing Errors
├── File parse errors → 400
├── AI service errors → 500
├── Email errors → logged, not failed
└── Unknown errors → 500

Logging
├── Error level logs
├── Request tracking
├── Stack traces (dev only)
└── No sensitive data logged
```

---

## Testing Strategy

### Frontend Testing

```
Unit Tests (Jest)
├── Components
├── Utilities
├── Hooks
└── API client

Integration Tests
├── Form submission
├── Error handling
├── File upload
└── Status messages

E2E Tests (Cypress/Playwright)
├── Full upload flow
├── Error scenarios
└── Email verification
```

### Backend Testing

```
Unit Tests (pytest)
├── File parser
├── AI prompt builder
├── Email formatter
└── Validation functions

Integration Tests
├── API endpoints
├── File → Summary pipeline
├── Error handling
└── Rate limiting

Load Tests
├── Concurrent uploads
├── File size limits
├── Rate limiter effectiveness
└── Memory usage
```

---

## Monitoring & Observability

### Metrics to Track

```
Frontend
├── Page load time
├── API response time
├── Error rate
├── User interactions
└── Browser metrics

Backend
├── Request rate
├── Response time (p50, p95, p99)
├── Error rate
├── File processing time
├── Email delivery rate
└── API quota usage
```

### Logging

```
Frontend
├── Error tracking (Sentry)
├── Console logs (dev only)
└── Analytics events

Backend
├── Structured logging
├── Log aggregation (CloudWatch)
├── Error tracking
├── Audit logs
└── Performance metrics
```

---

## Documentation Index

- **README.md** - Full project overview
- **QUICKSTART.md** - Fast setup guide
- **DEPLOYMENT.md** - Production deployment
- **ARCHITECTURE.md** - This document
- **API Documentation** - Auto-generated at `/docs`

---

**Last Updated**: March 2026  
**Version**: 1.0.0  
**Architecture Pattern**: Serverless + Containerized Backend
