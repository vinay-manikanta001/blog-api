from core.mail_config import fm
from fastapi_mail import MessageSchema


async def send_email(recipient : str,subject : str,body : str):

    message = MessageSchema(
        recipients=[recipient],
        subject=subject,
        body  = body,
        subtype="plain"

    )

    await fm.send_message(message)
