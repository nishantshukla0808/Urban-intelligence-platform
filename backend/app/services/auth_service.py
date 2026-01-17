from datetime import datetime, timedelta
from typing import Optional
from jose import JWTError, jwt
from passlib.context import CryptContext
from app.config import settings
from app.models.user import User, UserRole
from app.schemas.auth import TokenData, UserRegister, UserResponse
from app.utils.exceptions import AuthenticationException, ValidationException
from app.utils.logger import get_logger

logger = get_logger("auth_service")


# Password hashing context
pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")


def verify_password(plain_password: str, hashed_password: str) -> bool:
    """Verify a password against its hash"""
    return pwd_context.verify(plain_password, hashed_password)


def get_password_hash(password: str) -> str:
    """Hash a password"""
    return pwd_context.hash(password)


def create_access_token(data: dict, expires_delta: Optional[timedelta] = None) -> str:
    """
    Create a JWT access token
    
    Args:
        data: Dictionary containing user information
        expires_delta: Optional expiration time delta
    
    Returns:
        Encoded JWT token
    """
    to_encode = data.copy()
    
    if expires_delta:
        expire = datetime.utcnow() + expires_delta
    else:
        expire = datetime.utcnow() + timedelta(minutes=settings.ACCESS_TOKEN_EXPIRE_MINUTES)
    
    to_encode.update({"exp": expire})
    encoded_jwt = jwt.encode(to_encode, settings.SECRET_KEY, algorithm=settings.ALGORITHM)
    
    return encoded_jwt


def decode_access_token(token: str) -> TokenData:
    """
    Decode and validate a JWT access token
    
    Args:
        token: JWT token string
    
    Returns:
        TokenData object containing user information
    
    Raises:
        AuthenticationException: If token is invalid or expired
    """
    try:
        payload = jwt.decode(token, settings.SECRET_KEY, algorithms=[settings.ALGORITHM])
        user_id: str = payload.get("user_id")
        role: str = payload.get("role")
        
        if user_id is None or role is None:
            raise AuthenticationException("Invalid token payload")
        
        return TokenData(user_id=user_id, role=UserRole(role))
    
    except JWTError as e:
        logger.error(f"JWT decode error: {str(e)}")
        raise AuthenticationException("Could not validate credentials")


async def authenticate_user(email: str, password: str) -> User:
    """
    Authenticate a user with email and password
    
    Args:
        email: User email
        password: User password
    
    Returns:
        Authenticated User object
    
    Raises:
        AuthenticationException: If authentication fails
    """
    user = await User.filter(email=email).first()
    
    if not user:
        logger.warning(f"Login attempt with non-existent email: {email}")
        raise AuthenticationException("Invalid email or password")
    
    if not user.is_active:
        logger.warning(f"Login attempt for inactive user: {email}")
        raise AuthenticationException("Account is inactive")
    
    if not verify_password(password, user.password_hash):
        logger.warning(f"Invalid password attempt for user: {email}")
        raise AuthenticationException("Invalid email or password")
    
    logger.info(f"User authenticated successfully: {email}")
    return user


async def register_user(user_data: UserRegister) -> User:
    """
    Register a new user
    
    Args:
        user_data: User registration data
    
    Returns:
        Created User object
    
    Raises:
        ValidationException: If email already exists
    """
    logger.info(f"Starting registration for email: {user_data.email}")
    
    # Check if email already exists
    existing_user = await User.filter(email=user_data.email).first()
    if existing_user:
        raise ValidationException("Email already registered")
    
    # Hash password
    hashed_password = get_password_hash(user_data.password)
    
    # Create user - convert enum to string value for Tortoise ORM
    user = await User.create(
        name=user_data.name,
        email=user_data.email,
        password_hash=hashed_password,
        role=user_data.role.value if hasattr(user_data.role, 'value') else user_data.role
    )
    
    logger.info(f"New user registered: {user.email} with role {user.role}")
    return user


async def get_user_by_id(user_id: str) -> Optional[User]:
    """
    Get user by ID
    
    Args:
        user_id: User UUID
    
    Returns:
        User object or None
    """
    return await User.filter(id=user_id).first()
