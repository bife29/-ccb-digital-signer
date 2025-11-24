class KmsSignatureClient:
    def sign(self, hash_value: str) -> str:
        # TODO: Integrar com AWS KMS para assinar hash (HMAC)
        return "KMS::sig:base64value"
    def verify(self, hash_value: str, signature: str) -> bool:
        # TODO: Integrar com AWS KMS para verificar assinatura
        return True
