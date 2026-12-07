import pytest

from api.helper.telefone import MENSAGEM_TELEFONE, validar_telefone
from api.service.sms_service import SmsService


@pytest.mark.parametrize("texto", [
    "841234567", "84 123 4567", "+258 84 123 4567", "258841234567",
])
def test_aceita_e_uniformiza(texto):
    assert validar_telefone(texto) == ("+258841234567", None)
    assert SmsService.normalizar_numero(texto) == "258841234567"


@pytest.mark.parametrize("texto", [
    None, "", "800000000", "811234567", "881234567", "990000000",
    "84123456", "8412345678", "abc841234567",
])
def test_recusa(texto):
    assert validar_telefone(texto) == (None, MENSAGEM_TELEFONE)
    assert SmsService.normalizar_numero(texto) is None
