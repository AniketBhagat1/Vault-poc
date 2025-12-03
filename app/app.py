import os
import requests
import time

VAULT_ADDR = os.getenv("VAULT_ADDR", "http://vault:8200")
VAULT_TOKEN = os.getenv("VAULT_TOKEN", "root")
SECRET_PATH = "secret/data/myapp/config"

def get_secret():
    url = f"{VAULT_ADDR}/v1/{SECRET_PATH}"
    headers = {"X-Vault-Token": VAULT_TOKEN}
    resp = requests.get(url, headers=headers)
    if resp.status_code == 200:
        data = resp.json()["data"]["data"]
        print("✅ Secret fetched successfully:", data)
    else:
        print("❌ Failed to fetch secret:", resp.text)

if __name__ == "__main__":
    print("Waiting for Vault to be ready...")
    time.sleep(5)
    print("Fetching secret from Vault...")
    get_secret()

