
import boto3
import json
import requests

# AWS configuration
REGION = "ap-south-1"
SECRET_NAME = "linkedin/auto-publisher"

# Retrieve LinkedIn token
aws = boto3.client(
    "secretsmanager",
    region_name=REGION
)

response = aws.get_secret_value(
    SecretId=SECRET_NAME
)

secret = json.loads(response["SecretString"])
token = secret["access_token"]

# Get LinkedIn member ID
headers = {
    "Authorization": f"Bearer {token}"
}

profile = requests.get(
    "https://api.linkedin.com/v2/userinfo",
    headers=headers,
    timeout=30
)

profile.raise_for_status()

member_id = profile.json()["sub"]

# Create author URN
author = f"urn:li:person:{member_id}"

# Prepare post
post_content = {
    "author": author,
    "commentary": (
        "🚀 Building my own DevOps automation project!\n\n"
        "Today, I integrated Python with AWS Secrets Manager "
        "to securely retrieve credentials and authenticate "
        "with the LinkedIn API.\n\n"
        "Next step: Automating the publishing pipeline "
        "using Jenkins and GitHub.\n\n"
        "#DevOps #AWS #Python #Jenkins #Automation"
    ),
    "visibility": "PUBLIC",
    "distribution": {
        "feedDistribution": "MAIN_FEED",
        "targetEntities": [],
        "thirdPartyDistributionChannels": []
    },
    "lifecycleState": "PUBLISHED",
    "isReshareDisabledByAuthor": False
}

# LinkedIn API headers
headers = {
    "Authorization": f"Bearer {token}",
    "LinkedIn-Version": "202609",
    "X-Restli-Protocol-Version": "2.0.0",
    "Content-Type": "application/json"
}

# Publish post
url = "https://api.linkedin.com/rest/posts"

print("Publishing LinkedIn post...")

result = requests.post(
    url,
    headers=headers,
    json=post_content,
    timeout=30
)

print("Status Code:", result.status_code)

if result.status_code == 201:
    post_id = result.headers.get("x-restli-id")

    print("LinkedIn post published successfully!")
    print("Post ID:", post_id)

else:
    print("Publishing failed!")
    print("Response:", result.text)

