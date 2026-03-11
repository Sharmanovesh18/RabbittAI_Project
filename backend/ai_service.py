"""
AI Service Module
Integrates with Google Gemini API to generate sales summaries
"""

import os
import google.generativeai as genai
from typing import Optional


class AIServiceError(Exception):
    """Raised when AI service fails"""
    pass


def initialize_ai_service() -> None:
    """Initialize Gemini API with credentials from environment"""
    api_key = os.getenv('GEMINI_API_KEY')
    if not api_key:
        raise AIServiceError("GEMINI_API_KEY environment variable not set")
    
    genai.configure(api_key=api_key)


def generate_sales_summary(sales_data: str, context: Optional[str] = None) -> str:
    """
    Generate an executive summary of sales data using Gemini API.
    
    Args:
        sales_data: Formatted sales data text
        context: Optional additional context about the data
        
    Returns:
        AI-generated summary text
        
    Raises:
        AIServiceError: If generation fails
    """
    try:
        # Initialize if not already done
        try:
            genai.get_model("gemini-pro")
        except:
            initialize_ai_service()
        
        # Build the prompt
        prompt = _build_summary_prompt(sales_data, context)
        
        # Generate content using Gemini
        model = genai.GenerativeModel("gemini-pro")
        response = model.generate_content(prompt)
        
        if not response.text:
            raise AIServiceError("Empty response from AI model")
        
        return response.text.strip()
    
    except Exception as e:
        if isinstance(e, AIServiceError):
            raise
        raise AIServiceError(f"Failed to generate summary: {str(e)}")


def _build_summary_prompt(sales_data: str, context: Optional[str]) -> str:
    """
    Build the prompt for the AI model.
    
    Args:
        sales_data: Formatted sales data
        context: Optional additional context
        
    Returns:
        Formatted prompt for the AI model
    """
    base_prompt = f"""Analyze the following sales dataset and produce a professional executive summary.

The summary should:
1. Highlight key revenue trends and patterns
2. Identify best performing products, categories, or regions
3. Point out any significant anomalies or concerns
4. Provide actionable insights for business decisions
5. Include relevant metrics and percentages where applicable

Format the response as a clear, well-structured paragraph suitable for business stakeholders.
Keep it concise but comprehensive (2-3 paragraphs maximum).

SALES DATA:
{sales_data}"""
    
    if context:
        base_prompt += f"\n\nADDITIONAL CONTEXT:\n{context}"
    
    return base_prompt
