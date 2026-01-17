from tortoise import fields
from tortoise.models import Model
from enum import Enum
import uuid


class UserRole(str, Enum):
    """User roles in the system"""
    ADMIN = "ADMIN"
    CITIZEN = "CITIZEN"


class User(Model):
    """User model for authentication and authorization"""
    
    id = fields.UUIDField(pk=True, default=uuid.uuid4)
    name = fields.CharField(max_length=100, null=False)
    email = fields.CharField(max_length=255, unique=True, index=True, null=False)
    password_hash = fields.CharField(max_length=255, null=False)
    role = fields.CharEnumField(UserRole, default=UserRole.CITIZEN, index=True)
    is_active = fields.BooleanField(default=True)
    created_at = fields.DatetimeField(auto_now_add=True)
    updated_at = fields.DatetimeField(auto_now=True)
    
    class Meta:
        table = "users"
        
    def __str__(self):
        return f"{self.name} ({self.email})"
    
    @property
    def is_admin(self) -> bool:
        """Check if user has admin role"""
        return self.role == UserRole.ADMIN
    
    @property
    def is_citizen(self) -> bool:
        """Check if user has citizen role"""
        return self.role == UserRole.CITIZEN
