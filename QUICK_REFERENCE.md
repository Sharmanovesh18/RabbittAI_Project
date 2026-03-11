# Sales Insight Automator - Quick Reference Card

## 📋 TL;DR - In 30 Seconds

```
1. Start app:  docker-compose up
2. Open:       http://localhost:3000
3. Upload:     CSV or Excel sales file
4. Enter:      Email address
5. Click:      "Analyze My Sales Data"
6. Wait:       30 seconds
7. Check:      Your email inbox
```

---

## 🚀 Quick Start Commands

### Local Development
```bash
# Start everything
docker-compose up

# Stop everything
docker-compose down

# View logs
docker-compose logs backend
docker-compose logs frontend

# Rebuild (if changes made)
docker-compose up --build
```

### URLs
| Service | URL | Purpose |
|---------|-----|---------|
| Frontend | http://localhost:3000 | Web app |
| Backend | http://localhost:8000 | API server |
| API Docs | http://localhost:8000/docs | Interactive documentation |

---

## 📁 Supported File Formats

| Format | Extension | Max Size | Status |
|--------|-----------|----------|--------|
| CSV | .csv | 10 MB | ✓ |
| Excel | .xlsx | 10 MB | ✓ |
| Excel | .xls | 10 MB | ✓ |
| Text | .txt | - | ✗ |
| JSON | .json | - | ✗ |

---

## ⚙️ Configuration (3 Steps)

```bash
# 1. Copy example config
cp .env.example .env
cp backend/.env.example backend/.env

# 2. Edit .env with your credentials
nano .env
# Required:
# - GOOGLE_API_KEY
# - EMAIL_USER
# - EMAIL_PASSWORD

# 3. Start app
docker-compose up
```

---

## 🔑 Environment Variables Needed

| Variable | Where to Get | Example |
|----------|-------------|---------|
| `GOOGLE_API_KEY` | https://ai.google.dev | `AIzaSy...` |
| `EMAIL_USER` | Your email | `your@gmail.com` |
| `EMAIL_PASSWORD` | Gmail App Password | `xxxx xxxx xxxx xxxx` |
| `EMAIL_SMTP_HOST` | Email provider | `smtp.gmail.com` |
| `EMAIL_SMTP_PORT` | Email provider | `587` |

**Gmail Setup:** https://support.google.com/mail/answer/185833

---

## 📊 Using the App

### Upload File
```
Click area OR Drag & drop CSV/Excel
↓
File selected (shows name and size)
↓
Ready to proceed
```

### Enter Email
```
Click email input field
↓
Type: user@company.com
↓
Green checkmark = valid
```

### Analyze
```
Click "Analyze My Sales Data" button
↓
Status: "Uploading..." → "Analyzing..." → "Sending..."
↓
Success! Check your email
```

---

## ✅ What You'll Receive

Email contains:
- ✓ Executive summary (2-3 paragraphs)
- ✓ Revenue trends and patterns
- ✓ Top performers (products/regions)
- ✓ Growth rates and anomalies
- ✓ File metadata (rows, columns, date)
- ✓ Timestamp of analysis

**Example snippet:**
```
Your dataset contains 1,200 sales records spanning January 
through March 2024, with total revenue of $3.2M. Top region: 
North America at 44%. Best product: Widget A with $980K revenue 
showing 5% growth. Anomaly detected: Asia region spike on March 15th.
```

---

## 🐛 Troubleshooting Quick Fixes

| Problem | Quick Fix |
|---------|-----------|
| **Port already in use** | `docker-compose down && docker-compose up` |
| **Backend won't start** | Check logs: `docker-compose logs backend` |
| **Email not received** | Check spam folder, verify email address |
| **"Cannot connect to API"** | Ensure backend is running: `docker-compose logs` |
| **File too large** | Keep under 10 MB, split if needed |
| **API rate limited** | Wait 5 minutes before retry |

---

## 📝 File Format Requirements

### Minimal Valid CSV
```csv
Date,Region,Product,Revenue
2024-01-01,North America,Widget A,50000
2024-01-02,Europe,Widget B,35000
```

### Recommended Columns
```csv
Date,Region,Product,Category,Revenue,Units,Customer,Growth%
2024-01-01,North America,Widget A,Electronics,50000,150,Acme Corp,5.2%
2024-01-02,Europe,Widget B,Hardware,35000,120,Tech Inc,3.1%
```

### Data Quality Tips
- No empty rows or columns
- Consistent date format (YYYY-MM-DD)
- Numeric values without $ or commas
- No leading/trailing spaces
- At least 10 rows for meaningful analysis

---

## 🌐 Deployment

### Deploy Frontend (Vercel)
```bash
# 1. Push to GitHub
git push origin main

# 2. Connect Vercel
# Go to vercel.com, import repo

# 3. Add environment variable
NEXT_PUBLIC_API_URL=https://your-backend.render.com
```

### Deploy Backend (Render)
```bash
# 1. Create Render account
# 2. New Web Service → Connect GitHub
# 3. Select backend folder
# 4. Add environment variables (from .env)
# 5. Deploy
```

**Time to deploy:** ~5 minutes for each service

---

## 📊 Example Workflows

### Daily Analysis
```
1. Export sales from CRM
2. Save as sales_daily.csv
3. Upload to app
4. Email summary sent
5. Review in team standup
```

### Monthly Report
```
1. Export full month data
2. Upload sales_march.xlsx
3. Email sent to management
4. Share insights with team
5. Plan next month actions
```

### Regional Comparison
```
1. Export sales_region_a.csv
2. Export sales_region_b.csv
3. Upload each separately
4. Compare email summaries
5. Identify best practices
```

---

## 🔒 Security Checklist

- [ ] `.env` file created (never commit to git)
- [ ] API keys set (GOOGLE_API_KEY, EMAIL_PASSWORD)
- [ ] Email credentials verified
- [ ] Backend health check passing
- [ ] CORS configured for your domain
- [ ] File validation enabled (10 MB limit)
- [ ] Rate limiting enabled (10 req/min)

---

## 📞 Getting Help

| Topic | Location |
|-------|----------|
| Full usage guide | `HOW_TO_USE.md` |
| Setup issues | `QUICKSTART.md` |
| Deployment | `DEPLOYMENT.md` |
| Architecture details | `ARCHITECTURE.md` |
| API reference | `/docs` endpoint |

---

## 🎯 Success Indicators

✓ Backend running: `curl http://localhost:8000/health`
✓ Frontend loads: Open http://localhost:3000 in browser
✓ File uploads work: Status shows "Uploading..."
✓ Email received: Check inbox within 60 seconds
✓ Analysis shown: Email contains AI summary

---

## 💡 Pro Tips

1. **Test First:** Use `examples/sample_sales_data.csv` to test
2. **Batch Analysis:** Upload multiple files for comparison
3. **Schedule It:** Use cron jobs to automate daily uploads
4. **Quality Data:** Better data = better insights
5. **Share Results:** Forward emails to stakeholders
6. **Monitor API:** Check `/docs` for rate limit headers

---

## 📊 Typical Analysis Time

| File Size | Parse Time | AI Analysis | Email Send | Total |
|-----------|-----------|------------|-----------|-------|
| 1 MB | 0.5s | 3-5s | 1-2s | 5-7s |
| 5 MB | 1s | 8-10s | 1-2s | 10-13s |
| 10 MB | 2s | 15-20s | 1-2s | 18-23s |

---

**Ready to use? Start with `docker-compose up` and open http://localhost:3000**
