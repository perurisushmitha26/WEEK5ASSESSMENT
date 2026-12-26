import secrets

from fastapi import Depends, Header, HTTPException, status

from .config import Settings, get_settings


def require_api_key(
    x_api_key: str = Header(
        default=None,
        alias="X-API-Key"
    ),
    settings: Settings = Depends(get_settings)
):

    if not x_api_key:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="API key is missing"
        )

    valid = any(
        secrets.compare_digest(x_api_key, key)
        for key in settings.api_keys
    )

    if not valid:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Invalid API key"
        )

    return True
