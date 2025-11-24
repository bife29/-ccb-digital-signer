class Ccb:
    def __init__(self, texto: str):
        self.texto = texto
    def is_valid(self) -> bool:
        # Validação defensiva: verifica termos-chave
        return "Cédula de Crédito Bancário" in self.texto
