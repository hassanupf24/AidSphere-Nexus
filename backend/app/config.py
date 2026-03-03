"""
AidSphere Nexus - Configuration Management
Centralizes all environment variables and system settings.
"""
from pydantic_settings import BaseSettings
from typing import Optional
from functools import lru_cache


class Settings(BaseSettings):
    """Application settings loaded from environment variables."""

    # Application
    APP_NAME: str = "AidSphere Nexus"
    APP_VERSION: str = "1.0.0"
    DEBUG: bool = False
    ENVIRONMENT: str = "development"

    # Server
    HOST: str = "0.0.0.0"
    PORT: int = 8000
    WORKERS: int = 4

    # Database
    DATABASE_URL: str = "postgresql+asyncpg://postgres:password@localhost:5432/aidsphere_nexus"
    DB_POOL_SIZE: int = 20
    DB_MAX_OVERFLOW: int = 10

    # Redis
    REDIS_URL: str = "redis://localhost:6379/0"

    # Security
    SECRET_KEY: str = "change-me-in-production-use-256-bit-key"
    JWT_ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 30
    REFRESH_TOKEN_EXPIRE_DAYS: int = 7
    ENCRYPTION_KEY: str = "change-me-32-byte-encryption-key!"

    # CORS
    CORS_ORIGINS: str = "http://localhost:3000,http://localhost:8000"

    # AI/ML
    MODEL_CONFIDENCE_THRESHOLD: float = 0.7
    MAX_BATCH_SIZE: int = 1000
    EXPLAINABILITY_ENABLED: bool = True

    # Audit
    AUDIT_LOG_ENABLED: bool = True
    AUDIT_RETENTION_DAYS: int = 365

    # Multi-tenant
    MAX_TENANTS: int = 100
    TENANT_ISOLATION: bool = True

    # Rate Limiting
    RATE_LIMIT_PER_MINUTE: int = 60

    @property
    def cors_origins_list(self) -> list[str]:
        return [origin.strip() for origin in self.CORS_ORIGINS.split(",")]

    class Config:
        env_file = ".env"
        case_sensitive = True


@lru_cache()
def get_settings() -> Settings:
    """Cached settings instance."""
    return Settings()
