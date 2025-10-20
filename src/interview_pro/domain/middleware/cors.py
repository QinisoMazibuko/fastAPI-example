from interview_pro.domain.config import get_settings

settings = get_settings()


def get_cors_config() -> dict:
    """
    Returns CORS configuration based on environment.
    In production, restrict origins to specific domains.
    """
    if settings.debug:
        # Development: allow all origins
        return {
            "allow_origins": ["*"],
            "allow_credentials": True,
            "allow_methods": ["*"],
            "allow_headers": ["*"],
        }
    else:
        # Production: restrict to specific origins
        return {
            "allow_origins": [
                "https://yourdomain.com",
                "https://app.yourdomain.com",
            ],
            "allow_credentials": True,
            "allow_methods": ["GET", "POST", "PUT", "DELETE", "PATCH"],
            "allow_headers": ["*"],
        }
