
import boto3
import json

# AWS configuration
REGION = "ap-south-1"
SECRET_NAME = "linkedin/auto-publisher"

# Connect to AWS Secrets Manager
client = boto3.client(
    "secretsmanager",
    region_name=REGION
)

# Retrieve secret
response = client.get_secret_value(
    SecretId=SECRET_NAME
)

# Parse secret JSON
secret = json.loads(response["SecretString"])

# Get LinkedIn access token
access_token = secret["access_token"]

# Verify without exposing token
if access_token == "REPLACE_WITH_LINKEDIN_TOKEN":
    print("Placeholder detected. Real token not configured yet.")
else:
    print("LinkedIn access token retrieved successfully!")
