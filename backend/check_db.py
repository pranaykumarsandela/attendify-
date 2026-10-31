import asyncio
from database import AsyncSessionLocal
from models import Attendance, Subject
from sqlalchemy import select

async def run():
    async with AsyncSessionLocal() as db:
        s = (await db.execute(select(Subject))).scalars().first()
        print('Total classes:', s.total_classes if s else 'None')
        res = await db.execute(select(Attendance))
        print(['_'.join([r.roll_no, str(r.period), r.status]) for r in res.scalars().all()])

asyncio.run(run())
