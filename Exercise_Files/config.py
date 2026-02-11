from pydantic_settings import BaseSettings, SettingsConfigDict


class OpenAIKeySettings(BaseSettings):

    model_config = SettingsConfigDict(
        env_file='../.env',
        env_ignore_empty=True,
        extra='ignore'
    )

    OPENAI_API_KEY: str


openaisettings = OpenAIKeySettings()
