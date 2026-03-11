# Quick Start Guide

Get Sales Insight Automator running in 5 minutes!

## Fastest Setup: Docker Compose

### Step 1: Clone Repository

```bash
git clone https://github.com/yourusername/sales-insight-automator.git
cd sales-insight-automator
```

### Step 2: Setup Environment Variables

```bash
# Copy example files
cp .env.example .env
cp backend/.env.example backend/.env

# Edit both files with your credentials
nano .env          # or use your editor
nano backend/.env
```

**Minimum requirements:**
- `GEMINI_API_KEY` - Get from https://ai.google.dev/
- `SENDER_EMAIL` - Your Gmail address
- `SENDER_PASSWORD` - Gmail App Password (see setup below)

### Step 3: Get Credentials (2 minutes)

#### Gmail Setup
1. Go to https://myaccount.google.com
2. Click Security → 2-Step Verification (enable if needed)
3. Security → App passwords
4. Select Mail + Device → Generate
5. Copy 16-character password → `SENDER_PASSWORD` in `backend/.env`

#### Gemini API Key
1. Go to https://ai.google.dev/
2. Click "Get API Key"
3. Create API key → Copy it → `GEMINI_API_KEY` in `backend/.env`

### Step 4: Run with Docker

```bash
docker-compose up --build
```

Wait for output:
```
frontend  | ▲ Next.js 16.0
backend   | INFO: Uvicorn running on http://0.0.0.0:8000
```

### Step 5: Test It!

1. Open http://localhost:3000
2. Download test file: `examples/sample_sales_data.csv`
3. Upload the file
4. Enter your email
5. Click "Analyze & Send Summary"
6. Check your inbox in 30 seconds!

---

## Local Development (No Docker)

### Frontend Setup (Terminal 1)

```bash
npm install
npm run dev
```

Navigate to http://localhost:3000

### Backend Setup (Terminal 2)

```bash
cd backend
python -m venv venv

# On Windows:
venv\Scripts\activate
# On macOS/Linux:
source venv/bin/activate

pip install -r requirements.txt
python main.py
```

Backend running at http://localhost:8000

---

## Project Layout

```
├── app/               # Next.js frontend
├── components/        # React components
├── backend/           # FastAPI server
├── docker-compose.yml # Multi-container setup
└── examples/          # Test data
```

---

## Key URLs

| Service | URL |
|---------|-----|
| Frontend | http://localhost:3000 |
| Backend API | http://localhost:8000 |
| API Docs | http://localhost:8000/docs |
| Health Check | http://localhost:8000/health |

---

## Testing the API

### Test File Upload

```bash
curl -X POST http://localhost:8000/upload \
  -F "file=@examples/sample_sales_data.csv" \
  -F "recipient_email=your_email@gmail.com"
```

### View API Documentation

Open http://localhost:8000/docs in your browser for interactive API explorer.

---

## Troubleshooting

### Port Already in Use

```bash
# Find what's using port 3000
lsof -i :3000

# Find what's using port 8000
lsof -i :8000

# Kill the process
kill -9 <PID>
```

### Email Not Sending

1. Check `SENDER_PASSWORD` is App Password, not regular password
2. Check `SMTP_PORT=587` (not 465 or 25)
3. Check backend logs: `docker-compose logs backend`

### API Connection Error

1. Ensure backend is running: `curl http://localhost:8000/health`
2. Check `NEXT_PUBLIC_API_URL` is set to `http://localhost:8000`
3. Check CORS in backend logs

### Docker Build Fails

```bash
# Clear cache and rebuild
docker-compose down
docker system prune -a
docker-compose up --build
```

---

## Next Steps

- Read [README.md](README.md) for full documentation
- Check [DEPLOYMENT.md](DEPLOYMENT.md) for production setup
- Explore [backend/main.py](backend/main.py) to understand the API
- Customize [backend/ai_service.py](backend/ai_service.py) for your use case

---

## Common Customizations

### Change AI Model

Edit `backend/ai_service.py`:
```python
model = genai.GenerativeModel("gemini-1.5-pro")  # Use better model
```

### Custom Summary Prompt

Edit `_build_summary_prompt()` in `backend/ai_service.py`:
```python
custom_prompt = "Analyze this data and focus on..."
```

### Change Email Template

Edit `_create_email_body()` in `backend/email_service.py`:
```python
# Customize the HTML email format
```

### Adjust File Size Limit

In `backend/main.py`:
```python
if len(contents) > 50 * 1024 * 1024:  # Change to 50MB
```

---

## Performance Tips

### Development
- Keep both servers running for hot reload
- Use browser DevTools for frontend debugging
- Check backend logs in separate terminal

### Production
- Use Vercel for frontend (auto-scales)
- Use Render Pro plan for backend if > 50 users
- Enable caching for identical files
- Monitor both services regularly

---

## File Structure Explanation

```
# Frontend Code
app/page.tsx           - Main UI page
components/upload-form.tsx - Upload form component
lib/api-client.ts      - API communication

# Backend Code  
backend/main.py        - FastAPI application
backend/file_parser.py - Parse CSV/Excel files
backend/ai_service.py  - Google Gemini integration
backend/email_service.py - Email delivery

# Configuration
docker-compose.yml     - Local development setup
vercel.json           - Production frontend config
render.yaml           - Production backend config
.env.example          - Template for env vars
```

---

## System Requirements

- **Node.js**: 20+ (for frontend)
- **Python**: 3.11+ (for backend)
- **Docker**: Latest (optional, for easy setup)
- **RAM**: 2GB minimum (4GB recommended)
- **Disk**: 2GB free space
- **Internet**: For API calls to Gemini and SMTP

---

## One-Line Summary

Upload CSV → AI Analysis → Email Summary

That's it! 🚀

---

Need help? Check README.md or open an issue on GitHub.
