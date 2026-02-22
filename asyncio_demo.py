import asyncio

async def fetch_data(task_name):
    print(f"เริ่มดึงข้อมูล {task_name}")
    await asyncio.sleep(2)
    print(f"ดึงข้อมูล {task_name} เสร็จแล้ว")

async def main():
    tasks = [
        fetch_data("API-1"),
        fetch_data("API-2"),
        fetch_data("API-3")
    ]
    await asyncio.gather(*tasks)

asyncio.run(main())