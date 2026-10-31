import asyncio
from database import AsyncSessionLocal
from models import Student
from sqlalchemy import select

async def run():
    async with AsyncSessionLocal() as db:
        res = await db.execute(select(Student))
        for s in res.scalars().all():
            print(s.roll_no, repr(s.student_email), repr(s.parent_email))

asyncio.run(run())
