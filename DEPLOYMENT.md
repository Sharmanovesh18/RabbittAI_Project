# Deployment Guide

Complete step-by-step instructions for deploying Sales Insight Automator to production.

## Table of Contents

1. [Frontend Deployment (Vercel)](#frontend-deployment-vercel)
2. [Backend Deployment (Render)](#backend-deployment-render)
3. [Environment Variables Setup](#environment-variables-setup)
4. [Post-Deployment Verification](#post-deployment-verification)
5. [Custom Domain Setup](#custom-domain-setup)
6. [Monitoring & Maintenance](#monitoring--maintenance)

---

## Frontend Deployment (Vercel)

### Prerequisites

- GitHub account with your forked repository
- Vercel account (free at vercel.com)
- Deployed backend (see Backend Deployment section)

### Step 1: Connect Repository to Vercel

1. Go to [vercel.com](https://vercel.com)
2. Click "New Project"
3. Select "Import Git Repository"
4. Search for your `sales-insight-automator` repository
5. Click "Import"

### Step 2: Configure Project Settings

In Vercel project settings:

1. **Build Settings**
   - Framework: Next.js
   - Build Command: `pnpm run build`
   - Output Directory: `.next`
   - Install Command: `pnpm install --frozen-lockfile`

2. **Environment Variables**
   - Click "Environment Variables"
   - Add the following:
     ```
     NEXT_PUBLIC_API_URL=https://your-backend-domain.onrender.com
     ```
   - Select "Production" for environment

### Step 3: Deploy

1. Click "Deploy"
2. Wait for build to complete (usually 2-3 minutes)
3. Your frontend is now live at `https://your-project.vercel.app`

### Step 4: Custom Domain (Optional)

1. In Vercel dashboard, go to Settings → Domains
2. Add your custom domain (e.g., `insights.company.com`)
3. Follow DNS configuration instructions from Vercel
4. Update backend CORS settings to allow your custom domain

---

## Backend Deployment (Render)

### Prerequisites

- GitHub account with your forked repository
- Render account (free at render.com)
- API keys for Gemini and email service
- Gmail App Password (or SMTP credentials)

### Step 1: Create Web Service on Render

1. Go to [render.com](https://render.com)
2. Click "New +"
3. Select "Web Service"
4. Connect your GitHub repository
5. Select your `sales-insight-automator` repository
6. Click "Connect"

### Step 2: Configure Web Service

Fill in the configuration:

| Field | Value |
|-------|-------|
| **Name** | `sales-insight-backend` |
| **Environment** | Python 3 |
| **Region** | Choose closest to users |
| **Branch** | main |
| **Build Command** | `cd backend && pip install -r requirements.txt` |
| **Start Command** | `cd backend && python main.py` |
| **Plan** | Standard ($7/month) |

### Step 3: Add Environment Variables

Click "Advanced" → "Add Environment Variable" for each:

```
GEMINI_API_KEY=your_actual_gemini_api_key
SMTP_SERVER=smtp.gmail.com
SMTP_PORT=587
SENDER_EMAIL=your_email@gmail.com
SENDER_PASSWORD=your_app_password
FRONTEND_URL=https://your-frontend-domain.vercel.app
DEBUG=false
ENVIRONMENT=production
```

### Step 4: Deploy

1. Click "Create Web Service"
2. Render automatically starts deployment
3. Watch logs to ensure successful startup
4. Your backend is now live at `https://your-backend.onrender.com`

### Step 5: Verify Deployment

Test your backend:
```bash
# Health check
curl https://your-backend.onrender.com/health

# Swagger docs
Open https://your-backend.onrender.com/docs in browser
```

---

## Environment Variables Setup

### Gmail App Password (for Email)

1. Go to [myaccount.google.com](https://myaccount.google.com)
2. Click "Security" in left sidebar
3. Enable "2-Step Verification" if not already enabled
4. Go back to Security → App passwords
5. Select:
   - App: **Mail**
   - Device: **Windows/Mac/Linux**
6. Click "Generate"
7. Copy the 16-character password
8. Use this as `SENDER_PASSWORD` in environment variables

### Google Gemini API Key

1. Go to [ai.google.dev](https://ai.google.dev)
2. Click "Get API Key"
3. Create a new API key in Google Cloud Console
4. Copy the key
5. Use this as `GEMINI_API_KEY` in environment variables

### Alternative Email Services

#### SendGrid
Replace SMTP settings with:
```
SMTP_SERVER=smtp.sendgrid.net
SMTP_PORT=587
SENDER_EMAIL=apikey
SENDER_PASSWORD=SG.your_sendgrid_api_key
```

#### Mailgun
```
SMTP_SERVER=smtp.mailgun.org
SMTP_PORT=587
SENDER_EMAIL=postmaster@yourdomain.mailgun.org
SENDER_PASSWORD=your_mailgun_password
```

---

## Post-Deployment Verification

### 1. Test Frontend Access

```bash
# Open in browser
https://your-frontend.vercel.app

# You should see the Sales Insight Automator interface
```

### 2. Test API Connectivity

```bash
# Check health endpoint
curl https://your-backend.onrender.com/health

# Expected response:
# {"status":"healthy","service":"Sales Insight Automator"}
```

### 3. Test Full Upload Flow

1. Go to frontend URL
2. Download test CSV from `examples/sample_sales_data.csv`
3. Upload the file
4. Enter a test email address
5. Click "Analyze & Send Summary"
6. Check that email is received within 2 minutes

### 4. Monitor Backend Logs

In Render dashboard:
1. Select your web service
2. Click "Logs" tab
3. Look for successful requests (HTTP 200)

---

## Custom Domain Setup

### Vercel Custom Domain

1. **Buy Domain**: Use Google Domains, Namecheap, etc.
2. **Add to Vercel**: Settings → Domains → Add Domain
3. **Configure DNS**: Follow Vercel's DNS instructions
4. **Update CORS**: Update `FRONTEND_URL` in backend

### Render Custom Domain

1. **Buy Domain**: Same as above
2. **Add to Render**: Service Settings → Custom Domain
3. **Configure CNAME**: Point to Render-provided domain
4. **Wait for SSL**: Usually 5-10 minutes

### Complete Example

```
Frontend: insights.company.com
Backend: api.insights.company.com

Backend CORS Settings:
FRONTEND_URL=https://insights.company.com
ALLOWED_ORIGINS=https://insights.company.com
```

---

## SSL/HTTPS Configuration

Both Vercel and Render automatically provide SSL certificates:
- **Vercel**: Automatic with custom domains (via Let's Encrypt)
- **Render**: Automatic for all deployed services

No additional configuration needed!

---

## Monitoring & Maintenance

### Backend Monitoring

**In Render Dashboard:**
1. View "Metrics" tab for CPU, memory, requests
2. Check "Logs" for errors
3. Set up alert notifications in account settings

### Frontend Monitoring

**In Vercel Dashboard:**
1. Go to "Analytics"
2. Monitor page performance
3. Check error tracking
4. Review deployment history

### Health Checks

```bash
# Monitor both services
watch -n 5 'curl -s https://your-backend.onrender.com/health && echo "Backend OK"'

# Monitor email delivery
# Check your sender email's inbox for delivery reports
```

### Performance Optimization

#### Render Backend
- Upgrade plan if CPU/memory consistently > 80%
- Enable "Sync to Git" for automatic redeploys
- Use Render's caching for static responses

#### Vercel Frontend
- Monitor "Real Experience Score" in Analytics
- Optimize images with Next.js Image component
- Use edge caching where possible

---

## Troubleshooting Deployment

### Frontend Issues

**Issue**: Build fails with "Module not found"
```bash
# Solution: Clear cache and rebuild
# In Vercel: Settings → Deployment → Clear Cache → Rebuild
```

**Issue**: "Cannot reach backend" error
```bash
# Solution: Check NEXT_PUBLIC_API_URL
# Must be exact HTTPS URL of your Render backend
# Check Render backend logs for CORS errors
```

### Backend Issues

**Issue**: Service keeps restarting
```bash
# Check logs in Render dashboard
# Common causes:
# - Missing environment variables
# - Invalid API keys
# - Port conflict
```

**Issue**: Email not sending
```bash
# Verify:
# 1. SMTP credentials are correct
# 2. Gmail App Password (not regular password)
# 3. Email rate limits not exceeded
# 4. Firewall allows SMTP port 587
```

**Issue**: Gemini API errors
```bash
# Verify:
# 1. GEMINI_API_KEY is set
# 2. API is enabled in Google Cloud Console
# 3. API hasn't exceeded rate limits
# 4. Sample data is valid
```

---

## Auto-Deployment Setup

### GitHub → Vercel (Automatic)
1. Connected repositories auto-deploy on push
2. Pull requests create preview deployments
3. Merges to `main` deploy to production

### GitHub → Render (Setup Required)
1. Go to Render Service Settings
2. Enable "Auto-Deploy" in Git Connection
3. Select branch (usually `main`)
4. Now deploys automatically on push

### Disable Auto-Deploy
If manual deploys preferred:
1. **Vercel**: Settings → Git → Disable Auto-Deploy
2. **Render**: Service Settings → disable Auto-Deploy
3. Deploy manually when needed

---

## Scaling for Production

As usage grows, consider:

### Vercel Frontend
- Currently scales automatically (serverless)
- No configuration needed
- Pay-as-you-go pricing

### Render Backend
- **Standard Plan** ($7/mo): ~50 concurrent users
- **Pro Plan** ($25/mo): ~500 concurrent users
- Add more instances if needed for load balancing

### Database (if added)
- Render PostgreSQL: Included with backend
- Backups: Enable automatic daily backups
- Connection pooling: Use PgBouncer for scaling

### Caching Layer
- Add Redis on Render for caching
- Cache AI responses for identical files
- Store email templates

---

## Backup & Recovery

### GitHub Backup (Automatic)
- All code automatically backed up to GitHub
- Can restore any previous commit
- No additional setup needed

### Database Backup (if using)
1. Enable automated backups in Render
2. Store backups in S3 (optional)
3. Test restore procedures regularly
4. Keep backup retention > 30 days

---

## Security Checklist

Before going to production:

- [ ] All environment variables are set
- [ ] Gmail/email credentials are secure
- [ ] Gemini API key is restricted in Console
- [ ] CORS domain is exact match (no wildcards)
- [ ] HTTPS is enforced (auto by Vercel/Render)
- [ ] Rate limiting is enabled on backend
- [ ] Error messages don't expose sensitive data
- [ ] File upload size limits are enforced
- [ ] Input validation is in place
- [ ] Logs don't contain secrets
- [ ] Third-party services are trusted
- [ ] Security headers are set in Vercel config

---

## Summary

| Component | Platform | Cost | URL |
|-----------|----------|------|-----|
| Frontend | Vercel | Free | vercel.app |
| Backend | Render | $7/mo | onrender.com |
| Email | Gmail/SendGrid | Free-paid | - |
| AI | Google Gemini | Free-paid | - |
| **Total** | **Combined** | **~$7/mo+** | - |

---

## Support

For deployment issues:
1. Check Render/Vercel logs
2. Verify all environment variables
3. Test locally with Docker first
4. Review error messages carefully
5. Check GitHub Issues

---

**Last Updated**: March 2026  
**Version**: 1.0.0
