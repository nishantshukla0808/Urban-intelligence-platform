from tortoise import fields
from tortoise.models import Model
from enum import Enum
import uuid


class ServiceStatus(str, Enum):
    """Status values for city services"""
    OPTIMAL = "OPTIMAL"
    NORMAL = "NORMAL"
    DEGRADED = "DEGRADED"
    CRITICAL = "CRITICAL"


class ServiceData(Model):
    """City services data model for utilities and infrastructure"""
    
    id = fields.UUIDField(pk=True, default=uuid.uuid4)
    city = fields.CharField(max_length=100, index=True, null=False)
    water_supply_status = fields.CharEnumField(ServiceStatus, default=ServiceStatus.NORMAL)
    waste_collection_status = fields.CharEnumField(ServiceStatus, default=ServiceStatus.NORMAL)
    power_status = fields.CharEnumField(ServiceStatus, default=ServiceStatus.NORMAL)
    service_load_index = fields.FloatField(null=False)  # 0-1 scale
    recorded_at = fields.DatetimeField(index=True, null=False)
    created_at = fields.DatetimeField(auto_now_add=True)
    updated_at = fields.DatetimeField(auto_now=True)
    
    class Meta:
        table = "service_data"
        ordering = ["-recorded_at"]
        indexes = [("city", "recorded_at")]
    
    def __str__(self):
        return f"{self.city} - Load: {self.service_load_index} at {self.recorded_at}"
