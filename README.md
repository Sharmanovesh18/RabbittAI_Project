# Sales Insight Automator

A complete full-stack application that enables users to upload sales CSV or Excel files and automatically receive AI-powered summaries delivered to their email inbox.

## Overview

The Sales Insight Automator combines:
- **Frontend**: Next.js 16 with React for a modern, responsive UI
- **Backend**: FastAPI for high-performance API handling
- **AI Engine**: Google Gemini API for intelligent data analysis
- **Email Service**: SMTP for instant email delivery
- **Containerization**: Docker & docker-compose for easy deployment

### Features

- Upload CSV and Excel files (up to 10MB)
- AI-powered sales data analysis using Google Gemini
- Executive summary generation highlighting:
  - Revenue trends and patterns
  - Top performing categories and regions
  - Anomalies and insights
  - Actionable recommendations
- Instant email delivery with formatted HTML summary
- Professional SaaS UI with real-time status updates
- Rate limiting (10 requests/minute) for security
- Full error handling and validation
- Automatic data processing and cleanup

---

## Tech Stack

### Frontend
- **Framework**: Next.js 16 with React 19
- **Styling**: Tailwind CSS + shadcn/ui components
- **State Management**: React hooks + SWR
- **Type Safety**: TypeScript

### Backend
- **Framework**: FastAPI (Python 3.11)
- **Server**: Uvicorn
- **File Parsing**: Pandas, openpyxl
- **AI**: Google Generative AI (Gemini)
- **Email**: SMTP (Gmail or custom SMTP)
- **Rate Limiting**: slowapi
- **API Docs**: Auto-generated Swagger UI at `/docs`

### DevOps
- **Containerization**: Docker & docker-compose
- **Frontend Deployment**: Vercel
- **Backend Deployment**: Render
- **CI/CD**: GitHub Actions

---

## Project Structure

```
sales-insight-automator/
├── app/                          # Next.js app directory
│   ├── layout.tsx               # Root layout with metadata
│   ├── page.tsx                 # Home page with main UI
│   └── globals.css              # Global styles and theme
├── components/
│   ├── upload-form.tsx          # Main form component
│   ├── file-upload.tsx          # File upload with drag-drop
│   └── email-input.tsx          # Email input with validation
├── lib/
│   └── api-client.ts            # Frontend API client and validation
├── backend/                      # FastAPI application
│   ├── main.py                  # FastAPI app with endpoints
│   ├── file_parser.py           # CSV/Excel file parsing
│   ├── ai_service.py            # Gemini API integration
│   ├── email_service.py         # Email sending logic
│   ├── requirements.txt         # Python dependencies
│   ├── .env.example             # Environment variables template
│   └── Dockerfile               # Backend container image
├── .github/
│   └── workflows/
│       └── ci.yml               # GitHub Actions CI/CD pipeline
├── docker-compose.yml           # Multi-container orchestration
├── frontend.Dockerfile          # Frontend container image
├── vercel.json                  # Vercel deployment config
├── render.yaml                  # Render deployment config
├── .env.example                 # Environment variables template
├── package.json                 # Frontend dependencies
├── tsconfig.json                # TypeScript configuration
├── tailwind.config.ts           # Tailwind CSS configuration
└── README.md                     # This file
```

---

## Quick Start

### Prerequisites

- Node.js 20+
- Python 3.11+
- Docker & Docker Compose (optional)
- Gmail account with App Password or SMTP server
- Google Gemini API key

### Local Development (Without Docker)

#### 1. Clone and Setup

```bash
git clone https://github.com/yourusername/sales-insight-automator.git
cd sales-insight-automator

# Copy environment variables
cp .env.example .env
cp backend/.env.example backend/.env
```

#### 2. Frontend Setup

```bash
# Install dependencies
npm install
# or
pnpm install

# Set environment variables in .env
NEXT_PUBLIC_API_URL=http://localhost:8000

# Run development server
npm run dev
# Frontend will be available at http://localhost:3000
```

#### 3. Backend Setup

```bash
cd backend

# Create Python virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Set environment variables
# Edit backend/.env with your actual credentials

# Run FastAPI server
python main.py
# Backend will be available at http://localhost:8000
# Swagger docs at http://localhost:8000/docs
```

### Local Development (With Docker)

```bash
# Set environment variables
cp .env.example .env
cp backend/.env.example backend/.env

# Edit .env and backend/.env with your credentials

# Build and run both services
docker-compose up --build

# Frontend: http://localhost:3000
# Backend: http://localhost:8000
# Backend Swagger Docs: http://localhost:8000/docs
```

---

## Environment Variables

### Frontend (.env or .env.local)

