import asyncio
from uuid import UUID

from sqlalchemy import insert

from app.core.database import session_manager
from app.core.security.jwt import hash_password
from app.domain.auth import UserBase
from app.models import User


async def run_pg():
    async with session_manager.session() as session:
        user_1 = UserBase(
            id=UUID("76459167-5cca-45dc-8593-c624b2f62c17"),
            full_name="Jason Limbu",
            email="u1@test.com",
            hashed_password=hash_password("123456"),
        )
        user_2 = UserBase(
            id=UUID("76459167-5cca-45dc-8593-c624b2f62c18"),
            full_name="James Brown",
            email="u2@test.com",
            hashed_password=hash_password("123456"),
        )
        results = await session.execute(insert(User), params=[user_1.model_dump(), user_2.model_dump()])
        await session.commit()
        print(f"Result: {results.all()}")


if __name__ == "__main__":
    asyncio.run(run_pg())
