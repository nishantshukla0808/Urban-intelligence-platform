from tortoise import fields
from tortoise.models import Model
from enum import Enum
import uuid


class MetricType(str, Enum):
    """Types of analytics metrics"""
    FORECAST = "forecast"
    RISK = "risk"
    ANOMALY = "anomaly"


class AnalyticsResult(Model):
    """Analytics results model for ML predictions and insights"""
    
    id = fields.UUIDField(pk=True, default=uuid.uuid4)
    city = fields.CharField(max_length=100, index=True, null=False)
    metric_type = fields.CharEnumField(MetricType, index=True, null=False)
    value = fields.FloatField(null=False)
    confidence_score = fields.FloatField(null=False)  # 0-1 scale
    explanation = fields.TextField(null=False)
    generated_at = fields.DatetimeField(auto_now_add=True, index=True)
    created_at = fields.DatetimeField(auto_now_add=True)
    updated_at = fields.DatetimeField(auto_now=True)
    
    class Meta:
        table = "analytics_results"
        ordering = ["-generated_at"]
        indexes = [("city", "metric_type", "generated_at")]
    
    def __str__(self):
        return f"{self.city} - {self.metric_type}: {self.value}"
