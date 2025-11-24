<div align="center">

# CCB Digital Signer API

<strong>PT-BR:</strong> Plataforma REST para endosso e assinatura (digital e eletrônica) de Cédulas de Crédito Bancário (CCBs) em PDF, integrável à infraestrutura AWS (KMS, S3).<br/>
<strong>EN:</strong> REST API to endorse and sign Brazilian Banking Credit Notes (CCB PDFs), leveraging AWS (KMS, S3) for secure digital & electronic signatures.

<br/>
<p>
<a href="https://github.com/bife29/ccb-digital-signer/actions/workflows/ci.yml"><img alt="CI" src="https://github.com/bife29/ccb-digital-signer/actions/workflows/ci.yml/badge.svg"/></a>
<a href="#"><img alt="License: MIT" src="https://img.shields.io/badge/license-MIT-green"/></a>
<a href="#"><img alt="Python" src="https://img.shields.io/badge/python-3.10%20|%203.11-blue"/></a>
<a href="#"><img alt="Coverage" src="https://img.shields.io/badge/coverage-soon%25-yellow"/></a>
</p>

</div>

---

## 🌟 Visão Geral / Overview

Esta API demonstra princípios de Arquitetura Limpa / Clean Architecture, separando claramente camadas de Domínio, Aplicação e Infraestrutura para facilitar evolução, testes e manutenção. Apesar de conter stubs (TODOs) para integração real com AWS e processamento avançado de PDF, já estrutura o fluxo completo de:

1. Validação defensiva do documento (é uma CCB?)
2. Endosso (inserção de página personalizada)
3. Assinatura digital ou eletrônica
4. Persistência de metadados
5. Verificação de integridade e autenticidade

---

## ✅ Principais Funcionalidades / Key Features

| Área | PT-BR | EN |
|------|-------|----|
| Assinatura Digital | Fluxo de lote (`/assinar-ccb-lote`) com validação, endosso e assinatura (stub e-CPF via KMS/HSM) | Batch signing with validation, endorsement & digital signing (stub) |
| Assinatura Eletrônica | Hash SHA-256 + assinatura via AWS KMS + registro de metadados | SHA-256 hashing + KMS signing + metadata registry |
| Verificação | Endpoint para validar assinatura eletrônica | Endpoint to verify electronic signature |
| Domínio | Value Object (`HashSignature`), Validator (`CcbValidator`) | Domain isolation via Value Object & Validator |
| Arquitetura | Camadas limpas e extensíveis | Clean, extensible layered design |
| Logging | Configuração centralizada estruturada | Central structured logging |
| Testes | Unitários + integração AWS (credenciais) | Unit + AWS env sanity tests |
| Configuração | `.env` + `python-dotenv` | `.env` based configuration |

---

## 🏗 Arquitetura / Architecture

```
            +---------------------------+
            |        Interfaces         |
            | (FastAPI Routers / Handlers)
            +-------------+-------------+
                          |
                    Application Layer
          +-----------+-----------+-----------+
          | Commands  | Queries   | UseCases  |
          +-----------+-----------+-----------+
                          |
                      Domain Core
          +-----------+-----------+-----------+
          | Models    | Validators| ValueObj  |
          +-----------+-----------+-----------+
                          |
                  Infrastructure Adapters
   +--------+-------+------+-------+----------+------+
   | PDF    | Signer| AWS  | Crypto| Storage  | Log  |
   +--------+-------+------+-------+----------+------+
```

Características técnicas:
- Separação de responsabilidades (SRP) clara por pasta.
- Dependências fluem direção Interfaces → Aplicação → Domínio (Domínio não importa detalhes externos).
- Infraestrutura plugável (ex.: trocar `Signer` para implementação real com PyHanko ou KMS sem quebrar o Domínio).

---

## 📂 Estrutura de Pastas / Folder Structure

```
app/
  domain/          # Regras de negócio
  application/     # Orquestração (use cases, commands, queries)
  infrastructure/  # Adaptações técnicas (PDF, AWS, Crypto, Storage)
  interfaces/      # FastAPI (main, routes, handlers)
infra/cross_cutting# Logging configurável
tests/             # Unit & integration tests
docs/              # Materiais de apoio/auditoria
```

