
import boto3
import json
import requests

client = boto3.client(
    "secretsmanager",
    region_name="ap-south-1"
)

response = client.get_secret_value(
    SecretId="linkedin/auto-publisher"
)

secret = json.loads(response["SecretString"])
token = secret["access_token"]

headers = {
    "Authorization": f"Bearer {token}"
}

url = "https://api.linkedin.com/v2/userinfo"

response = requests.get(
    url,
    headers=headers,
    timeout=30
)

print("Status Code:", response.status_code)

if response.status_code == 200:
    data = response.json()

    print("Authentication successful!")
    print("Member ID:", data.get("sub"))
    print("Name:", data.get("name"))
else:
    print("Authentication failed!")
    print("Error:", response.text)

