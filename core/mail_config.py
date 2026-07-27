from fastapi_mail import ConnectionConfig,FastMail
from dotenv import load_dotenv
import os

load_dotenv()

MAIL_USERNAME = os.getenv("MAIL_USERNAME")
MAIL_PASSWORD = os.getenv("MAIL_PASSWORD")
MAIL_FROM = os.getenv("MAIL_FROM")
MAIL_PORT = int(os.getenv("MAIL_PORT"))
MAIL_SERVER = os.getenv("MAIL_SERVER")
MAIL_STARTTLS = os.getenv("MAIL_STARTTLS") == "True"
MAIL_SSL_TLS = os.getenv("MAIL_SSL_TLS") == "True"

conf = ConnectionConfig(
    MAIL_USERNAME = MAIL_USERNAME,
    MAIL_PASSWORD= MAIL_PASSWORD,
    MAIL_SERVER=MAIL_SERVER,
    MAIL_FROM = MAIL_FROM,
    MAIL_PORT = MAIL_PORT,
    MAIL_STARTTLS = MAIL_STARTTLS,
    MAIL_SSL_TLS= MAIL_SSL_TLS,
    USE_CREDENTIALS= True,
    VALIDATE_CERTS=True
)

fm = FastMail(conf)

print("USERNAME:", MAIL_USERNAME)
print("FROM:", MAIL_FROM)
print("PASSWORD LENGTH:", len(MAIL_PASSWORD))
print("PASSWORD STARTS WITH:", MAIL_PASSWORD[:2])


