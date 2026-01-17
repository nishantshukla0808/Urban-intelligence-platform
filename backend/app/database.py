from tortoise import Tortoise
from app.config import settings
import ssl
from urllib.parse import urlparse


def _build_ssl_context() -> ssl.SSLContext:
    """Create an SSL context for secure DB connections."""
    ssl_context = ssl.create_default_context()
    ssl_context.check_hostname = False
    ssl_context.verify_mode = ssl.CERT_NONE
    return ssl_context


def _parse_database_url():
    """Parse DATABASE_URL from settings and return credential pieces."""
    parsed = urlparse(settings.DATABASE_URL)
    if not parsed.scheme or not parsed.hostname:
        raise ValueError("Invalid DATABASE_URL. Expected format: postgres://user:pass@host:port/db")
    if not parsed.username or not parsed.password:
        raise ValueError("DATABASE_URL must include username and password.")

    credentials = {
        "host": parsed.hostname,
        "port": parsed.port or 5432,
        "user": parsed.username,
        "password": parsed.password,
        "database": parsed.path.lstrip("/") or "postgres",
    }

    if settings.DATABASE_SSL:
        credentials["ssl"] = _build_ssl_context()

    return credentials


def get_database_config():
    """Get database configuration derived from environment settings."""
    return {
        "default": {
            "engine": "tortoise.backends.asyncpg",
            "credentials": _parse_database_url(),
        }
    }


TORTOISE_ORM = {
    "connections": get_database_config(),
    "apps": {
        "models": {
            "models": ["app.models"],
            "default_connection": "default",
        }
    },
    "use_tz": False,
    "timezone": "UTC"
}


async def init_db():
    """Initialize database connection"""
    await Tortoise.init(config=TORTOISE_ORM)
    await Tortoise.generate_schemas()


async def close_db():
    """Close database connection"""
    await Tortoise.close_connections()
