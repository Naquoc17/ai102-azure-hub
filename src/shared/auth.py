"""
Shared authentication helpers — AI-102 L03 pattern.

DefaultAzureCredential chain:
  local dev  → az login (AzureCliCredential)
  Azure prod → Managed Identity (ManagedIdentityCredential)

Never hardcode keys. All secrets come from Key Vault.
"""
from functools import lru_cache

from azure.identity import DefaultAzureCredential
from azure.keyvault.secrets import SecretClient


@lru_cache(maxsize=1)
def get_credential() -> DefaultAzureCredential:
    # Exam: CQ057 — custom subdomain + private endpoint required for AAD token auth
    return DefaultAzureCredential()


def get_secret(vault_url: str, secret_name: str) -> str:
    client = SecretClient(vault_url=vault_url, credential=get_credential())
    return client.get_secret(secret_name).value
