from app.domain.validators.ccb_validator import CcbValidator
import uuid

class SignCcbUseCase:
    def __init__(self, pdf_handler, signer, s3_handler):
        self.pdf_handler = pdf_handler
        self.signer = signer
        self.s3_handler = s3_handler
    def execute(self, command):
        texto = self.pdf_handler.extract_text(command.s3_path)
        if not CcbValidator.validate(texto):
            return {"s3_path": command.s3_path, "status": "rejeitado", "mensagem": "Documento não é uma CCB válida"}
        pdf_endossado = self.pdf_handler.insert_endorsement(command.s3_path)
        pdf_assinado = self.signer.sign(pdf_endossado, command.token)
        s3_path_final = self.s3_handler.upload(pdf_assinado)
        return {"s3_path": s3_path_final, "status": "assinado", "mensagem": "Sucesso"}
    
    def execute_batch(self, commands):
        lote_id = str(uuid.uuid4())
        documentos = []
        for command in commands:
            texto = self.pdf_handler.extract_text(command.s3_path)
            if not CcbValidator.validate(texto):
                documentos.append({
                    "arquivo": command.s3_path,
                    "status": "erro",
                    "erro": "Documento não identificado como CCB"
                })
                continue
            pdf_endossado = self.pdf_handler.insert_endorsement(command.s3_path)
            pdf_assinado = self.signer.sign(pdf_endossado, command.token)
            s3_path_final = self.s3_handler.upload(pdf_assinado)
            documentos.append({
                "arquivo": command.s3_path,
                "status": "assinado_com_sucesso",
                "path_endossado": s3_path_final
            })
        return {"lote_id": lote_id, "documentos": documentos}
