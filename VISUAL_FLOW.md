# Sales Insight Automator - Visual Flow Guide

## 🎯 Complete User Journey

```
START
  │
  ├─→ [User Opens App]
  │   http://localhost:3000
  │   ↓
  ├─→ [See Upload Interface]
  │   ┌─────────────────────────────────┐
  │   │   📊 Sales Insight Automator    │
  │   │                                 │
  │   │ Drag & drop CSV/Excel file      │
  │   │ [________________]              │
  │   │                                 │
  │   │ Email: [________________]       │
  │   │                                 │
  │   │ [   Analyze My Sales Data   ]   │
  │   │                                 │
  │   │ Status: Ready ✓                 │
  │   └─────────────────────────────────┘
  │   ↓
  ├─→ [User Actions - Choose One]
  │   ├─→ UPLOAD METHOD A: Drag & Drop
  │   │   │ 1. Drag file over upload zone
  │   │   │ 2. See file highlighted
  │   │   │ 3. Release mouse
  │   │   │ 4. File loads
  │   │   ↓
  │   │   [File Preview Shows]
  │   │   ├─ File name: sales.csv
  │   │   ├─ Size: 2.5 MB
  │   │   └─ Status: Ready
  │   │
  │   └─→ UPLOAD METHOD B: Click to Browse
  │       │ 1. Click upload area
  │       │ 2. File browser opens
  │       │ 3. Select CSV/Excel
  │       │ 4. Click Open
  │       ↓
  │       [File Preview Shows]
  │       ├─ File name: sales.xlsx
  │       ├─ Size: 3.2 MB
  │       └─ Status: Ready
  │   ↓
  ├─→ [User Enters Email]
  │   │ 1. Click email field
  │   │ 2. Type: john@company.com
  │   │ 3. Field validates
  │   │ 4. Green checkmark appears ✓
  │   ↓
  ├─→ [User Clicks Analyze]
  │   │ Button: "Analyze My Sales Data"
  │   ↓
  ├─→ [FRONTEND → BACKEND REQUEST]
  │   ├─ POST /upload
  │   ├─ Send: CSV file + email
  │   ├─ Size: Up to 10 MB
  │   └─ Timeout: 30 seconds
  │   ↓
  │   STATUS: "Uploading..." ⏳
  │   │ Progress: Sending file to server
  │   │ Time: 1-3 seconds
  │   ↓
  ├─→ [BACKEND PROCESSING]
  │   │
  │   ├─ STEP 1: Validate File
  │   │  ├─ Check file type (.csv or .xlsx)
  │   │  ├─ Check file size (< 10 MB)
  │   │  └─ Check email format
  │   │  ↓
  │   │
  │   ├─ STEP 2: Parse File
  │   │  ├─ Read CSV/Excel with Pandas
  │   │  ├─ Extract columns and data
  │   │  ├─ Calculate statistics
  │   │  │  ├─ Total rows: 1,200
  │   │  │  ├─ Total columns: 7
  │   │  │  └─ Date range: Jan-Mar 2024
  │   │  └─ Convert to text format
  │   │  ↓
  │   │
  │   ├─ STEP 3: AI Analysis
  │   │  ├─ Send data to Google Gemini API
  │   │  ├─ Prompt: "Analyze sales dataset..."
  │   │  ├─ AI generates insights:
  │   │  │  ├─ Revenue trends
  │   │  │  ├─ Top performers
  │   │  │  ├─ Regional analysis
  │   │  │  └─ Anomalies detected
  │   │  └─ Receive AI summary (2-3 paragraphs)
  │   │  ↓
  │   │
  │   └─ STEP 4: Prepare Email
  │      ├─ Format HTML email
  │      ├─ Include AI summary
  │      ├─ Add file metadata
  │      ├─ Add timestamp
  │      └─ Ready to send
  │      ↓
  │   STATUS: "Analyzing..." ⏳
  │   │ Progress: Generating AI insights
  │   │ Time: 5-15 seconds
  │   │ (depends on file size)
  │   ↓
  ├─→ [EMAIL SERVICE]
  │   │
  │   ├─ STEP 1: Connect to SMTP Server
  │   │  ├─ Provider: Gmail/SendGrid/Custom
  │   │  ├─ Authenticate with credentials
  │   │  └─ Establish TLS connection
  │   │  ↓
  │   │
  │   ├─ STEP 2: Format Email
  │   │  ├─ From: noreply@salesinsight.com
  │   │  ├─ To: john@company.com
  │   │  ├─ Subject: AI Generated Sales Summary
  │   │  ├─ Body: HTML formatted
  │   │  │  ├─ Title
  │   │  │  ├─ AI Summary (main content)
  │   │  │  ├─ Key metrics
  │   │  │  ├─ File info
  │   │  │  └─ Footer
  │   │  └─ Ready to send
  │   │  ↓
  │   │
  │   └─ STEP 3: Send Email
  │      ├─ Use SMTP library
  │      ├─ Transmit email
  │      ├─ Receive confirmation
  │      └─ Success!
  │      ↓
  │   STATUS: "Sending Email..." ⏳
  │   │ Progress: Delivering email
  │   │ Time: 1-3 seconds
  │   ↓
  ├─→ [FRONTEND RECEIVES RESPONSE]
  │   ├─ Response Status: 200 OK
  │   ├─ Message: "Success! Check your email."
  │   └─ Summary preview (optional)
  │   ↓
  │   STATUS: "✓ Success! Check your email." ✅
  │   ↓
  ├─→ [USER CHECKS EMAIL]
  │   ├─ Open email client
  │   ├─ Find inbox or spam folder
  │   ├─ Open email from system
  │   ├─ Read AI-generated analysis
  │   └─ Use insights for business decisions
  │   ↓
  ├─→ [EMAIL CONTENT EXAMPLE]
  │   │
  │   ├─ From: noreply@salesinsight.com
  │   ├─ To: john@company.com
  │   ├─ Subject: AI Generated Sales Summary
  │   │ Date: March 11, 2024 2:32 PM
  │   │
  │   ├─ ────────────────────────────────
  │   │
  │   ├─ SALES ANALYSIS SUMMARY
  │   │
  │   │ Your dataset contains 1,200 sales records spanning
  │   │ January through March 2024 with total revenue of
  │   │ $3.2M across 4 regions and 8 products.
  │   │
  │   │ Key Findings:
  │   │ • Top region: North America at 44% ($1.4M)
  │   │ • Best product: Widget A ($980K, +5% YoY)
  │   │ • Average transaction: $2,667
  │   │ • Growth trend: +3% Month-over-Month
  │   │ • Anomaly: Asia spike on March 15th worth investigating
  │   │
  │   │ Regional Performance:
  │   │ 1. North America: $1,400,000 (43.75%)
  │   │ 2. Europe: $980,000 (30.63%)
  │   │ 3. Asia: $650,000 (20.31%)
  │   │ 4. Other: $170,000 (5.31%)
  │   │
  │   │ Analysis Details:
  │   │ • File: sales_q1.csv
  │   │ • Rows analyzed: 1,200
  │   │ • Columns: 7
  │   │ • Analyzed at: 2024-03-11 14:32:00 UTC
  │   │
  │   ├─ ────────────────────────────────
  │   ├─ [View Full Analysis]
  │   └─ Sales Insight Automator
  │
  ├─→ [USER TAKES ACTION]
  │   ├─ Share email with team
  │   ├─ Present in team meeting
  │   ├─ Update sales strategy
  │   ├─ Investigate anomalies
  │   └─ Plan next quarter
  │   ↓
END
```

