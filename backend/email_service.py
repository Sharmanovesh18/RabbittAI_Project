"""
Email Service Module
Handles sending AI-generated summaries via email
"""

import os
import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from typing import Optional


class EmailServiceError(Exception):
    """Raised when email service fails"""
    pass


def send_summary_email(
    recipient: str,
    summary: str,
    filename: str,
    row_count: int
) -> bool:
    """
    Send the generated summary via email.
    
    Args:
        recipient: Email address to send to
        summary: AI-generated summary text
        filename: Original filename that was analyzed
        row_count: Number of rows in the analyzed file
        
    Returns:
        True if email sent successfully
        
    Raises:
        EmailServiceError: If email sending fails
    """
    try:
        # Get email configuration from environment
        smtp_server = os.getenv('SMTP_SERVER')
        smtp_port = int(os.getenv('SMTP_PORT', '587'))
        sender_email = os.getenv('SENDER_EMAIL')
        sender_password = os.getenv('SENDER_PASSWORD')
        
        if not all([smtp_server, sender_email, sender_password]):
            raise EmailServiceError("Missing email configuration in environment variables")
        
        # Create email message
        message = MIMEMultipart('alternative')
        message['Subject'] = 'AI Generated Sales Summary'
        message['From'] = sender_email
        message['To'] = recipient
        
        # Create email body
        email_body = _create_email_body(summary, filename, row_count)
        message.attach(MIMEText(email_body, 'html'))
        
        # Send email
        with smtplib.SMTP(smtp_server, smtp_port) as server:
            server.starttls()
            server.login(sender_email, sender_password)
            server.sendmail(sender_email, recipient, message.as_string())
        
        return True
    
    except Exception as e:
        if isinstance(e, EmailServiceError):
            raise
        raise EmailServiceError(f"Failed to send email: {str(e)}")


def _create_email_body(summary: str, filename: str, row_count: int) -> str:
    """
    Create formatted HTML email body.
    
    Args:
        summary: AI-generated summary
        filename: Original filename
        row_count: Number of rows analyzed
        
    Returns:
        HTML formatted email body
    """
    return f"""
    <html>
    <head>
        <style>
            body {{
                font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, 'Helvetica Neue', Arial, sans-serif;
                line-height: 1.6;
                color: #333;
            }}
            .container {{
                max-width: 600px;
                margin: 0 auto;
                padding: 20px;
                background: #f9fafb;
            }}
            .header {{
                background: linear-gradient(135deg, #5956d1 0%, #6b7bf5 100%);
                color: white;
                padding: 30px 20px;
                border-radius: 8px 8px 0 0;
                text-align: center;
            }}
            .header h1 {{
                margin: 0;
                font-size: 24px;
            }}
            .content {{
                background: white;
                padding: 30px 20px;
                border-radius: 0 0 8px 8px;
                box-shadow: 0 2px 4px rgba(0,0,0,0.1);
            }}
            .metadata {{
                background: #f3f4f6;
                padding: 15px;
                border-radius: 6px;
                margin-bottom: 20px;
                font-size: 14px;
            }}
            .metadata p {{
                margin: 5px 0;
            }}
            .summary {{
                background: #f0f4ff;
                padding: 20px;
                border-left: 4px solid #5956d1;
                border-radius: 4px;
                margin: 20px 0;
            }}
            .summary p {{
                margin: 0;
                line-height: 1.8;
                color: #1f2937;
            }}
            .footer {{
                text-align: center;
                padding: 20px;
                font-size: 12px;
                color: #6b7280;
                border-top: 1px solid #e5e7eb;
            }}
        </style>
    </head>
    <body>
        <div class="container">
            <div class="header">
                <h1>Sales Insight Summary</h1>
            </div>
            <div class="content">
                <div class="metadata">
                    <p><strong>File Analyzed:</strong> {filename}</p>
                    <p><strong>Total Records:</strong> {row_count:,}</p>
                    <p><strong>Generated:</strong> AI-Powered Analysis</p>
                </div>
                
                <h2 style="color: #1f2937; margin-top: 0;">Executive Summary</h2>
                <div class="summary">
                    <p>{summary}</p>
                </div>
                
                <p style="color: #6b7280; font-size: 14px; margin-top: 30px;">
                    This summary was automatically generated using advanced AI analysis. 
                    For detailed insights or clarifications, please review your original data.
                </p>
            </div>
            <div class="footer">
                <p>Sales Insight Automator | Powered by AI</p>
                <p>This is an automated message. Please do not reply to this email.</p>
            </div>
        </div>
    </body>
    </html>
    """
