import asyncio
import logging
from sqlalchemy.ext.asyncio import AsyncSession
from app.database import async_session_maker
from app.models.user import User, UserRole
from app.models.organization import Organization
from app.core.security import hash_password

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

async def seed():
    async with async_session_maker() as session:
        # Create an admin organization
        org = Organization(
            name="Global Aid Network",
            description="International humanitarian organization",
            country="Global",
            org_type="INGO",
            is_active=True
        )
        session.add(org)
        await session.commit()
        await session.refresh(org)
        logger.info(f"Created Organization: {org.name}")

        # Create a platform admin user
        admin = User(
            email="admin@aidsphere.org",
            hashed_password=hash_password("adminpassword123"),
            full_name="Platform Admin",
            role=UserRole.PLATFORM_ADMIN,
            is_active=True,
            is_verified=True
        )
        session.add(admin)
        await session.commit()
        logger.info(f"Created Platform Admin: {admin.email}")

async def main():
    logger.info("Starting database seeding...")
    await seed()
    logger.info("Seeding complete.")

if __name__ == "__main__":
    asyncio.run(main())
