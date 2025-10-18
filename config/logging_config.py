"""
Logging configuration for the testing project using Loguru.

This module provides centralized logging setup with support for:
- Console logging for development
- File logging with rotation and retention
- Structured logging in JSON format
- Contextual logging with extra data
- Automatic error catching and logging
"""

import sys

from loguru import logger

from config.settings import LoggingSettings


class LoggingConfig:
    """
    Centralized logging configuration class using Loguru.

    This class encapsulates all logging setup and provides methods for
    configuring and retrieving loggers with various options.
    """

    def __init__(self, settings: LoggingSettings):
        """Initialize the logging configuration with project paths."""
        self.settings = settings


    def setup_logging(self) -> None:
        """
        Configure logging for the application.
        """
        # Remove default handler
        logger.remove()

        # Common format
        if self.settings.json_format:
            # Structured JSON logging
            format_str = None  # Use default JSON serialization
            serialize = True
        else:
            # Human-readable format
            format_str = (
                "{time:YYYY-MM-DD HH:mm:ss.SSS} | "
                "{level: <8} | "
                "{name}:{function}:{line} | "
                "{message} | "
                "{extra}"
            )
            serialize = False

        # Console logging
        if self.settings.log_to_console:
            logger.add(
                sys.stderr,
                level=self.settings.level,
                format=format_str,
                serialize=serialize,
                colorize=not self.settings.json_format,
                backtrace=True,
                diagnose=True,
            )

        # File logging
        if self.settings.log_to_file:
            self.settings.log_files_dir.mkdir(parents=True, exist_ok=True)
            log_file = self.settings.log_files_dir / "app.log"
            logger.add(
                log_file,
                level=self.settings.level,
                format=format_str,
                serialize=serialize,
                rotation=self.settings.rotation,
                retention=self.settings.retention,
                compression=self.settings.compression,
                encoding="utf-8",
                backtrace=True,
                diagnose=True,
            )

            # Separate error log
            error_log_file = self.settings.log_files_dir / "error.log"
            logger.add(
                error_log_file,
                level="ERROR",
                format=format_str,
                serialize=serialize,
                rotation=self.settings.rotation,
                retention=self.settings.retention,
                compression=self.settings.compression,
                encoding="utf-8",
                backtrace=True,
                diagnose=True,
            )

    def get_logger(self, name: str | None = None):
        """
        Get a logger instance with optional name binding.

        Args:
            name: Logger name (e.g., module name)

        Returns:
            Logger instance
        """
        if name:
            return logger.bind(logger_name=name)
        return logger