---

## 🔄 Complete System Architecture

```
┌─────────────────────────────────────────────────────────────────┐
│                         USER BROWSER                             │
│                                                                  │
│  ┌──────────────────────────────────────────────────────────┐  │
│  │            Next.js Frontend (React 19)                   │  │
│  │                                                          │  │
│  │  ┌─────────────────────────────────────────────────┐    │  │
│  │  │   Upload Form Component                         │    │  │
│  │  │  - File drag & drop zone                        │    │  │
│  │  │  - Email input with validation                 │    │  │
│  │  │  - Analyze button                              │    │  │
│  │  │  - Status messages                             │    │  │
│  │  └─────────────────────────────────────────────────┘    │  │
│  │                        ↓                                 │  │
│  │  ┌─────────────────────────────────────────────────┐    │  │
│  │  │   API Client (lib/api-client.ts)                │    │  │
│  │  │  - Sends POST /upload                          │    │  │
│  │  │  - Handles errors                              │    │  │
│  │  │  - Manages status updates                      │    │  │
│  │  └─────────────────────────────────────────────────┘    │  │
│  └──────────────────────────────────────────────────────────┘  │
└────────────────────┬──────────────────────────────────────────┘
                     │
                     │ HTTP POST /upload
                     │ (file + email)
                     │
┌────────────────────▼──────────────────────────────────────────┐
│              FastAPI BACKEND (Python)                         │
│                                                               │
│  ┌───────────────────────────────────────────────────────┐  │
│  │  Request Handler (main.py)                           │  │
│  │  - Validate file (type, size)                        │  │
│  │  - Validate email format                            │  │
│  │  - Check rate limits                                │  │
│  │  - Route to file parser                             │  │
│  └───────────────────────────────────────────────────────┘  │
│                       ↓                                       │
│  ┌───────────────────────────────────────────────────────┐  │
│  │  File Parser (file_parser.py)                        │  │
│  │  - Parse CSV with Pandas                            │  │
│  │  - Parse Excel with openpyxl                        │  │
│  │  - Calculate statistics                             │  │
│  │  - Convert to structured text                       │  │
│  │  - Returns: parsed_data                             │  │
│  └───────────────────────────────────────────────────────┘  │
│                       ↓                                       │
│  ┌───────────────────────────────────────────────────────┐  │
│  │  AI Service (ai_service.py)                          │  │
│  │  - Format Gemini API request                        │  │
│  │  - Send data to Google API                          │  │
│  │  - Receive AI analysis                              │  │
│  │  - Format response                                  │  │
│  │  - Returns: ai_summary                              │  │
│  └───────────────────────────────────────────────────────┘  │
│                       │                                       │
│                       ├──→ [Google Gemini API]               │
│                       │    ✓ AI Analysis                    │
│                       │    ✓ Structured response             │
│                       └─── [Return summary]                  │
│                       ↓                                       │
│  ┌───────────────────────────────────────────────────────┐  │
│  │  Email Service (email_service.py)                    │  │
│  │  - Format HTML email                                │  │
│  │  - Add AI summary                                   │  │
│  │  - Add file metadata                                │  │
│  │  - Connect to SMTP server                           │  │
│  │  - Send email                                       │  │
│  │  - Returns: email_status                            │  │
│  └───────────────────────────────────────────────────────┘  │
│                       │                                       │
│                       ├──→ [Email Provider]                 │
│                       │    ✓ Gmail SMTP                     │
│                       │    ✓ SendGrid API                   │
│                       │    ✓ Custom SMTP                    │
│                       └─── [Email sent ✓]                   │
│                       ↓                                       │
│  ┌───────────────────────────────────────────────────────┐  │
│  │  Response Handler                                    │  │
│  │  - Compile results                                  │  │
│  │  - Return JSON response                             │  │
│  │  - Send back to frontend                            │  │
│  └───────────────────────────────────────────────────────┘  │
└────────────────────┬──────────────────────────────────────────┘
                     │
                     │ HTTP Response
                     │ {"status": "success", ...}
                     │
┌────────────────────▼──────────────────────────────────────────┐
│              FRONTEND (Update UI)                              │
│                                                               │
│  ┌───────────────────────────────────────────────────────┐  │
│  │  Status: ✓ Success! Check your email.                │  │
│  │                                                       │  │
│  │  Summary Preview:                                     │  │
│  │  "Your dataset contains 1,200 sales records..."      │  │
│  │                                                       │  │
│  │  [Analyze Another File] [Clear Form]                │  │
│  └───────────────────────────────────────────────────────┘  │
└───────────────────────────────────────────────────────────────┘
                     │
                     │ User checks email
                     ↓
┌─────────────────────────────────────────────────────────────┐
│              USER INBOX                                      │
│                                                             │
│  From: noreply@salesinsight.com                            │
│  Subject: AI Generated Sales Summary                       │
│  Date: 2024-03-11 14:32:00                                 │
│                                                             │
│  ✓ AI Analysis ✓ Key Insights ✓ Metadata                  │
└─────────────────────────────────────────────────────────────┘
```