---

## 📝 Endpoints

| Método | Path | Descrição (PT-BR) | Description (EN) |
|--------|------|-------------------|------------------|
| POST | `/assinar-ccb-lote` | Processa lote de PDFs S3: valida, endossa, assina, envia resultado | Batch process S3 PDFs: validate, endorse, sign, upload |
| POST | `/api/assinar-eletronico` | Assina hash do PDF (KMS) e gera metadados | Signs PDF hash (KMS) and stores metadata |
| POST | `/api/verificar-assinatura` | Verifica hash + assinatura previamente registrada | Verifies hash + stored signature |

Exemplos (curl):
```bash
curl -X POST http://localhost:8000/assinar-ccb-lote \
  -H "Content-Type: application/json" \
  -d '{"s3_paths":["s3://bucket/doc1.pdf"],"token":"TOKEN_TEMP"}'

curl -X POST "http://localhost:8000/api/assinar-eletronico?document_id=123&signed_by=user" \
  --data-binary @arquivo.pdf

curl -X POST "http://localhost:8000/api/verificar-assinatura?document_id=123" \
  --data-binary @arquivo.pdf
```

---

## 🔐 Segurança / Security

- Sem armazenamento local de chaves privadas (uso exclusivo de KMS/HSM).
- Hash e assinatura separados do conteúdo original (minimiza risco de exposição).
- Estrutura pronta para aplicar IAM least privilege em buckets e chaves.
- Facilmente integrável a trilhas de auditoria (metadados estruturados por documento).

---

## 🧪 Testes / Testing

| Tipo | Arquivo | Objetivo |
|------|---------|----------|
| Unit | `tests/test_ccb_validator.py` | Verifica regra de identificação de CCB |
| Integration | `tests/integration/test_aws_auth.py` | Sanity check de credenciais AWS (S3/KMS) |

Executar:
```powershell
pytest --cov
```

Extensões futuras sugeridas:
- Mocks com `moto` para S3/KMS.
- Testes de fluxo completo (endosso + assinatura + verificação).
- Contrato de API (ex.: Schemathesis ou Dredd).

---

## ⚙️ Dependências / Dependencies

| Categoria | Pacote | Uso |
|-----------|--------|-----|
| Web | fastapi, uvicorn | API e servidor ASGI |
| PDF | pypdf2, reportlab, pyhanko | Extração / renderização / assinatura avançada (planejado) |
| AWS | boto3 | Integração S3 / KMS |
| Crypto | python-jose, hashlib | Hashing / tokens |
| Logging | structlog (planejado), logging | Estruturação de logs |
| Util | python-dotenv | Carregar `.env` |
| Test | pytest, pytest-cov, moto, coverage | Pipeline de qualidade |

Python: `>=3.10,<3.12` (recomendado 3.11 para performance / compatibilidade de libs).

---

## 🔧 Configuração / Setup (PT-BR)

1. Clone o repositório:
```powershell
git clone <url-do-repo>
cd Api-Assinatura_CCB
```
2. Crie `.env`:
```env
AWS_ACCESS_KEY_ID=xxx
AWS_SECRET_ACCESS_KEY=xxx
AWS_DEFAULT_REGION=sa-east-1
S3_SOURCE_BUCKET=origem-bucket
S3_DEST_BUCKET=destino-bucket
S3_SOURCE_PREFIX=ccb-origem/
S3_DEST_PREFIX=endossos-assinados/
```
3. Instale dependências:
```powershell
pip install -r requirements.txt
```
4. Suba a API:
```powershell
uvicorn app.interfaces.api.main:app --reload
```
5. Abra documentação Swagger: http://localhost:8000/docs

### Setup (EN)
```powershell
git clone <repository-url>
cd Api-Assinatura_CCB
pip install -r requirements.txt
uvicorn app.interfaces.api.main:app --reload
start http://localhost:8000/docs
```

---

## 🗃 Variáveis de Ambiente / Environment Variables

