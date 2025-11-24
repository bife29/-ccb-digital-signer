class VerifyDocumentHashQuery:
    def __init__(self, document_id, pdf_bytes):
        self.document_id = document_id
        self.pdf_bytes = pdf_bytes
