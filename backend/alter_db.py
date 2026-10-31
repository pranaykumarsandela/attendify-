import asyncio
from database import AsyncSessionLocal
from sqlalchemy import text

async def alter_db():
    async with AsyncSessionLocal() as db:
        try:
            await db.execute(text("ALTER TABLE attendance ADD COLUMN outgoing_at TIMESTAMP WITHOUT TIME ZONE"))
            await db.commit()
            print("Successfully added outgoing_at column")
        except Exception as e:
            if "already exists" in str(e).lower():
                print("Column already exists")
            else:
                print(f"Error: {e}")

if __name__ == "__main__":
    asyncio.run(alter_db())
