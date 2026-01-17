from datetime import datetime, timedelta
from typing import Optional
import re


def is_valid_city_name(city: str) -> bool:
    """Validate city name format"""
    pattern = r'^[A-Za-z\s-]{2,50}$'
    return bool(re.match(pattern, city))


def normalize_city_name(city: str) -> str:
    """Normalize city name to title case"""
    return city.strip().title()


def is_data_fresh(recorded_at: datetime, hours_threshold: int = 24) -> bool:
    """Check if data is within freshness threshold"""
    threshold = datetime.utcnow() - timedelta(hours=hours_threshold)
    return recorded_at >= threshold


def calculate_confidence_score(
    data_points: int,
    data_quality: float,
    model_accuracy: Optional[float] = None
) -> float:
    """
    Calculate confidence score based on multiple factors
    
    Args:
        data_points: Number of data points used
        data_quality: Data quality score (0-1)
        model_accuracy: Optional model accuracy (0-1)
    
    Returns:
        Confidence score between 0 and 1
    """
    # Base score from data quality
    confidence = data_quality * 0.5
    
    # Add score based on data quantity
    if data_points >= 100:
        confidence += 0.3
    elif data_points >= 50:
        confidence += 0.2
    elif data_points >= 20:
        confidence += 0.1
    
    # Add model accuracy if available
    if model_accuracy is not None:
        confidence += model_accuracy * 0.2
    
    return min(round(confidence, 2), 1.0)


def format_percentage(value: float) -> str:
    """Format value as percentage string"""
    return f"{value * 100:.1f}%"


def sanitize_input(text: str, max_length: int = 500) -> str:
    """Sanitize text input"""
    return text.strip()[:max_length]
