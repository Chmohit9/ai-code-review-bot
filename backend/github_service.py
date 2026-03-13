import requests
import hashlib
import hmac
import json

from config.settings import (
    GITHUB_TOKEN,
    WEBHOOK_SECRET
)


GITHUB_API_URL = "https://api.github.com"


headers = {
    "Authorization": f"Bearer {GITHUB_TOKEN}",
    "Accept": "application/vnd.github+json"
}


# ---------------------------------------------------
# Verify GitHub Webhook Signature
# ---------------------------------------------------

def verify_webhook_signature(headers_in, payload):

    signature = headers_in.get("X-Hub-Signature-256")

    if signature is None:
        return False

    mac = hmac.new(
        WEBHOOK_SECRET.encode(),
        msg=json.dumps(payload).encode(),
        digestmod=hashlib.sha256
    )

    expected_signature = "sha256=" + mac.hexdigest()

    return hmac.compare_digest(expected_signature, signature)


# ---------------------------------------------------
# Fetch Pull Request Files
# ---------------------------------------------------

def get_pull_request_files(repo_name, pr_number):

    url = f"{GITHUB_API_URL}/repos/{repo_name}/pulls/{pr_number}/files"

    response = requests.get(url, headers=headers)

    if response.status_code != 200:
        raise Exception("Failed to fetch PR files")

    files = response.json()

    results = []

    for file in files:

        results.append({
            "filename": file["filename"],
            "patch": file.get("patch", ""),
            "status": file["status"]
        })

    return results


# ---------------------------------------------------
# Post Comment on Pull Request
# ---------------------------------------------------

def post_review_comment(repo_name, pr_number, comment):

    url = f"{GITHUB_API_URL}/repos/{repo_name}/issues/{pr_number}/comments"

    data = {
        "body": comment
    }

    response = requests.post(
        url,
        headers=headers,
        json=data
    )

    if response.status_code not in [200, 201]:
        raise Exception("Failed to post GitHub comment")

    return response.json()


# ---------------------------------------------------
# Fetch Repository Details (Optional utility)
# ---------------------------------------------------

def get_repository_details(repo_name):

    url = f"{GITHUB_API_URL}/repos/{repo_name}"

    response = requests.get(url, headers=headers)

    if response.status_code != 200:
        raise Exception("Failed to fetch repository info")

    return response.json()