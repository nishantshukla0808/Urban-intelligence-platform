from fastapi import APIRouter, Depends, status
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from typing import Annotated
from datetime import timedelta

from app.schemas.auth import UserRegister, UserLogin, Token, UserResponse
from app.services.auth_service import (
    authenticate_user,
    register_user,
    create_access_token,
    decode_access_token,
    get_user_by_id
)
from app.models.user import User, UserRole
from app.config import settings
from app.utils.exceptions import AuthenticationException, AuthorizationException
from app.utils.logger import get_logger

logger = get_logger("auth_api")

router = APIRouter(prefix="/api/v1/auth", tags=["Authentication"])
security = HTTPBearer()


async def get_current_user(
    credentials: Annotated[HTTPAuthorizationCredentials, Depends(security)]
) -> User:
    """
    Dependency to get current authenticated user from JWT token
    
    Args:
        credentials: HTTP Authorization credentials with Bearer token
    
    Returns:
        Current authenticated User object
    
    Raises:
        AuthenticationException: If token is invalid or user not found
    """
    token = credentials.credentials
    token_data = decode_access_token(token)
    
    user = await get_user_by_id(token_data.user_id)
    if user is None:
        raise AuthenticationException("User not found")
    
    if not user.is_active:
        raise AuthenticationException("User account is inactive")
    
    return user


async def require_admin(current_user: Annotated[User, Depends(get_current_user)]) -> User:
    """
    Dependency to require admin role
    
    Args:
        current_user: Current authenticated user
    
    Returns:
        User object if user is admin
    
    Raises:
        AuthorizationException: If user is not admin
    """
    if current_user.role != UserRole.ADMIN:
        logger.warning(f"Unauthorized admin access attempt by user: {current_user.email}")
        raise AuthorizationException("Admin access required")
    
    return current_user


async def require_citizen(current_user: Annotated[User, Depends(get_current_user)]) -> User:
    """
    Dependency to require citizen role (or admin)
    
    Args:
        current_user: Current authenticated user
    
    Returns:
        User object if user is citizen or admin
    """
    # Both citizens and admins can access citizen endpoints
    return current_user


@router.post("/register", response_model=UserResponse, status_code=status.HTTP_201_CREATED)
async def register(user_data: UserRegister):
    """
    Register a new user
    
    - **name**: User's full name (2-100 characters)
    - **email**: Valid email address (must be unique)
    - **password**: Strong password (min 8 chars, uppercase, lowercase, digit)
    - **role**: ADMIN or CITIZEN (default: CITIZEN)
    """
    user = await register_user(user_data)
    logger.info(f"User registered via API: {user.email}")
    
    return UserResponse(
        id=str(user.id),
        name=user.name,
        email=user.email,
        role=user.role,
        is_active=user.is_active,
        created_at=user.created_at
    )


@router.post("/login", response_model=Token)
async def login(credentials: UserLogin):
    """
    Authenticate user and return JWT token
    
    - **email**: Registered email address
    - **password**: User password
    
    Returns JWT token and user information
    """
    user = await authenticate_user(credentials.email, credentials.password)
    
    # Create access token
    access_token_expires = timedelta(minutes=settings.ACCESS_TOKEN_EXPIRE_MINUTES)
    access_token = create_access_token(
        data={"user_id": str(user.id), "role": user.role.value},
        expires_delta=access_token_expires
    )
    
    logger.info(f"User logged in via API: {user.email}")
    
    return Token(
        access_token=access_token,
        token_type="bearer",
        user=UserResponse(
            id=str(user.id),
            name=user.name,
            email=user.email,
            role=user.role,
            is_active=user.is_active,
            created_at=user.created_at
        )
    )


@router.get("/me", response_model=UserResponse)
async def get_current_user_info(
    current_user: Annotated[User, Depends(get_current_user)]
):
    """
    Get current authenticated user information
    
    Requires valid JWT token in Authorization header
    """
    return UserResponse(
        id=str(current_user.id),
        name=current_user.name,
        email=current_user.email,
        role=current_user.role,
        is_active=current_user.is_active,
        created_at=current_user.created_at
    )
