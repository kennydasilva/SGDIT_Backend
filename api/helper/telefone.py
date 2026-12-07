import re

# Telemóvel de Moçambique: nove algarismos começados por 82 a 87, com ou
# sem o indicativo. A mesma regra está no frontend (validationSchemas.ts).
_FORMATO = re.compile(r"(?:\+?258)?(8[2-7]\d{7})")

MENSAGEM_TELEFONE = "Número de telemóvel inválido (9 dígitos, começado por 82 a 87)"


def validar_telefone(texto):
    """Devolve (número, None) na forma única "+258841234567", ou
    (None, mensagem de erro)."""
    partes = _FORMATO.fullmatch(re.sub(r"[\s()-]", "", str(texto or "")))
    if not partes:
        return None, MENSAGEM_TELEFONE

    return f"+258{partes.group(1)}", None
