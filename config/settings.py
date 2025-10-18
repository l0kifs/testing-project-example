"""
Application settings using Pydantic BaseSettings.

This module provides centralized configuration management with:
- Environment variable support
- Validation and type conversion
- Hierarchical settings structure
- Logging configuration
- Feature flags and toggles
"""

from pathlib import Path

from pydantic import BaseModel, Field, field_validator
from pydantic_settings import BaseSettings, SettingsConfigDict


class LoggingSettings(BaseModel):
    """Logging configuration settings."""

    level: str = Field(
        "INFO", description="Minimum log level (DEBUG, INFO, WARNING, ERROR, CRITICAL)"
    )
    log_to_file: bool = Field(True, description="Whether to log to file")
    log_to_console: bool = Field(True, description="Whether to log to console")
    log_files_dir: Path = Field(
        Path("data/logs"), description="Directory to store log files"
    )
    json_format: bool = Field(
        False, description="Whether to use JSON structured logging"
    )
    rotation: str = Field(
        "10 MB", description="File rotation policy (e.g., '10 MB', '1 day')"
    )
    retention: str = Field(
        "1 week", description="Log retention policy (e.g., '1 week', '10 days')"
    )
    compression: str = Field("zip", description="Compression format for rotated logs")

    @field_validator("level")
    @classmethod
    def validate_level(cls, value: str) -> str:
        allowed_levels = {"DEBUG", "INFO", "SUCCESS", "WARNING", "ERROR", "CRITICAL"}
        if value.upper() not in allowed_levels:
            raise ValueError(f"Log level must be one of: {', '.join(allowed_levels)}")
        return value.upper()


class Settings(BaseSettings):
    """Main project settings class."""

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        env_nested_delimiter="__",
        case_sensitive=False,
        extra="ignore",
    )

    # Logging settings
    logging: LoggingSettings = LoggingSettings()

    @property
    def project_root(self) -> Path:
        """Get the project root directory."""
        return Path(__file__).parent.parent


# Global settings instance
settings = Settings()
