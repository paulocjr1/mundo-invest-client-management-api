from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    DATABASE_URL: str = "sqlite:///./mundo_invest.db"
    PIPEFY_API_URL: str = "https://api.pipefy.com/graphql"
    PIPEFY_TOKEN: str = "SEU_TOKEN_AQUI"
    PIPEFY_PIPE_ID: str = "SEU_PIPE_ID_AQUI"

    PATRIMONIO_MINIMO_ALTA_PRIORIDADE: int = 200_000

    class Config:
        env_file = ".env"
        extra = "ignore"


settings = Settings()