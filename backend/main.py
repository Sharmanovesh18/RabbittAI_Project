"""
Sales Insight Automator - FastAPI Backend
Main application file with API endpoints and middleware
"""

import os
from fastapi import FastAPI, UploadFile, File, Form, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from slowapi import Limiter
from slowapi.util import get_remote_address
from slowapi.errors import RateLimitExceeded
from contextlib import asynccontextmanager
import logging

from file_parser import parse_upload_file, FileParseError
from ai_service import generate_sales_summary, AIServiceError, initialize_ai_service
from email_service import send_summary_email, EmailServiceError

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Initialize rate limiter
limiter = Limiter(key_func=get_remote_address)

# Initialize on startup
@asynccontextmanager
async def lifespan(app: FastAPI):
    # Startup
    try:
        initialize_ai_service()
        logger.info("AI service initialized successfully")
    except Exception as e:
        logger.warning(f"AI service initialization warning: {e}")
    yield
    # Shutdown
    logger.info("Application shutting down")


# Create FastAPI app
app = FastAPI(
    title="Sales Insight Automator",
    description="Upload sales data and receive AI-powered insights via email",
    version="1.0.0",
    lifespan=lifespan
)

# Add CORS middleware
origins = [
    "http://localhost",
    "http://localhost:3000",
    "http://localhost:8000",
    os.getenv("FRONTEND_URL", "http://localhost:3000"),
]

if os.getenv("ENVIRONMENT") == "production":
    origins = [os.getenv("FRONTEND_URL", "https://yourdomain.com")]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# Health check endpoint
@app.get("/health")
async def health_check():
    """Health check endpoint"""
    return {"status": "healthy", "service": "Sales Insight Automator"}


# Main upload endpoint
@app.post("/upload")
@limiter.limit("10/minute")
async def upload_file(
    request,
    file: UploadFile = File(...),
    recipient_email: str = Form(...)
):
    """
    Upload a sales CSV or Excel file and generate an AI-powered summary.
    
    Args:
        file: CSV or Excel file (max 10MB)
        recipient_email: Email address to send the summary to
        
    Returns:
        JSON response with success status and summary
    """
    try:
        # Validate email format (basic validation)
        if "@" not in recipient_email or "." not in recipient_email.split("@")[-1]:
            raise HTTPException(status_code=400, detail="Invalid email address")
        
        # Check file size (max 10MB)
        contents = await file.read()
        if len(contents) > 10 * 1024 * 1024:
            raise HTTPException(status_code=413, detail="File size exceeds 10MB limit")
        
        # Validate file type
        allowed_extensions = {'.csv', '.xlsx', '.xls'}
        file_extension = f".{file.filename.split('.')[-1].lower()}"
        if file_extension not in allowed_extensions:
            raise HTTPException(
                status_code=400,
                detail=f"File type not allowed. Supported: {', '.join(allowed_extensions)}"
            )
        
        logger.info(f"Processing file: {file.filename}")
        
        # Parse the file
        try:
            parsed_data, row_count = parse_upload_file(contents, file.filename)
            logger.info(f"File parsed successfully: {row_count} rows")
        except FileParseError as e:
            logger.error(f"File parsing error: {e}")
            raise HTTPException(status_code=400, detail=str(e))
        
        # Generate AI summary
        try:
            summary = generate_sales_summary(parsed_data)
            logger.info("AI summary generated successfully")
        except AIServiceError as e:
            logger.error(f"AI service error: {e}")
            raise HTTPException(status_code=500, detail="Failed to generate summary")
        
        # Send email
        try:
            send_summary_email(recipient_email, summary, file.filename, row_count)
            logger.info(f"Summary email sent to {recipient_email}")
        except EmailServiceError as e:
            logger.error(f"Email service error: {e}")
            # Don't fail the request if email fails, but log it
            logger.warning(f"Email delivery failed but analysis completed: {e}")
        
        return {
            "success": True,
            "message": f"Analysis complete. Summary sent to {recipient_email}",
            "summary": summary,
            "filename": file.filename,
            "rows_processed": row_count
        }
    
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Unexpected error: {e}")
        raise HTTPException(status_code=500, detail="An unexpected error occurred")


# Error handler for rate limit exceeded
@app.exception_handler(RateLimitExceeded)
async def rate_limit_handler(request, exc):
    return {
        "success": False,
        "message": "Rate limit exceeded. Maximum 10 requests per minute allowed.",
        "error": "RATE_LIMIT_EXCEEDED"
    }


if __name__ == "__main__":
    import uvicorn
    
    port = int(os.getenv("PORT", 8000))
    debug = os.getenv("DEBUG", "False").lower() == "true"
    
    uvicorn.run(
        "main:app",
        host="0.0.0.0",
        port=port,
        reload=debug,
        log_level="info"
    )
