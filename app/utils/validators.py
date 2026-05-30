import re
 
 
EMAIL_REGEX = re.compile(r"^[a-zA-Z0-9_.+-]+@[a-zA-Z0-9-]+\.[a-zA-Z0-9-.]+$")
 
 
def is_valid_email(email: str) -> bool:
    """Valida formato básico de e-mail."""
    return bool(EMAIL_REGEX.match(email))
 
 
def calcular_prioridade(valor_patrimonio: int, limiar: int = 200_000) -> str:
    """
    Regra de negócio central de prioridade.
    - valor >= limiar  → prioridade_alta
    - valor <  limiar  → prioridade_normal
    """
    if valor_patrimonio >= limiar:
        return "prioridade_alta"
    return "prioridade_normal"
 