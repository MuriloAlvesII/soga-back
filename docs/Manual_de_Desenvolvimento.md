# Fluxo de Branches e Pull Requests — SOGA

## 1. Objetivo

Este documento define uma forma simples de organizar o desenvolvimento do SOGA usando **branches**, **features** e **Pull Requests (PRs)**.

O objetivo é evitar alterações diretas na `main`, organizar o trabalho de cada integrante e garantir que as mudanças sejam revisadas antes de serem integradas.

## 2. Branches principais

### `main`
É a branch da versão **estável** do projeto.

- Deve conter apenas código considerado pronto.
- Não deve receber alterações diretamente dos integrantes.
- Alterações chegam à `main` depois de serem desenvolvidas, testadas e aprovadas.

### `develop`
É a branch principal de **desenvolvimento da equipe**.

- Todos os integrantes podem contribuir para ela.
- As alterações devem chegar por meio de Pull Requests.
- Serve como base para integrar as funcionalidades desenvolvidas pela equipe.

## 3. Features

Uma **feature** é uma branch criada para desenvolver uma tarefa ou funcionalidade específica.

Cada item específico que um integrante for trabalhar deve possuir sua própria feature.

### Exemplos

```text
feature/database
feature/api
feature/login
feature/documentos
feature/permissoes
feature/frontend
```

A ideia é evitar que várias funcionalidades diferentes sejam desenvolvidas na mesma branch.

## 4. Como criar uma feature

Sempre comece pela `develop` atualizada:

```bash
git switch develop
git pull origin develop
```

Depois crie a feature:

```bash
git switch -c feature/nome-da-funcionalidade
```

Exemplo:

```bash
git switch -c feature/documentos
```

A partir desse momento, o trabalho relacionado à funcionalidade deve ser feito nessa branch.

## 5. Enviando o trabalho para o GitHub

Depois de realizar as alterações:

```bash
git add .
git commit -m "feat: adiciona cadastro de documentos"
```

Depois envie a feature para o repositório remoto:

```bash
git push -u origin feature/documentos
```

A branch ficará disponível no GitHub para ser revisada.

## 6. Pull Request (PR)

O **Pull Request** é uma solicitação para integrar as alterações de uma feature em outra branch.

No nosso fluxo:

```text
feature/documentos
        │
        │ Pull Request
        ▼
     develop
```

O integrante que desenvolveu a funcionalidade deve abrir um Pull Request e solicitar a revisão.

## 7. Responsabilidade do Líder

O **líder do projeto será responsável por revisar e aprovar ou rejeitar os Pull Requests**.

O líder deve verificar:

- Se a funcionalidade está de acordo com o solicitado;
- Se o código está organizado;
- Se não há alterações desnecessárias;
- Se a funcionalidade não quebra outras partes do projeto;
- Se os testes necessários foram realizados;
- Se a feature pode ser integrada à `develop`.

### Fluxo de aprovação

```text
Integrante desenvolve
        │
        ▼
   Cria a feature
        │
        ▼
  Faz os commits
        │
        ▼
Abre Pull Request
        │
        ▼
Líder revisa
        │
   ┌────┴────┐
   │         │
Aprovado   Rejeitado
   │         │
   ▼         ▼
Merge       Corrigir
   │         │
   │         └──► Nova revisão
   ▼
develop
```

## 8. Quando o Pull Request for rejeitado

Se o líder encontrar algum problema, o Pull Request não será aprovado naquele momento.

O integrante deverá fazer as correções na **mesma feature**, criar os novos commits e enviar novamente:

```text
feature/documentos
        │
        ├── correção
        ├── novo commit
        └── push
             │
             ▼
       Nova revisão
```

Não é necessário criar outra feature apenas porque o PR foi rejeitado.

## 9. Regra principal da equipe

Cada funcionalidade ou tarefa específica deve possuir sua própria feature.

Exemplo:

```text
develop
│
├── feature/database
├── feature/api
├── feature/login
├── feature/documentos
├── feature/permissoes
└── feature/frontend
```

Isso facilita a organização e permite identificar onde cada alteração foi desenvolvida.

## 10. Fluxo completo

```text
1. Atualizar develop
        │
        ▼
2. Criar feature
        │
        ▼
3. Desenvolver a funcionalidade
        │
        ▼
4. Fazer commits
        │
        ▼
5. Enviar feature para o GitHub
        │
        ▼
6. Abrir Pull Request
        │
        ▼
7. Líder revisa
        │
   ┌────┴────┐
   │         │
Aprova    Solicita correção
   │         │
   ▼         ▼
 Merge     Corrigir
   │         │
   ▼         └──► Revisão
develop
   │
   ▼
Testes
   │
   ▼
main
```

## 11. Comandos principais

### Criar uma feature

```bash
git switch develop
git pull origin develop
git switch -c feature/nome
```

### Salvar alterações

```bash
git add .
git commit -m "feat: descrição da alteração"
```

### Enviar a feature

```bash
git push -u origin feature/nome
```

### Atualizar a feature com a develop

```bash
git switch develop
git pull origin develop
git switch feature/nome
git merge develop
```

## 12. Resumo

| Item | Função |
|---|---|
| `main` | Versão estável |
| `develop` | Desenvolvimento integrado da equipe |
| `feature/*` | Desenvolvimento de uma tarefa específica |
| Pull Request | Solicitação para integrar uma feature |
| Líder | Responsável por revisar e aprovar/rejeitar PRs |
| Integrante | Desenvolve na própria feature e abre o PR |
| Merge | Integra a feature na `develop` |

### Regra de ouro

> **Não desenvolva diretamente na `main` ou na `develop`. Crie uma feature para a tarefa que você está realizando, desenvolva nela e abra um Pull Request para revisão. O líder é responsável pela aprovação ou rejeição do PR.**
