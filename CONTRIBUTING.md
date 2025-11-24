# Contribuindo para CCB Digital Signer API

Obrigado pelo interesse em contribuir! Este projeto demonstra boas práticas de arquitetura limpa e segurança na assinatura de CCBs.

## Como começar
1. Faça fork do repositório.
2. Crie branch com recurso/correção: `git checkout -b feat/nome-recurso`.
3. Instale dependências: `pip install -r requirements.txt`.
4. Rode lint e testes: `ruff check .` e `pytest -q`.
5. Commit seguindo padrão convencional: `feat: adiciona fluxo X`.
6. Abra Pull Request descrevendo motivação, abordagem e testes.

## Padrões de código
- Seguir PEP8; ruff auxilia na verificação.
- Evitar comentários redundantes; focar em nomes claros.
- Manter domínio independente de infraestrutura.
- Evitar acoplamento entre módulos de camada diferente.

## Estrutura de commit
Utilize prefixos conforme [Conventional Commits](https://www.conventionalcommits.org/):
- `feat:` nova funcionalidade
- `fix:` correção de bug
- `docs:` documentação
- `test:` testes
- `refactor:` refatoração sem mudança de comportamento
- `chore:` tarefas auxiliares (build, deps)
- `perf:` melhorias de desempenho

## Testes
- Incluir teste unitário para novas regras de domínio.
- Para integração AWS usar mocks (`moto`) sempre que possível.
- Evitar depender de recursos externos reais em CI.

## Segurança
- Nunca incluir chaves reais ou segredos em PR.
- Validar entradas externas.
- Usar logger estruturado para trilha de auditoria.

## Pull Request Checklist
- [ ] Código compila
- [ ] Lint sem erros (`ruff check .`)
- [ ] Testes passam (`pytest`)
- [ ] Documentação atualizada (README ou doc específico)
- [ ] Não incluiu segredos ou credenciais

## Discussões e Ideias
Abra uma issue com tag `enhancement` descrevendo contexto, problema e proposta antes de iniciar grandes mudanças.

## Licença
Ao contribuir você concorda que sua contribuição será licenciada sob MIT.
