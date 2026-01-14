# config.py
import boto3
import json
import os
from botocore.exceptions import ClientError

def get_db_credentials():
    """
    Fetch database credentials from AWS Secrets Manager.
    Assumes the instance has IAM role with secretsmanager:GetSecretValue permission.
    """
    secret_name = "capstone/blog/db-credentials"
    region_name = "us-east-1"  # Update if using different region

    # Create a Secrets Manager client
    session = boto3.session.Session()
    client = session.client(
        service_name='secretsmanager',
        region_name=region_name
    )

    try:
        get_secret_value_response = client.get_secret_value(
            SecretId=secret_name
        )
    except ClientError as e:
        raise e

    # Parse the secret string
    secret = json.loads(get_secret_value_response['SecretString'])
    
    return {
        'username': secret['username'],
        'password': secret['password'],
        'host': secret['host'],
        'port': secret['port'],
        'dbname': 'blogdb'
    }

# Build SQLAlchemy-compatible URI
try:
    db_creds = get_db_credentials()
    SQLALCHEMY_DATABASE_URI = (
        f"postgresql://{db_creds['username']}:{db_creds['password']}"
        f"@{db_creds['host']}:{db_creds['port']}/{db_creds['dbname']}"
    )
except Exception as e:
    # Fallback for local development (optional)
    SQLALCHEMY_DATABASE_URI = "sqlite:///local.db"
    print(f"⚠️ Using SQLite fallback: {e}")