| Nome | Uso |
|------|-----|
| AWS_ACCESS_KEY_ID | Credencial para AWS SDK |
| AWS_SECRET_ACCESS_KEY | Credencial secreta |
| AWS_DEFAULT_REGION | Região (ex.: sa-east-1) |
| S3_SOURCE_BUCKET | Bucket origem dos PDFs |
| S3_DEST_BUCKET | Bucket destino dos PDFs assinados |
| S3_SOURCE_PREFIX | Prefixo (path lógico) de entrada |
| S3_DEST_PREFIX | Prefixo de saída (endossados/assinados) |

Carregadas em `infrastructure/aws/s3_config.py` via `python-dotenv`.

---

## 🧩 Fluxo de Assinatura / Signing Flow

```mermaid
flowchart TD
  A[Input: s3_paths + token] --> B[Handler]
  B --> C[UseCase SignCcb]
  C --> D[PDF Handler: extract_text]
  D --> E{É CCB?}
  E -- Não --> F[Rejeita]
  E -- Sim --> G[insert_endorsement]
  G --> H[Signer.sign]
  H --> I[S3Handler.upload]
  I --> J[Resultado Lote]
```

---

## 🚀 Roadmap / Próximos Passos

| Item | Status | Comentário |
|------|--------|------------|
| Implementar PDF real (PyPDF2) | Pendente | Extrair texto verdadeiro |
| Página de endosso dinâmica | Pendente | Usar ReportLab |
| Assinatura PAdES com PyHanko | Pendente | Conformidade ITI |
| Persistência de metadados (S3/DB) | Pendente | Substituir stubs em `MetadataRepository` |
| Integração KMS real (assinatura/verify) | Pendente | Substituir retornos fixos |
| Logs estruturados JSON (structlog) | Em andamento | Configuração inicial aplicada |
| CI (GitHub Actions) | Em andamento | Workflow `ci.yml` (tests, lint, bandit) |
| Lint (ruff) | Em andamento | Dependência adicionada + step CI |

---

## 💼 Destaques para Recrutadores / Recruiter Highlights

- Clean Architecture aplicada em projeto pequeno (prova de conceito escalável).
- Separação de camadas facilita refatoração para casos de uso adicionais.
- Uso de Value Object para assinatura/hash (clareza semântica de domínio).
- Pronto para adicionar autenticação OAuth2 / JWT (estrutura modular).
- Testes já organizados para crescimento incremental.
- Roadmap claro indicando visão de amadurecimento técnico.
- Bilingue (PT/EN) para colaboração internacional.
- CI configurado (tests + lint + segurança básica) reforçando maturidade.
- Logger estruturado JSON pronto para envio a stack de observabilidade.

---

## 🤝 Contribuição / Contributing

Pull Requests são bem-vindos! Para grandes mudanças, abra primeiro uma issue descrevendo a proposta.

Sugestões de melhoria:
- Adicionar assinatura em lote paralela (async workers).
- Criar abstração de Storage multi-cloud.
- Implementar observabilidade (tracing OpenTelemetry).

---

## 📄 Licença / License

Licenciado sob MIT. Veja arquivo `LICENSE` na raiz.

---

## 🧪 Quick Smoke Test
```powershell
uvicorn app.interfaces.api.main:app --reload
Invoke-RestMethod -Uri http://localhost:8000/assinar-ccb-lote -Method POST -Body '{"s3_paths":["s3://bucket/doc.pdf"],"token":"ABC"}' -ContentType 'application/json'
```

---

## 📚 Documentos de Apoio / Supporting Docs

Consultar pasta `docs/` para exemplos de políticas e checklist de auditoria.

---

## 🛡 Validação ITI / ITI Validation

Após implementação real da assinatura PAdES, validar em: https://verificador.iti.gov.br

---

Se este projeto ajudou ou demonstrou suas práticas, ⭐ no GitHub!

---

<div align="center">
<em>Construído para aprendizado, demonstração arquitetural e evolução contínua.</em><br/>
<em>Status CI:</em> ![CI](https://github.com/bife29/ccb-digital-signer/actions/workflows/ci.yml/badge.svg)
</div>
