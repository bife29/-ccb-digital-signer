from app.domain.validators.ccb_validator import CcbValidator

def test_ccb_validator():
    assert CcbValidator.validate("Cédula de Crédito Bancário - Teste")
    assert not CcbValidator.validate("Outro documento")