---

## ⏱️ Timing Diagram

```
Timeline of Single Analysis

User Action         Backend Activity        Email Service      Status
│                  │                       │                  │
├──────────────────┼──────────────────────┼──────────────────┼─────
│ 0s               │                      │                  │
├─ Click Upload   │                      │                  │ 
│   or Drag File  │                      │                  │ "Ready"
│                 │                      │                  │
├──────────────────┼──────────────────────┼──────────────────┼─────
│ 0.5s            │                      │                  │ "Uploading..."
│                 ├─ File uploaded       │                  │
│                 │                      │                  │
├──────────────────┼──────────────────────┼──────────────────┼─────
│ 1s              │                      │                  │
│                 ├─ Parse file          │                  │ "Uploading..."
│ Click Analyze   │   (CSV/Excel)        │                  │
│                 │                      │                  │
├──────────────────┼──────────────────────┼──────────────────┼─────
│ 1.5s            │                      │                  │ "Analyzing..."
│                 ├─ Format for AI       │                  │
│                 │                      │                  │
├──────────────────┼──────────────────────┼──────────────────┼─────
│ 2s              │                      │                  │
│                 ├─ Call Gemini API     │                  │ "Analyzing..."
│                 │ (5-15 seconds)       │                  │
│                 │                      │                  │
├──────────────────┼──────────────────────┼──────────────────┼─────
│ 8s              │                      │                  │
│                 ├─ Receive AI summary  │                  │ "Analyzing..."
│                 │                      │                  │
├──────────────────┼──────────────────────┼──────────────────┼─────
│ 10s             │                      │                  │ "Sending Email..."
│                 ├─ Format email        │                  │
│                 │                      ├─ Connect SMTP    │
│                 │                      │                  │
├──────────────────┼──────────────────────┼──────────────────┼─────
│ 11s             │                      │                  │
│                 ├─ Send to email svc   ├─ Send email      │ "Sending Email..."
│                 │                      │                  │
├──────────────────┼──────────────────────┼──────────────────┼─────
│ 12s             │                      │                  │
│                 │                      ├─ Confirm sent ✓  │
│                 │                      │                  │ "Success! ✓"
├──────────────────┼──────────────────────┼──────────────────┼─────
│ 13s             │                      │                  │
│                 └─ Send response       │                  │
│   Ready for        to frontend         │                  │
│   next file        (JSON)              │                  │
│                                        │                  │
├──────────────────────────────────────────────────────────┼─────
│ 30s             User checks email → Email received! ✓    │
│                                                           │
└───────────────────────────────────────────────────────────

Total Time: 13-25 seconds (depending on file size and API response)
Email arrives: Within 60 seconds of completion
```

