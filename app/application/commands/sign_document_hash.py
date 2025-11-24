class SignDocumentHashCommand:
    def __init__(self, document_id, pdf_bytes, signed_by, operation):
        self.document_id = document_id
        self.pdf_bytes = pdf_bytes
        self.signed_by = signed_by
        self.operation = operation
