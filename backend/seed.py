import asyncio
from sqlalchemy.future import select
from database import AsyncSessionLocal
from models import HOD, Subject, Attendance
from routers.auth import get_password_hash
import logging

logger = logging.getLogger(__name__)

async def seed_db():
    async with AsyncSessionLocal() as db:
        # Ensure HOD shyamala@gmail.com exists with password '1'
        result = await db.execute(select(HOD).where(HOD.email == "shyamala@gmail.com"))
        hod = result.scalars().first()
        if not hod:
            logger.info("Seeding database with default HOD shyamala@gmail.com...")
            hod = HOD(name="Shyamala", email="shyamala@gmail.com", password_hash=get_password_hash("1"), department="CSE")
            db.add(hod)
        else:
            hod.password_hash = get_password_hash("1")
        await db.commit()
        logger.info("HOD shyamala@gmail.com verified successfully.")
