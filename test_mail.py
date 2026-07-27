import asyncio
from aiosmtplib import SMTP

async def main():
    smtp = SMTP(
        hostname="smtp.gmail.com",
        port=587,
        start_tls=True,
    )

    await smtp.connect()
    print("Connected!")
    await smtp.quit()

asyncio.run(main())