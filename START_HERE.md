# Sales Insight Automator - START HERE

Welcome! This document will guide you through using the Sales Insight Automator application.

---

## 🎯 What Is This App?

The **Sales Insight Automator** is a web application that:

1. **Accepts** your sales data (CSV or Excel file)
2. **Analyzes** it using AI (Google Gemini)
3. **Sends** a professional summary to your email

**Result:** Professional sales insights in under 30 seconds!

---

## ⚡ Quick Start (2 minutes)

### The Absolute Fastest Way to Start

```bash
# 1. Navigate to project folder
cd sales-insight-automator

# 2. Start the application
docker-compose up

# 3. Open browser
http://localhost:3000

# 4. Upload a sales file (CSV or Excel)

# 5. Enter your email

# 6. Click "Analyze My Sales Data"

# 7. Check your email in 30 seconds!
```

**That's it!** The app is now running and ready to use.

---

## 📚 Documentation Guide

Depending on what you need, read these in order:

### For First-Time Users
1. **This file** (you're reading it now)
2. **HOW_TO_USE.md** - Complete step-by-step guide
3. **QUICK_REFERENCE.md** - Cheat sheet with common tasks

### For Setup & Configuration
1. **QUICKSTART.md** - Fast setup guide (5 minutes)
2. **SETUP_CHECKLIST.md** - Interactive checklist for configuration

### For Deployment
1. **DEPLOYMENT.md** - How to deploy to Vercel & Render

### For Technical Details
1. **ARCHITECTURE.md** - How everything works under the hood
2. **VISUAL_FLOW.md** - See the complete flow with diagrams

### For Reference
1. **README.md** - Complete project documentation
2. **QUICK_REFERENCE.md** - Quick commands and facts
3. **PROJECT_SUMMARY.md** - What's in the project

---

## 🚀 Getting Started (5 Minutes)

### Step 1: Prerequisites Check

You need:
- ✓ Docker and Docker Compose installed
- ✓ Google Gemini API key (free at https://ai.google.dev)
- ✓ Email for receiving summaries
- ✓ Email credentials (Gmail App Password or SendGrid)

### Step 2: Copy Configuration Files

```bash
# Copy environment templates
cp .env.example .env
cp backend/.env.example backend/.env
```

### Step 3: Add Your Credentials

Edit `.env` and `backend/.env`:

```env
# .env (root)
NEXT_PUBLIC_API_URL=http://localhost:8000

# backend/.env
GOOGLE_API_KEY=AIzaSy...              # Get from Google AI Studio
EMAIL_USER=your-email@gmail.com
EMAIL_PASSWORD=xxxx xxxx xxxx xxxx    # Gmail App Password
EMAIL_SMTP_HOST=smtp.gmail.com
EMAIL_SMTP_PORT=587
```

**Get Gmail App Password:**
1. Go to myaccount.google.com
2. Enable 2-Factor Authentication
3. Create App Password for "Mail"
4. Use 16-character password in EMAIL_PASSWORD

### Step 4: Start Application

```bash
docker-compose up
```

**Wait for:** `Uvicorn running on http://0.0.0.0:8000`

### Step 5: Open in Browser

```
http://localhost:3000
```

**Status should show:** "Ready ✓"

---

## 💡 How to Use (Simple)

### The Basic Workflow

```
1. Open http://localhost:3000
2. Drag CSV/Excel file onto upload area
3. Type your email address
4. Click "Analyze My Sales Data"
5. Status shows progress...
6. Check email in 30 seconds!
```

### What You'll Receive

An email with:
- Executive summary (2-3 paragraphs)
- Revenue trends
- Top performers
- Regional insights
- Anomalies detected
- File metadata

### Example Email Content

```
Subject: AI Generated Sales Summary

Your dataset contains 1,200 sales records spanning January 
through March 2024 with total revenue of $3.2M. North America 
leads at 44% ($1.4M) while Widget A is the top product with 
$980K revenue showing 5% growth. An unusual spike was detected 
in the Asia region on March 15th worth investigating further.
```

---

## 🎯 Common Use Cases

### Daily Sales Review
```
Each morning:
1. Export yesterday's sales
2. Upload to app
3. Get summary emailed
4. Review with team
```

### Monthly Executive Report
```
End of month:
1. Export all sales for the month
2. Upload .xlsx file
3. Email sent to management
4. Use for strategic decisions
```

### Product Analysis
```
By product:
1. Filter sales by product type
2. Upload separate file
3. Get product-specific insights
4. Compare across products
```

### Regional Comparison
```
By region:
1. Export North America sales
2. Export Europe sales
3. Export Asia sales
4. Upload each separately
5. Compare email summaries
```

---

## ⚠️ Troubleshooting Quick Fixes

### "Port 3000/8000 already in use"
```bash
docker-compose down
docker system prune
docker-compose up
```

### "File type not supported"
Make sure file is `.csv` or `.xlsx`

### "Email not received"
1. Check spam folder
2. Check email was entered correctly
3. Verify email credentials in `.env`

### "Backend won't start"
```bash
docker-compose logs backend
# Look for error messages
# Common: Missing environment variables
```

---

## 🔑 Key Files to Know

| File | Purpose |
|------|---------|
| `docker-compose.yml` | Starts frontend & backend |
| `backend/.env` | API keys and email config |
| `.env` | Frontend environment |
| `backend/main.py` | Backend application |
| `app/page.tsx` | Frontend application |

---

## 📖 Next Steps

### To Understand Everything
1. Read **QUICKSTART.md** for setup details
2. Read **HOW_TO_USE.md** for complete usage guide
3. Read **ARCHITECTURE.md** for technical details

### To Deploy to Production
1. Follow **DEPLOYMENT.md** step by step
2. Deploy frontend to Vercel
3. Deploy backend to Render

### To Customize
1. Edit colors in `app/globals.css`
2. Edit AI prompts in `backend/ai_service.py`
3. Modify email format in `backend/email_service.py`

### To Keep Learning
1. Check API docs: http://localhost:8000/docs
2. View backend logs: `docker-compose logs backend`
3. View frontend logs: `docker-compose logs frontend`

---

## ✅ Health Check

Confirm everything works:

```bash
# Backend health
curl http://localhost:8000/health

# API documentation
curl http://localhost:8000/docs

# Frontend loads
curl http://localhost:3000
```

All should respond with HTTP 200.

---

## 🆘 Getting Help

**Quick problems?** Check **QUICK_REFERENCE.md**

**Setup issues?** Check **SETUP_CHECKLIST.md**

**How to use?** Check **HOW_TO_USE.md**

**Deploy?** Check **DEPLOYMENT.md**

**Technical?** Check **ARCHITECTURE.md**

**Everything visual?** Check **VISUAL_FLOW.md**

---

## 🎉 You're Ready!

You now have a complete, production-ready sales analysis platform.

**Next action:**
1. Run `docker-compose up`
2. Open http://localhost:3000
3. Try it with the sample file: `examples/sample_sales_data.csv`
4. Check your email for results!

---

## 📊 Project Stats

- **Frontend:** Next.js 16 + React 19 + TypeScript
- **Backend:** FastAPI + Python 3.11
- **AI:** Google Gemini API
- **Email:** SMTP (Gmail/SendGrid/Custom)
- **Deployment:** Vercel (frontend) + Render (backend)
- **Code:** ~1,500 lines of production code
- **Docs:** ~3,500 lines of documentation

---

## 🚀 Ready?

```bash
# Start now!
docker-compose up

# Open browser
http://localhost:3000

# Upload your first file!
```

**Questions?** Read the appropriate guide above.

**Happy analyzing!** 🎉