```env
# Required: Backend API URL
NEXT_PUBLIC_API_URL=http://localhost:8000
```

### Backend (backend/.env)

```env
# FastAPI Configuration
PORT=8000
DEBUG=False
ENVIRONMENT=development

# Google Gemini API (Get from: https://ai.google.dev/)
GEMINI_API_KEY=your_gemini_api_key_here

# Email Configuration
SMTP_SERVER=smtp.gmail.com
SMTP_PORT=587
SENDER_EMAIL=your_email@gmail.com
SENDER_PASSWORD=your_app_password_here

# Frontend URL (for CORS)
FRONTEND_URL=http://localhost:3000
```

---

## API Endpoints

### POST /upload

Upload a sales file and generate an AI summary.

**Request:**
```
Content-Type: multipart/form-data

Parameters:
- file: File (CSV or XLSX, max 10MB)
- recipient_email: String (valid email address)
```

**Response (Success):**
```json
{
  "success": true,
  "message": "Analysis complete. Summary sent to user@example.com",
  "summary": "Executive summary text...",
  "filename": "sales_data.csv",
  "rows_processed": 150
}
```

**Response (Error):**
```json
{
  "success": false,
  "message": "Upload failed",
  "error": "Error description"
}
```

### GET /health

Health check endpoint.

**Response:**
```json
{
  "status": "healthy",
  "service": "Sales Insight Automator"
}
```

### GET /docs

Interactive API documentation (Swagger UI)

---

## Security Features

### Input Validation
- File type validation (only CSV, XLSX, XLS)
- File size limit (10MB maximum)
- Email format validation
- MIME type verification

### API Security
- Rate limiting: 10 requests per minute per IP
- CORS restrictions to frontend domain only
- Input sanitization
- Error message obfuscation (no sensitive data in errors)

### Data Protection
- Files not stored after processing
- Immediate cleanup after analysis
- No sensitive data in logs
- HTTPS recommended for production
- Environment variables for all credentials

### Infrastructure Security
- Non-root user in Docker containers
- Health checks for service monitoring
- Proper error handling and logging

---

## Deployment

### Deploy Frontend to Vercel

1. Push to GitHub
2. Connect repository to Vercel
3. Add environment variable:
   ```
   NEXT_PUBLIC_API_URL=https://your-backend.onrender.com
   ```
4. Deploy automatically on push

### Deploy Backend to Render

1. Create a new Web Service on Render
2. Connect your GitHub repository
3. Select `backend` as the root directory
4. Use Python 3.11 environment
5. Add environment variables (see Environment Variables section)
6. Update `vercel.json` with your Render URL

### Docker Deployment

```bash
# Build images
docker-compose build

# Run containers
docker-compose up

# For production
docker-compose -f docker-compose.yml up -d
```

---

## Configuration Guides

### Gmail Setup

1. Enable 2-Factor Authentication on Gmail account
2. Generate App Password:
   - Go to https://myaccount.google.com/apppasswords
   - Select "Mail" and "Other (custom name)"
   - Use the generated 16-character password as `SENDER_PASSWORD`

### Google Gemini API Setup

1. Visit https://ai.google.dev/
2. Click "Get API Key"
3. Create new API key in Google Cloud Console
4. Copy the key to `GEMINI_API_KEY` environment variable

### CORS Configuration

Frontend and backend must be on the same origin or properly configured CORS headers must be set. Update `FRONTEND_URL` in backend environment variables to your frontend URL.

---

## Testing

### Run Frontend Tests

```bash
npm run test
```

### Run Backend Tests

```bash
cd backend
pip install pytest
pytest -v
```

### Run Linting

```bash
# Frontend
npm run lint

# Backend
cd backend
flake8 .
black --check .
```

---

## Monitoring & Logs

### Backend Logs

View real-time logs:
```bash
# If running with Docker
docker-compose logs -f backend

# If running locally
python backend/main.py
```

### Frontend Logs

Browser DevTools → Console tab

### Health Checks

- Backend health: `GET /health`
- Frontend availability: Check http://localhost:3000
- API connectivity: Check Swagger docs at `/docs`

---

## Troubleshooting

### Issue: "Cannot connect to backend"
- Ensure backend is running on port 8000
- Check `NEXT_PUBLIC_API_URL` is correct
- Verify CORS settings match frontend URL
- Check firewall/network settings

### Issue: "Email not sending"
- Verify SMTP credentials are correct
- Check Gmail App Password (not regular password)
- Ensure SMTP_PORT is 587 (Gmail TLS)
- Check email spam folder

### Issue: "Gemini API errors"
- Verify `GEMINI_API_KEY` is set
- Check API key is valid and not expired
- Ensure API is enabled in Google Cloud Console
- Check rate limits haven't been exceeded

