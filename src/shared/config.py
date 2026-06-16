"""
Centralized settings — loaded from environment variables.
Secrets are fetched from Key Vault at runtime via get_secret().
"""
from functools import lru_cache

from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8", extra="ignore")

    environment: str = "development"
    log_level: str = "INFO"

    # Key Vault — the ONLY secret we need in .env
    key_vault_url: str = Field(..., alias="KEY_VAULT_URL")

    # AI Services multi-service endpoint (F0 tier)
    ai_services_endpoint: str = Field(..., alias="AI_SERVICES_ENDPOINT")

    # Azure AI Search
    azure_search_endpoint: str = Field(default="", alias="AZURE_SEARCH_ENDPOINT")
    azure_search_index_name: str = Field(default="fabrikam-knowledge", alias="AZURE_SEARCH_INDEX_NAME")

    # Azure OpenAI
    azure_openai_endpoint: str = Field(default="", alias="AZURE_OPENAI_ENDPOINT")
    azure_openai_deployment_gpt: str = Field(default="gpt-4o", alias="AZURE_OPENAI_DEPLOYMENT_GPT")
    azure_openai_deployment_embeddings: str = Field(
        default="text-embedding-3-small", alias="AZURE_OPENAI_DEPLOYMENT_EMBEDDINGS"
    )
    azure_openai_api_version: str = Field(
        default="2024-02-15-preview", alias="AZURE_OPENAI_API_VERSION"
    )

    # Storage
    azure_storage_account_name: str = Field(default="stai102hub", alias="AZURE_STORAGE_ACCOUNT_NAME")
    azure_storage_container_documents: str = Field(
        default="documents", alias="AZURE_STORAGE_CONTAINER_DOCUMENTS"
    )
    azure_storage_container_images: str = Field(
        default="images", alias="AZURE_STORAGE_CONTAINER_IMAGES"
    )

    # Application Insights
    applicationinsights_connection_string: str = Field(
        default="", alias="APPLICATIONINSIGHTS_CONNECTION_STRING"
    )


@lru_cache(maxsize=1)
def get_settings() -> Settings:
    return Settings()