---

## 🔀 Error Handling Flow

```
Upload Attempted
        │
        ├─→ File Validation
        │   ├─ Is file .csv or .xlsx?
        │   │  ├─ YES → Continue
        │   │  └─ NO → ERROR: "Unsupported file type"
        │   │
        │   ├─ Is file < 10 MB?
        │   │  ├─ YES → Continue
        │   │  └─ NO → ERROR: "File too large"
        │   │
        │   └─ Does file have data?
        │      ├─ YES → Continue
        │      └─ NO → ERROR: "Empty file"
        │
        ├─→ Email Validation
        │   ├─ Is email format valid?
        │   │  ├─ YES → Continue
        │   │  └─ NO → ERROR: "Invalid email"
        │   │
        │   └─ Is email not empty?
        │      ├─ YES → Continue
        │      └─ NO → ERROR: "Email required"
        │
        ├─→ Rate Limit Check
        │   ├─ Has user exceeded 10 req/min?
        │   │  ├─ NO → Continue
        │   │  └─ YES → ERROR: "Rate limited, wait 1 min"
        │
        ├─→ File Parsing
        │   ├─ Can parse CSV/Excel?
        │   │  ├─ YES → Continue
        │   │  └─ NO → ERROR: "Invalid file format"
        │
        ├─→ AI Analysis
        │   ├─ API key valid?
        │   │  ├─ YES → Continue
        │   │  └─ NO → ERROR: "API configuration error"
        │   │
        │   ├─ API responding?
        │   │  ├─ YES → Continue
        │   │  └─ NO → ERROR: "AI service unavailable"
        │
        ├─→ Email Service
        │   ├─ SMTP credentials valid?
        │   │  ├─ YES → Continue
        │   │  └─ NO → ERROR: "Email config invalid"
        │   │
        │   ├─ Can send email?
        │   │  ├─ YES → SUCCESS ✓
        │   │  └─ NO → ERROR: "Failed to send email"
        │
        └─→ Response
            ├─ Success → "Analysis complete!"
            └─ Error → Show error message
```