### Issue: "File upload fails"
- Ensure file is CSV or XLSX format
- File size must be under 10MB
- Try different file with test data
- Check backend logs for detailed error

### Issue: "Docker build fails"
- Clear build cache: `docker-compose build --no-cache`
- Check Docker is running: `docker ps`
- Verify Python and Node versions match Dockerfile
- Check internet connection for package downloads

---

## Performance Optimization

### Frontend
- Code splitting with Next.js
- Image optimization
- CSS minification via Tailwind
- SWR for data fetching and caching

### Backend
- Uvicorn with multiple workers for production
- Connection pooling for databases
- Caching with Redis (optional enhancement)
- Efficient file parsing with Pandas

### Deployment
- CDN for static assets (Vercel)
- Database connection pooling
- Gzip compression enabled
- Proper cache headers

---

## Contributing

1. Create a feature branch
2. Make your changes
3. Run tests and linting
4. Submit a pull request
5. CI/CD pipeline must pass

---

## License

MIT License - See LICENSE file for details

---

## Support

For issues and questions:
- GitHub Issues: Create a new issue
- Documentation: Check README sections
- Email: support@example.com

---

## Roadmap

### v1.1
- [ ] Multiple file upload
- [ ] Data visualization in summary
- [ ] Custom analysis prompts
- [ ] PDF export of summaries

### v1.2
- [ ] User accounts and history
- [ ] Scheduled email reports
- [ ] Advanced filtering options
- [ ] API webhooks

### v2.0
- [ ] Real-time processing with WebSockets
- [ ] Integration with Salesforce, HubSpot
- [ ] Custom report templates
- [ ] Team collaboration features

---

## Architecture Diagrams

### Data Flow
```
User Upload → Frontend → API (POST /upload)
    ↓
Backend: File Parsing (Pandas)
    ↓
Backend: AI Analysis (Gemini)
    ↓
Backend: Email Generation
    ↓
Email Service: Send to User
    ↓
Response: Status + Preview
```

### System Architecture
```
┌─────────────────────────────────────────────────────────┐
│                      Client Browser                      │
│                   (Next.js 16 Frontend)                  │
└────────────────────────┬────────────────────────────────┘
                         │ HTTP/HTTPS
                         ↓
        ┌────────────────────────────────┐
        │   Vercel (Frontend Hosting)    │
        │    + CDN + Security Headers    │
        └────────────────┬───────────────┘
                         │
                         ↓
        ┌────────────────────────────────┐
        │   Render Backend API Server    │
        │   (FastAPI + Uvicorn)          │
        └────────┬──────────────┬────────┘
                 │              │
         ┌───────▼────┐   ┌─────▼─────┐
         │Google Gemini│   │SMTP Server│
         │ (AI Analysis)   │(Gmail/etc) │
         └──────────────┘   └───────────┘
```

---

## Best Practices Implemented

✅ **Security**
- Rate limiting
- Input validation
- CORS protection
- Environment variables
- Error handling

✅ **Code Quality**
- TypeScript for type safety
- ESLint/Prettier for formatting
- Component separation
- Error boundaries
- Comprehensive logging

✅ **Performance**
- Code splitting
- Asset optimization
- Caching strategies
- Efficient data processing

✅ **DevOps**
- Docker containerization
- CI/CD automation
- Health checks
- Proper logging
- Environment management

---

## FAQ

**Q: How large can files be?**
A: Maximum 10MB. Larger files will be rejected with a clear error message.

**Q: Can I use a custom email service?**
A: Yes! Update SMTP_SERVER and SMTP_PORT for any SMTP-compatible service.

**Q: Is the uploaded data stored?**
A: No. Files are processed in memory and immediately discarded after analysis.

**Q: What formats are supported?**
A: CSV (.csv), Excel (.xlsx), and older Excel (.xls) formats.

**Q: Can I modify the AI prompt?**
A: Yes! Edit the `_build_summary_prompt()` function in `backend/ai_service.py`.

**Q: How do I handle large-scale deployments?**
A: Consider adding Redis caching, database logging, load balancing, and queue systems (Celery).

---

## Additional Resources

- [Next.js Documentation](https://nextjs.org/docs)
- [FastAPI Documentation](https://fastapi.tiangolo.com)
- [Google Gemini API Docs](https://ai.google.dev/docs)
- [Vercel Deployment Guide](https://vercel.com/docs)
- [Render Deployment Guide](https://render.com/docs)
- [Docker Documentation](https://docs.docker.com)
- [Tailwind CSS](https://tailwindcss.com)

---

**Last Updated**: March 2026  
**Version**: 1.0.0  
**Status**: Production Ready
