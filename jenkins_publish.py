
import boto3
import json
import requests
import os

REGION = "ap-south-1"
SECRET_NAME = "linkedin/auto-publisher"

def get_linkedin_token():
    aws = boto3.client(
        "secretsmanager",
        region_name=REGION
    )

    response = aws.get_secret_value(
        SecretId=SECRET_NAME
    )

    secret = json.loads(response["SecretString"])
    return secret["access_token"]


def get_member_id(token):
    headers = {
        "Authorization": f"Bearer {token}"
    }

    response = requests.get(
        "https://api.linkedin.com/v2/userinfo",
        headers=headers,
        timeout=30
    )

    response.raise_for_status()
    return response.json()["sub"]


def publish_post(token, member_id, content):
    url = "https://api.linkedin.com/rest/posts"

    headers = {
        "Authorization": f"Bearer {token}",
        "LinkedIn-Version": "202609",
        "X-Restli-Protocol-Version": "2.0.0",
        "Content-Type": "application/json"
    }

    payload = {
        "author": f"urn:li:person:{member_id}",
        "commentary": content,
        "visibility": "PUBLIC",
        "distribution": {
            "feedDistribution": "MAIN_FEED",
            "targetEntities": [],
            "thirdPartyDistributionChannels": []
        },
        "lifecycleState": "PUBLISHED",
        "isReshareDisabledByAuthor": False
    }

    response = requests.post(
        url,
        headers=headers,
        json=payload,
        timeout=30
    )

    if response.status_code == 201:
        print("LinkedIn post published successfully!")
        print("Post ID:", response.headers.get("x-restli-id"))
    else:
        raise Exception(
            f"Publishing failed: {response.status_code} "
            f"{response.text}"
        )


if __name__ == "__main__":
    print("Starting Jenkins LinkedIn publisher...")

    token = get_linkedin_token()
    member_id = get_member_id(token)

    content = os.environ.get("LINKEDIN_POST_TEXT")

    if not content:
        raise ValueError("LINKEDIN_POST_TEXT is not configured")

    publish_post(token, member_id, content)
