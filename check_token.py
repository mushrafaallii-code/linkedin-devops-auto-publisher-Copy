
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
token = secret["access_token"].strip()

print("Token exists:", bool(token))
print("Token length:", len(token))
print("Contains whitespace:", any(c.isspace() for c in token))

headers = {
    "Authorization": f"Bearer {token}"
}

result = requests.get(
    "https://api.linkedin.com/v2/userinfo",
    headers=headers,
    timeout=30
)

print("HTTP Status:", result.status_code)

if result.status_code == 200:
    print("LinkedIn authentication successful!")
    print("Member ID:", result.json().get("sub"))
else:
    print("Authentication failed:", result.text)
