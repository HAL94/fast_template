from sqlalchemy import URL

from app.settings import settings

DATABASE_URL = URL.create(
    drivername="postgresql+asyncpg",
    username=settings.postgres.user,
    password=settings.postgres.pw,
    host=settings.postgres.server,
    database=settings.postgres.db,
    port=settings.postgres.port,
)
