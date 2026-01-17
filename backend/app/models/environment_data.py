from tortoise import fields
from tortoise.models import Model
import uuid


class EnvironmentData(Model):
    """Environmental data model for air quality and weather metrics"""
    
    id = fields.UUIDField(pk=True, default=uuid.uuid4)
    city = fields.CharField(max_length=100, index=True, null=False)
    aqi = fields.IntField(null=False)  # Air Quality Index (0-500)
    pm25 = fields.FloatField(null=False)  # PM2.5 particulate matter
    temperature = fields.FloatField(null=False)  # Temperature in Celsius
    humidity = fields.FloatField(null=False)  # Humidity percentage
    source = fields.CharField(max_length=100, null=False)
    recorded_at = fields.DatetimeField(index=True, null=False)
    created_at = fields.DatetimeField(auto_now_add=True)
    updated_at = fields.DatetimeField(auto_now=True)
    
    class Meta:
        table = "environment_data"
        ordering = ["-recorded_at"]
        indexes = [("city", "recorded_at")]
    
    def __str__(self):
        return f"{self.city} - AQI: {self.aqi} at {self.recorded_at}"
