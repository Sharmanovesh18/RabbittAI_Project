# Setup Checklist - Sales Insight Automator

Complete this checklist to get your Sales Insight Automator up and running.

## Prerequisites Check

- [ ] Node.js 20+ installed (`node --version`)
- [ ] Python 3.11+ installed (`python --version`)
- [ ] Git installed and configured
- [ ] Docker installed (optional, for easy setup)
- [ ] Text editor or IDE ready
- [ ] Internet connection (for API calls)
- [ ] Gmail account (for email delivery)

## Step 1: Clone & Setup (5 minutes)

- [ ] Clone repository: `git clone <repo-url>`
- [ ] Navigate to project: `cd sales-insight-automator`
- [ ] Copy environment files:
  ```bash
  cp .env.example .env
  cp backend/.env.example backend/.env
  ```
- [ ] Review project structure (optional)

## Step 2: Get Credentials (10 minutes)

### Google Gemini API Key

- [ ] Go to https://ai.google.dev/
- [ ] Click "Get API Key"
- [ ] Create new API key in Google Cloud Console
- [ ] Copy the API key
- [ ] Add to `.env`: `NEXT_PUBLIC_API_URL=http://localhost:8000`
- [ ] Add to `backend/.env`: `GEMINI_API_KEY=<your-key>`

### Gmail Setup

- [ ] Sign into Gmail account
- [ ] Go to https://myaccount.google.com
- [ ] Click "Security" in left sidebar
- [ ] Enable "2-Step Verification" if not enabled
- [ ] Go back to Security → "App passwords"
- [ ] Select App: **Mail** and Device: **Windows/Mac/Linux**
- [ ] Click Generate
- [ ] Copy the 16-character password
- [ ] Add to `backend/.env`:
  - `SENDER_EMAIL=your_email@gmail.com`
  - `SENDER_PASSWORD=<16-char-password>`

### Verify Credentials

- [ ] GEMINI_API_KEY is set ✓
- [ ] SENDER_EMAIL is set ✓
- [ ] SENDER_PASSWORD is set ✓

## Step 3: Configuration (5 minutes)

### Frontend Configuration

In `.env`:
```
NEXT_PUBLIC_API_URL=http://localhost:8000
```

- [ ] Set NEXT_PUBLIC_API_URL to backend URL
- [ ] Verify it's set correctly

### Backend Configuration

In `backend/.env`:
```
PORT=8000
DEBUG=False
ENVIRONMENT=development
GEMINI_API_KEY=<your-key>
SMTP_SERVER=smtp.gmail.com
SMTP_PORT=587
SENDER_EMAIL=your_email@gmail.com
SENDER_PASSWORD=<app-password>
FRONTEND_URL=http://localhost:3000
```

- [ ] GEMINI_API_KEY is set ✓
- [ ] SENDER_EMAIL is set ✓
- [ ] SENDER_PASSWORD is set ✓
- [ ] SMTP_SERVER is smtp.gmail.com ✓
- [ ] FRONTEND_URL is correct ✓
- [ ] All variables are filled (no placeholders) ✓

## Step 4: Choose Setup Method

### Option A: Docker Setup (Easiest)

- [ ] Docker is installed and running
- [ ] Execute: `docker-compose up --build`
- [ ] Wait for both services to start
- [ ] Check logs for any errors
- [ ] Proceed to Step 5

### Option B: Local Development Setup

#### Frontend Setup:
- [ ] Execute: `npm install` (or `pnpm install`)
- [ ] Execute: `npm run dev`
- [ ] Verify running at http://localhost:3000
- [ ] Keep terminal open

#### Backend Setup (in new terminal):
- [ ] Navigate to backend folder: `cd backend`
- [ ] Create venv: `python -m venv venv`
- [ ] Activate venv:
  - Windows: `venv\Scripts\activate`
  - macOS/Linux: `source venv/bin/activate`
- [ ] Install deps: `pip install -r requirements.txt`
- [ ] Run server: `python main.py`
- [ ] Verify running at http://localhost:8000

## Step 5: Verify Installation

### Check Frontend
- [ ] Open http://localhost:3000 in browser
- [ ] You see the upload form
- [ ] No errors in console (DevTools → Console)

### Check Backend
- [ ] Open http://localhost:8000/health
- [ ] You see: `{"status":"healthy","service":"Sales Insight Automator"}`
- [ ] No errors in backend terminal

### Check API Documentation
- [ ] Open http://localhost:8000/docs
- [ ] Swagger UI loads
- [ ] You can see `/upload` endpoint

## Step 6: Test with Sample Data

- [ ] Download sample CSV: `examples/sample_sales_data.csv`
- [ ] Open http://localhost:3000
- [ ] Click on file upload area
- [ ] Select the sample CSV file
- [ ] File appears as selected (shows filename)
- [ ] Enter a test email address
- [ ] Click "Analyze & Send Summary"
- [ ] Observe loading state (spinner appears)
- [ ] Wait for response (10-20 seconds)

### Verify Success

- [ ] See success message with email confirmation
- [ ] Summary preview appears below button
- [ ] Check your email inbox (may take 30 seconds)
- [ ] Email contains the analysis summary
- [ ] Email formatting looks good

## Step 7: Troubleshooting (If Needed)

### Issue: "Cannot connect to backend"
- [ ] Verify backend is running: `curl http://localhost:8000/health`
- [ ] Check NEXT_PUBLIC_API_URL in `.env`
- [ ] Verify no typos in URL
- [ ] Check frontend console (DevTools) for CORS errors

