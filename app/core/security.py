from fastapi import Security, HTTPException
from fastapi.security import APIKeyHeader
from starlette import status

from app.core.config import settings

api_key_header = APIKeyHeader(name='X-API_Key')


async def get_api_key(api_key: str = Security(api_key_header)) -> str:
    if api_key != settings.API_KEY:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail='Неверный ключ API'
        )

    return api_key
