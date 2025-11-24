from datetime import datetime

class HashSignature:
    def __init__(self, document_id, hash_value, operation, signed_by, signature):
        self.document_id = document_id
        self.hash = hash_value
        self.operation = operation
        self.signed_at = datetime.utcnow().isoformat() + 'Z'
        self.signed_by = signed_by
        self.signature = signature
    def to_dict(self):
        return {
            "document_id": self.document_id,
            "hash": self.hash,
            "operation": self.operation,
            "signed_at": self.signed_at,
            "signed_by": self.signed_by,
            "signature": self.signature
        }