---

## 🗂️ Directory Structure

```
sales-insight-automator/
│
├── frontend/ (Next.js)
│   ├── app/
│   │   ├── page.tsx              ← Main page
│   │   ├── layout.tsx            ← App layout
│   │   └── globals.css           ← Global styles
│   ├── components/
│   │   ├── upload-form.tsx       ← Main form
│   │   ├── file-upload.tsx       ← File input
│   │   └── email-input.tsx       ← Email input
│   ├── lib/
│   │   └── api-client.ts         ← API calls
│   ├── package.json
│   └── tsconfig.json
│
├── backend/ (FastAPI)
│   ├── main.py                   ← FastAPI app
│   ├── file_parser.py            ← CSV/Excel parsing
│   ├── ai_service.py             ← Gemini integration
│   ├── email_service.py          ← Email sending
│   ├── requirements.txt          ← Python packages
│   ├── .env.example              ← Config template
│   └── Dockerfile                ← Container image
│
├── docker-compose.yml            ← Local dev setup
├── frontend.Dockerfile           ← Frontend image
├── .github/
│   └── workflows/
│       └── ci.yml               ← CI/CD pipeline
│
├── examples/
│   └── sample_sales_data.csv    ← Test data
│
├── docs/
│   ├── README.md                ← Main docs
│   ├── HOW_TO_USE.md            ← User guide
│   ├── QUICKSTART.md            ← Quick setup
│   ├── DEPLOYMENT.md            ← Deploy guide
│   ├── ARCHITECTURE.md          ← Technical docs
│   └── QUICK_REFERENCE.md       ← Cheat sheet
│
└── .env.example                  ← Config template
```

---

## 📱 User Interface Flow

```
Page Load
    ↓
┌─────────────────────────────────┐
│    Sales Insight Automator      │     ← Header
│    🔵 Status: Ready ✓           │     ← Status badge
├─────────────────────────────────┤
│                                 │
│  📊 Analyze Your Sales Data     │     ← Title
│                                 │
│  Drag & drop your CSV/Excel     │     ← Instructions
│  or click to select file        │
│                                 │
│  ┌───────────────────────────┐  │     ← Upload zone
│  │   📁  Drop file here      │  │     (interactive)
│  │   or click to browse      │  │
│  └───────────────────────────┘  │
│                                 │
│  File selected: sales.csv ✓    │     ← File feedback
│  Size: 2.5 MB                  │
│                                 │
│  Email Address:                 │     ← Email label
│  ┌─────────────────────────────┐│     ← Email input
│  │ john@company.com        ✓   ││
│  └─────────────────────────────┘│
│                                 │
│  [   Analyze My Sales Data   ]  │     ← Main CTA
│                                 │
│  🔵 Status: Uploading...        │     ← Loading state
│     ⏳ 30 seconds remaining     │
│                                 │
└─────────────────────────────────┘

    ↓ (After completion)

┌─────────────────────────────────┐
│    Sales Insight Automator      │
│    ✅ Status: Success! ✓        │     ← Success state
├─────────────────────────────────┤
│                                 │
│  ✓ Analysis Complete!           │
│  Check your email for summary   │
│                                 │
│  Summary Preview:               │
│  ┌─────────────────────────────┐│
│  │ Your dataset contains       ││
│  │ 1,200 sales records...      ││
│  └─────────────────────────────┘│
│                                 │
│  [   Analyze Another File   ]   │     ← Next action
│  [        Clear Form        ]   │
│                                 │
└─────────────────────────────────┘
```

---

**This visual guide shows exactly what happens at each stage of the process!**
