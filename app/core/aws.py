import boto3
import json

from app.core.config import settings

session = boto3.session.Session()

client = session.client(
    service_name="secretsmanager",
    region_name=settings.AWS_REGION,
)

def get_secret():
    response = client.get_secret_value(
        SecretId=settings.AWS_SECRET_NAME
    )

    return json.loads(response["SecretString"])