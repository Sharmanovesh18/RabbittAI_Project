# How to Use Sales Insight Automator

## Table of Contents
1. [Getting Started](#getting-started)
2. [Local Development](#local-development)
3. [Using the Application](#using-the-application)
4. [Step-by-Step Walkthrough](#step-by-step-walkthrough)
5. [Troubleshooting](#troubleshooting)
6. [Example Workflows](#example-workflows)

---

## Getting Started

### Option 1: Local Development (Fastest)

#### Prerequisites
- Docker and Docker Compose installed
- Google Gemini API key (get free at https://ai.google.dev)
- Email service credentials (Gmail, SendGrid, or SMTP)

#### Quick Start (2 minutes)

```bash
# 1. Clone the repository (or download the project)
cd sales-insight-automator

# 2. Create environment file
cp .env.example .env

# 3. Add your credentials to .env
# GOOGLE_API_KEY=your_gemini_key_here
# EMAIL_USER=your_email@gmail.com
# EMAIL_PASSWORD=your_app_password

# 4. Start with Docker Compose
docker-compose up

# 5. Open browser
# Frontend: http://localhost:3000
# Backend API Docs: http://localhost:8000/docs
```

**Done!** The app is now running.

---

### Option 2: Deployed Online (After Setup)

1. **Frontend**: Visit your Vercel deployment URL
2. **Backend**: Runs on Render (automatic health checks)
3. **Email**: Sent through configured SMTP/SendGrid service

---

## Local Development

### Starting the Services Separately

If you prefer not to use Docker Compose:

#### Backend (FastAPI)
```bash
cd backend

# 1. Create virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# 2. Install dependencies
pip install -r requirements.txt

# 3. Set environment variables
export GOOGLE_API_KEY="your_key"
export EMAIL_USER="your_email"
export EMAIL_PASSWORD="your_password"

# 4. Run server
uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

API will be available at: http://localhost:8000

#### Frontend (Next.js)
```bash
# In project root directory

# 1. Install dependencies
npm install  # or pnpm install

# 2. Create .env.local
echo "NEXT_PUBLIC_API_URL=http://localhost:8000" > .env.local

# 3. Run development server
npm run dev

# 4. Open browser
# http://localhost:3000
```

Frontend will be available at: http://localhost:3000

---

## Using the Application

### The User Interface

```
┌─────────────────────────────────────────┐
│      Sales Insight Automator            │
│                                         │
│   📊 Analyze Your Sales Data           │
│                                         │
│  ┌─────────────────────────────────┐  │
│  │  Drag & drop your CSV/Excel     │  │
│  │  or click to select file         │  │
│  └─────────────────────────────────┘  │
│                                         │
│  Email Address: [___________________]  │
│                                         │
│  [    Analyze My Sales Data    ]      │
│                                         │
│  Status: Ready ✓                        │
│                                         │
└─────────────────────────────────────────┘
```

### Interface Elements

| Element | Purpose |
|---------|---------|
| **File Upload Area** | Drop CSV/Excel files or click to browse |
| **Email Input Field** | Where the summary will be sent |
| **Analyze Button** | Submits the file for processing |
| **Status Message** | Shows current state: Ready, Uploading, Analyzing, Sending, Done, or Error |

---

## Step-by-Step Walkthrough

### Scenario: Analyzing Q1 Sales Data

#### Step 1: Prepare Your Data File

Your sales data should be in CSV or Excel format with columns like:

**Example CSV (sales_q1.csv):**
```
Date,Region,Product,Category,Revenue,Units,Customer
2024-01-01,North America,Widget A,Electronics,$50000,150,Acme Corp
2024-01-02,Europe,Widget B,Electronics,$35000,120,Tech Inc
2024-01-03,Asia,Widget A,Electronics,$42000,140,Global Solutions
2024-01-04,North America,Gadget X,Hardware,$28000,85,LocalBiz
...
```

**✓ Accepted Formats:**
- .csv (Comma-separated values)
- .xlsx (Excel 2007+)
- .xls (Excel 97-2003)

**✗ File Limits:**
- Maximum file size: 10 MB
- Maximum rows: No hard limit (but 100K+ rows may take longer to analyze)
- Minimum rows: 2 (header + 1 data row)

#### Step 2: Open the Application

```
1. Navigate to http://localhost:3000 (local) or your Vercel URL (production)
2. You'll see the upload interface
3. Status should show "Ready ✓"
```

#### Step 3: Upload Your Sales File

**Method A: Drag and Drop**
```
1. Drag your CSV/Excel file from your computer
2. Drop it on the upload area
3. File preview appears below the upload zone
```

**Method B: Click to Browse**
```
1. Click on the upload area
2. File browser opens
3. Select your CSV or Excel file
4. Click "Open"
```

#### Step 4: Enter Email Address

```
1. Click on the "Email Address" input field
2. Type the email where you want to receive the analysis
   Example: john.sales@company.com
3. The field validates automatically
4. Green checkmark appears when valid
```

#### Step 5: Start Analysis

```
1. Click the "Analyze My Sales Data" button
2. Status changes to "Uploading..." (file being sent to backend)
```

#### Step 6: Wait for Processing

Watch the status updates:

```
Status Updates Sequence:
├─ Uploading... (1-2 seconds)
│  └─ File being transferred to backend
│
├─ Analyzing... (5-15 seconds)
│  └─ AI processing your sales data
│
├─ Sending Email... (2-5 seconds)
│  └─ Email being delivered
│
└─ ✓ Success! Check your email.
   └─ Analysis complete, check inbox
```

#### Step 7: Check Your Email

Open your email client and look for:

```
From: noreply@salesinsight.com
Subject: AI Generated Sales Summary
Date: [Current timestamp]

---

Dear Sales Professional,

Your sales analysis for Q1 2024 has been completed.

**Sales Analysis Summary**

Your dataset contains 1,200 sales records spanning January through March 2024, 
with total revenue of $3.2M across 4 regions and 8 products.

Key Findings:
- Top performing region: North America ($1.4M, 44% of total)
- Best product: Widget A ($980K revenue, 5% growth vs Q4 2023)
- Average transaction value: $2,667
- Growth trends: Consistent 3% MoM growth
- Anomalies: Asia region shows unexpected spike on March 15th

Regional Breakdown:
- North America: $1,400,000 (43.75%)
- Europe: $980,000 (30.63%)
- Asia: $650,000 (20.31%)
- Other: $170,000 (5.31%)

Files analyzed:
- File name: sales_q1.csv
- Upload time: 2024-03-11 14:32:00
- Total rows: 1,200
- Total columns: 7

---

Regards,
Sales Insight Automator
```

---

## Troubleshooting

### Issue: "File type not supported"

**Problem:** You uploaded a .txt, .json, or other non-CSV/Excel file

**Solution:**
1. Make sure your file is CSV (.csv) or Excel (.xlsx, .xls)
2. If you have data in another format:
   - Open in Excel or Google Sheets
   - Save as CSV or .xlsx
   - Re-upload

---

### Issue: "File size exceeds 10MB"

**Problem:** Your sales file is larger than allowed

**Solution:**
1. Split your data into smaller files (by date range or region)
2. Upload and analyze separately
3. Combine insights manually

Example:
```
sales_jan.csv (3MB) ─┐
sales_feb.csv (3MB) ─├─→ Upload separately
sales_mar.csv (3MB) ─┘
```

---

### Issue: "Email address invalid"

**Problem:** Email format is incorrect

**Solution:**
1. Check for typos (common: @gmial.com instead of @gmail.com)
2. Use format: user@domain.com
3. Valid examples:
   - john@company.com ✓
   - sales.manager+team@business.co.uk ✓
   - Invalid: john@company ✗
   - Invalid: @company.com ✗

---

### Issue: "Email not received"

**Problem:** Summary was analyzed but email didn't arrive

**Check (in order):**

```
1. Check Spam/Junk Folder
   └─ Might be marked as spam
   
2. Verify Email Address
   └─ Make sure you entered it correctly
   
3. Check Backend Logs
   └─ Run: docker-compose logs backend
   └─ Look for email delivery errors
   
4. Verify Email Credentials
   └─ If using Gmail, enable 2FA and use App Password
   └─ If using SendGrid, verify API key is valid
```

---

### Issue: "Analysis shows but status says 'Error'"

**Problem:** Process failed at some stage

**Check the error message:**

| Error Message | Meaning | Solution |
|---|---|---|
| "Invalid file structure" | CSV is malformed | Ensure no special characters in headers |
| "API rate limited" | Too many requests | Wait 5 minutes, try again |
| "Gmail authentication failed" | Email credentials wrong | Update .env with correct credentials |
| "Network timeout" | Backend not responding | Check if backend is running: `docker-compose logs` |

---

### Issue: Backend Not Starting

**Problem:** Docker fails to start backend service

```bash
# Check for errors
docker-compose logs backend

# Common fixes:
# 1. Port 8000 already in use
docker-compose down
docker system prune
docker-compose up

# 2. Missing environment variables
cp backend/.env.example backend/.env
# Then edit .env with your credentials
docker-compose up

# 3. Python dependencies issue
docker-compose down
docker-compose build --no-cache
docker-compose up
```

---

### Issue: Frontend Shows "Cannot Connect to API"

**Problem:** Frontend can't reach backend

**Check:**

```bash
# 1. Backend is running
docker-compose logs backend | grep "Uvicorn running"

# 2. CORS is configured
# Edit backend/main.py - should have:
# allow_origins=["http://localhost:3000", "https://yourdomain.com"]

# 3. Network connectivity
curl http://localhost:8000/docs
# Should see Swagger UI

# 4. Environment variable
echo $NEXT_PUBLIC_API_URL
# Should output: http://localhost:8000
```

---

## Example Workflows

### Workflow 1: Daily Sales Summary

**Goal:** Analyze sales every morning, get email summary

```
Monday 9:00 AM
├─ Export sales data from CRM (Friday-Sunday)
├─ Save as sales_weekend.csv
├─ Upload to app
├─ Receive summary in 30 seconds
└─ Review trends with team in standup
```

**Files used:**
- `examples/sample_sales_data.csv` (template)

---

### Workflow 2: Monthly Executive Report

**Goal:** Generate comprehensive monthly analysis

```
Month End (Last Day of Month)
├─ Export monthly sales.xlsx from ERP system
├─ Run through Sales Insight Automator
├─ Send summary to CEO email
├─ Forward email to board members
└─ Use insights for monthly reviews
```

**Tips:**
- Include all necessary columns: Date, Region, Product, Revenue, Customer
- Clean data before uploading (remove duplicates, fix formats)
- Schedule this as a calendar reminder

---

### Workflow 3: Regional Comparison

**Goal:** Compare performance across regions

```
Quarterly Analysis
├─ Export Region A sales: sales_region_a.csv
├─ Export Region B sales: sales_region_b.csv
├─ Export Region C sales: sales_region_c.csv
├─ Upload each separately to get individual summaries
├─ Email to: regional_managers@company.com
└─ Discuss results in regional sync meeting
```

---

### Workflow 4: Product Line Analysis

**Goal:** Understand which products are performing

```
Product Review
├─ Filter data by Product: electronics_sales.csv
├─ Filter data by Product: furniture_sales.csv
├─ Upload each to get AI analysis
├─ Compare summaries
└─ Adjust marketing budget accordingly
```

---

## Best Practices

### Data Preparation

```
✓ DO:
- Include descriptive column headers (Date, Revenue, Region, Product)
- Use consistent date format (2024-01-15, not 1/15/24)
- Use numbers for numeric columns (50000 not $50,000)
- Remove empty rows and columns
- Ensure at least 10-20 rows for meaningful analysis

✗ DON'T:
- Include sensitive data you don't want in email
- Use special characters in column names
- Mix different date formats in same column
- Include formulas (convert to values first)
- Upload password-protected files
```

### Frequency of Use

```
Recommended Schedule:

Daily:     Sales dashboards, quick checks
Weekly:    Team performance reviews
Monthly:   Executive reporting
Quarterly: Strategic planning
Annually:  Year-over-year comparisons
```

### Privacy & Security

```
⚠️  Important:
- Summaries contain data insights, not raw data
- Email is sent via your configured SMTP/SendGrid
- Files are processed and deleted (not stored)
- API keys should never be shared
- Keep .env file private (never commit to git)
```

---

## Getting Help

### API Documentation

**Access interactive docs:**
```
Local: http://localhost:8000/docs
```

This shows all available endpoints, request/response formats, and lets you test the API directly.

### Common Endpoints

| Method | Endpoint | Purpose |
|--------|----------|---------|
| POST | `/upload` | Main endpoint for file analysis |
| GET | `/health` | Check if backend is running |
| GET | `/docs` | Swagger UI documentation |
| GET | `/openapi.json` | OpenAPI schema |

### Example API Request (Advanced)

```bash
curl -X POST http://localhost:8000/upload \
  -F "file=@sales_data.csv" \
  -F "recipient_email=john@company.com"

# Response:
{
  "status": "success",
  "message": "Analysis complete. Email sent successfully.",
  "file_path": "uploads/sales_data_20240311_143200.csv",
  "analysis": "Your dataset contains 1,200 sales records..."
}
```

---

## Next Steps

After using the app:

1. **Review Results:** Check email for AI insights
2. **Take Action:** Use insights for business decisions
3. **Refine Data:** Improve data quality for better analysis
4. **Scale Up:** Deploy to production (Vercel + Render)
5. **Automate:** Schedule regular analysis runs

---

## Support

For issues or questions:

1. Check this guide's troubleshooting section
2. Review API docs at `/docs`
3. Check logs: `docker-compose logs`
4. Refer to QUICKSTART.md for setup issues
5. Check DEPLOYMENT.md for production deployment

---

**Ready to get started?** Upload your first sales file now!
