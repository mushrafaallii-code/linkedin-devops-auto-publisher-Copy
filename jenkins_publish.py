
import boto3
import json
import requests
import os

REGION = "ap-south-1"
SECRET_NAME = "linkedin/auto-publisher"
LINKEDIN_VERSION = "202609"


def get_linkedin_token():
    client = boto3.client(
        "secretsmanager",
        region_name=REGION
    )

    response = client.get_secret_value(
        SecretId=SECRET_NAME
    )

    secret = json.loads(response["SecretString"])
    return secret["access_token"]


def publish_post(token, member_id, content):

    url = "https://api.linkedin.com/rest/posts"

    headers = {
        "Authorization": f"Bearer {token}",
        "LinkedIn-Version": LINKEDIN_VERSION,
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

    print("Starting LinkedIn publisher...")

    token = get_linkedin_token()

    member_id = os.environ["LINKEDIN_MEMBER_ID"]
    content = os.environ["LINKEDIN_POST_TEXT"]

    dry_run = os.getenv("DRY_RUN", "true").lower() == "true"

    if not content.strip():
        raise ValueError("Post content cannot be empty")

    if dry_run:
        print("DRY RUN: No LinkedIn post published.")
        print("Member ID configured:", member_id)
        print("Post content validated:", len(content), "characters")
    else:
        publish_post(token, member_id, content)

