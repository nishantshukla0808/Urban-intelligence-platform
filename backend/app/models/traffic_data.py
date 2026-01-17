from tortoise import fields
from tortoise.models import Model
import uuid


class TrafficData(Model):
    """Traffic data model for congestion and vehicle metrics"""
    
    id = fields.UUIDField(pk=True, default=uuid.uuid4)
    city = fields.CharField(max_length=100, index=True, null=False)
    traffic_density = fields.FloatField(null=False)  # Vehicles per km
    congestion_level = fields.FloatField(null=False)  # 0-1 scale
    heavy_vehicle_percentage = fields.FloatField(null=False)  # Percentage of heavy vehicles
    source = fields.CharField(max_length=100, null=False)
    recorded_at = fields.DatetimeField(index=True, null=False)
    created_at = fields.DatetimeField(auto_now_add=True)
    updated_at = fields.DatetimeField(auto_now=True)
    
    class Meta:
        table = "traffic_data"
        ordering = ["-recorded_at"]
        indexes = [("city", "recorded_at")]
    
    def __str__(self):
        return f"{self.city} - Congestion: {self.congestion_level} at {self.recorded_at}"
