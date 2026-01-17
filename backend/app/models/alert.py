from tortoise import fields
from tortoise.models import Model
from enum import Enum
import uuid


class AlertType(str, Enum):
    """Alert severity levels"""
    INFO = "INFO"
    WARNING = "WARNING"
    CRITICAL = "CRITICAL"


class AlertStatus(str, Enum):
    """Alert status values"""
    ACTIVE = "active"
    RESOLVED = "resolved"


class Alert(Model):
    """Alert model for system notifications and warnings"""
    
    id = fields.UUIDField(pk=True, default=uuid.uuid4)
    city = fields.CharField(max_length=100, index=True, null=False)
    alert_type = fields.CharEnumField(AlertType, index=True, null=False)
    message = fields.TextField(null=False)
    risk_score = fields.FloatField(null=False)  # 0-1 scale
    status = fields.CharEnumField(AlertStatus, default=AlertStatus.ACTIVE, index=True)
    created_at = fields.DatetimeField(auto_now_add=True, index=True)
    updated_at = fields.DatetimeField(auto_now=True)
    resolved_at = fields.DatetimeField(null=True)
    
    class Meta:
        table = "alerts"
        ordering = ["-created_at"]
        indexes = [("city", "status", "created_at"), ("alert_type", "status")]
    
    def __str__(self):
        return f"{self.alert_type} - {self.city}: {self.message[:50]}"
