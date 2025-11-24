class CcbValidator:
    @staticmethod
    def validate(texto: str) -> bool:
        # Validação simples, pode ser expandida
        return "Cédula de Crédito Bancário" in texto