### Issue: "Invalid API Key"
- [ ] Verify GEMINI_API_KEY in `backend/.env`
- [ ] Check it matches your actual key
- [ ] No extra spaces or quotes around key
- [ ] Restart backend after changing

### Issue: "Email not sending"
- [ ] Verify SENDER_EMAIL is set
- [ ] Verify SENDER_PASSWORD is 16-char app password (not regular password)
- [ ] Verify Gmail 2-factor auth is enabled
- [ ] Check backend logs for SMTP errors
- [ ] Verify SMTP_PORT=587

### Issue: "File upload fails"
- [ ] Verify file is CSV or XLSX format
- [ ] Verify file size is under 10MB
- [ ] Verify no special characters in filename
- [ ] Try with sample_sales_data.csv

### More Help
- [ ] Review QUICKSTART.md
- [ ] Review README.md Troubleshooting section
- [ ] Check backend logs: `docker-compose logs backend`
- [ ] Check frontend console: Browser DevTools

## Step 8: Commit Code (Version Control)

- [ ] Initialize git if not done: `git init`
- [ ] Create `.gitignore` (include .env files!)
- [ ] Add files: `git add .`
- [ ] Create initial commit: `git commit -m "Initial commit: Sales Insight Automator"`
- [ ] Add remote: `git remote add origin <your-repo-url>`
- [ ] Push to GitHub: `git push -u origin main`

## Step 9: Ready for Deployment? (Optional)

### Prepare for Vercel (Frontend)
- [ ] Push code to GitHub
- [ ] Create Vercel account: https://vercel.com
- [ ] Connect GitHub repository
- [ ] Set environment variables in Vercel:
  - [ ] `NEXT_PUBLIC_API_URL=<your-render-backend-url>`
- [ ] Deploy on Vercel

### Prepare for Render (Backend)
- [ ] Create Render account: https://render.com
- [ ] Create new Web Service
- [ ] Connect GitHub repository
- [ ] Select Python environment
- [ ] Set environment variables in Render:
  - [ ] `GEMINI_API_KEY=<your-key>`
  - [ ] `SENDER_EMAIL=<your-email>`
  - [ ] `SENDER_PASSWORD=<app-password>`
  - [ ] `FRONTEND_URL=<your-vercel-url>`
- [ ] Deploy on Render

For detailed deployment instructions, see DEPLOYMENT.md

## Step 10: Customization (Optional)

### Modify AI Prompt
- [ ] Edit `backend/ai_service.py`
- [ ] Find `_build_summary_prompt()` function
- [ ] Modify prompt text to your needs
- [ ] Restart backend

### Customize Email Template
- [ ] Edit `backend/email_service.py`
- [ ] Find `_create_email_body()` function
- [ ] Modify HTML template
- [ ] Restart backend

### Update UI/Colors
- [ ] Edit `app/globals.css` for colors
- [ ] Edit components in `components/` for layout
- [ ] Edit `app/page.tsx` for content
- [ ] Frontend auto-reloads in dev mode

### Change File Size Limit
- [ ] Edit `backend/main.py`
- [ ] Find file size check (line ~78)
- [ ] Change `10 * 1024 * 1024` to desired size
- [ ] Restart backend

## Final Verification

- [ ] Frontend loads at http://localhost:3000 ✓
- [ ] Backend healthy at http://localhost:8000/health ✓
- [ ] API docs work at http://localhost:8000/docs ✓
- [ ] File upload works with sample data ✓
- [ ] Email is received in inbox ✓
- [ ] All environment variables are set ✓
- [ ] No error messages in logs ✓
- [ ] Code is committed to git ✓

## Success! 🎉

You're ready to:
- ✅ Use the application locally
- ✅ Test with your own data
- ✅ Deploy to production
- ✅ Customize as needed
- ✅ Share with your team

## Next Steps

1. **Daily Use**: Test with various sales data files
2. **Customization**: Modify prompts and styling
3. **Integration**: Connect to your systems (optional)
4. **Deployment**: Follow DEPLOYMENT.md for production
5. **Monitoring**: Set up logs and alerts

## Quick Reference

### Important URLs
- Frontend: http://localhost:3000
- Backend: http://localhost:8000
- Swagger Docs: http://localhost:8000/docs

### Important Files
- Frontend: `app/page.tsx`, `components/`
- Backend: `backend/main.py`
- Config: `.env`, `backend/.env`
- Docker: `docker-compose.yml`

### Important Credentials Needed
1. Google Gemini API Key
2. Gmail address + App Password
3. SMTP credentials (Gmail by default)

### Commands to Remember
```bash
# Start with Docker (easiest)
docker-compose up --build

# Start locally
npm run dev          # Terminal 1: Frontend
cd backend && python main.py  # Terminal 2: Backend

# View API docs
open http://localhost:8000/docs

# Check health
curl http://localhost:8000/health
```

---

## Checklist Status

**Total Steps**: 10 main steps with sub-items
**Estimated Time**: 30-45 minutes
**Difficulty**: Beginner-Friendly

When you've completed all items, you have a fully functional Sales Insight Automator!

---

**Questions?** Check:
- QUICKSTART.md - Fast setup guide
- README.md - Complete documentation
- ARCHITECTURE.md - Technical details
- Backend logs - for specific errors

**You've got this!** 🚀
