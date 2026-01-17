from tortoise import fields
from tortoise.models import Model
import uuid


class ScenarioResult(Model):
    """Scenario simulation results model"""
    
    id = fields.UUIDField(pk=True, default=uuid.uuid4)
    city = fields.CharField(max_length=100, index=True, null=False)
    traffic_change = fields.FloatField(null=False)  # Percentage change
    pollution_change = fields.FloatField(null=False)  # Percentage change
    health_risk_change = fields.FloatField(null=False)  # Percentage change
    confidence_score = fields.FloatField(null=False)  # 0-1 scale
    explanation = fields.TextField(null=False)
    input_parameters = fields.JSONField(null=False)  # Stores simulation input
    created_at = fields.DatetimeField(auto_now_add=True, index=True)
    updated_at = fields.DatetimeField(auto_now=True)
    
    class Meta:
        table = "scenario_results"
        ordering = ["-created_at"]
        indexes = [("city", "created_at")]
    
    def __str__(self):
        return f"{self.city} - Scenario at {self.created_at}"
