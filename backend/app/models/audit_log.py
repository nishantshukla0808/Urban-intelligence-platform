from tortoise import fields
from tortoise.models import Model
import uuid


class AuditLog(Model):
    """Audit log model for tracking system events and changes"""
    
    id = fields.UUIDField(pk=True, default=uuid.uuid4)
    event_type = fields.CharField(max_length=100, index=True, null=False)
    entity = fields.CharField(max_length=100, index=True, null=False)
    description = fields.TextField(null=False)
    user_id = fields.UUIDField(null=True, index=True)
    metadata = fields.JSONField(null=True)  # Additional event data
    created_at = fields.DatetimeField(auto_now_add=True, index=True)
    
    class Meta:
        table = "audit_logs"
        ordering = ["-created_at"]
        indexes = [("event_type", "created_at"), ("entity", "created_at")]
    
    def __str__(self):
        return f"{self.event_type} - {self.entity} at {self.created_at}"
