
# Documentação da Arquitetura — Agente de Campo VISAT

**Responsável:** Sofia Martins van Drunen
**Papel:** Arquiteta de Software
**Issues relacionadas:** #24, #25 e #26

## 1. Objetivo

Documentar a arquitetura do sistema VISAT, identificar oportunidades de melhoria e facilitar a manutenção e evolução do código.

## 2. Arquitetura atual

O sistema utiliza Python com Django, seguindo o padrão MVT (Model, View e Template).

- Model: responsável pela estrutura e persistência dos dados.
- View: responsável pelo processamento das requisições.
- Template: responsável pela apresentação das informações.
- URLs: responsáveis pelo direcionamento das requisições.
- Banco de dados SQLite: utilizado no ambiente local de desenvolvimento.

## 3. Organização do sistema

- config/: configurações do projeto Django.
- demandas/models.py: modelos de dados.
- demandas/views.py: processamento das requisições.
- demandas/forms.py: formulários.
- demandas/permissions.py: regras de permissão e acesso.
- demandas/urls.py: rotas da aplicação.
- demandas/tests.py: testes automatizados.
- templates/: interfaces do sistema.
- static/: arquivos CSS e JavaScript.

## 4. Análise da arquitetura

Durante a análise, foi identificada uma oportunidade de melhoria na separação de responsabilidades do arquivo views.py, que também concentrava funções relacionadas às permissões de acesso.

Essa organização poderia dificultar a manutenção e a reutilização dessas funções.

## 5. Decisão arquitetural

Foi criado o arquivo permissions.py para centralizar as funções:

- eh_gerente
- demandas_visiveis
- demanda_do_fiscal

As funções foram separadas do arquivo views.py e passaram a ser importadas pelo módulo de permissões.

## 6. Princípios aplicados

- Responsabilidade única (SRP).
- Separação de responsabilidades.
- Modularização do código.
- Reutilização de funções.
- Facilidade de manutenção.

## 7. Validação das alterações

Comandos executados:

- python manage.py check
- python manage.py test

Resultados:

- 86 testes executados.
- 86 testes aprovados.
- Nenhuma falha nos testes.
- Nenhum problema identificado pelo system check.

Foi apresentado um aviso relacionado ao diretório staticfiles, sem impedir a aprovação dos testes.

## 8. Evidência da implementação

Branch: feat/sofia-arquitetura

Commit: 35a62d5

Alterações:

- Criação do módulo permissions.py.
- Refatoração do arquivo views.py.
- Validação por testes automatizados.

## 9. Melhorias concluídas

- Aprimoramento dos testes de sistema da US08.
- Aprimoramento dos testes de sistema da US09.
- Aprimoramento dos testes de sistema da US10.
- Revisão e aprovação das alterações por outro integrante.
- Integração das alterações à branch main.
- Documentação do diagrama arquitetural.

## 10. Conclusão

A refatoração contribui para uma arquitetura mais organizada, com responsabilidades mais bem definidas e maior facilidade de manutenção.

A execução dos 86 testes existentes não apresentou falhas após as alterações.


## Resultados dos testes de sistema

Data da execução: 03/12/2026.

Os testes foram executados localmente utilizando Django,
Playwright e Chromium.

| História | Funcionalidade | Resultado |
|---|---|---|
| US08 | Geração de rascunho do relatório | Aprovado |
| US09 | Revisão do relatório | Aprovado |
| US10 | Assinatura e conclusão da fiscalização | Aprovado |

### Resultados gerais

- Testes automatizados Django: 86 de 86 aprovados.
- Testes de sistema Playwright: 7 de 7 aprovados.
- Nenhuma falha registrada nessas execuções.

### Evidências

Foram registradas capturas de tela e vídeos da execução
das histórias US08, US09 e US10.

As evidências estão disponíveis nas pastas
docs/evidencias e evidencias-entrega05.

A execução dos testes existentes demonstrou que os
cenários avaliados continuam funcionando após a
refatoração das regras de permissão.

## 11. Diagrama arquitetural

O diagrama representa a organização do sistema VISAT,
seguindo o padrão MVT do Django e a separação das
responsabilidades implementada durante a refatoração.

```mermaid
flowchart TD
    A[Usuarios: Fiscal e Gerencia] --> B[Navegador]
    B --> C[URLs - Django]
    C --> D[Views]
    D --> E[Permissions]
    D --> F[Forms]
    D --> G[Models]
    G --> H[(Banco SQLite)]
    D --> I[Templates]
    I --> B
    J[Arquivos estaticos CSS e JS] --> I
```

### Fluxo arquitetural

- O usuario acessa o sistema pelo navegador.
- As URLs direcionam as requisicoes para as views.
- As views processam as solicitacoes.
- O modulo permissions centraliza as regras de acesso.
- Os formularios auxiliam na validacao dos dados.
- Os models realizam a persistencia dos dados.
- Os templates apresentam as informacoes ao usuario.

## 12. Revisao e integracao

As alteracoes foram revisadas e aprovadas por Caua,
sendo integradas a branch main por meio do Pull Request #30.

Os testes de sistema das historias US08, US09 e US10
foram aprimorados e executados com sucesso.

As verificacoes automatizadas do GitHub Actions
tambem foram aprovadas.

