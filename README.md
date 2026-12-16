# Expense Tracker CLI

Aplicação de linha de comando em Python para controlar despesas pessoais.
Você registra, atualiza, remove e lista despesas e consulta o total gasto
(geral ou por mês), tudo direto pelo terminal. Os dados ficam salvos em um arquivo CSV.

## Funcionalidades

- Adicionar despesas com descrição, valor e categoria (padrão: `geral`)
- Atualizar uma despesa existente pelo ID
- Excluir despesas (exclusão lógica: o registro fica no arquivo com status `Deactivate`)
- Listar as despesas ativas em formato de tabela
- Resumo do total de despesas e resumo por mês e ano
- Validação dos argumentos (valor numérico, mês `MM` e ano `AA`)
- Armazenamento em CSV, sem banco de dados e sem dependências externas

## Tecnologias

- Python 3.12+
- `argparse` (comandos e argumentos)
- `csv` (armazenamento)
- Nenhuma biblioteca externa

## Estrutura do projeto

```
expense-tracker-cli/
├── app/
│   ├── main.py                       # ponto de entrada: lê o comando e chama o serviço
│   ├── cli/
│   │   └── arguments.py              # comandos e argumentos (argparse)
│   ├── config/
│   │   └── settings.py               # caminho do arquivo de dados
│   ├── models/
│   │   └── expense.py                # validação dos valores informados
│   ├── repositories/
│   │   └── expense_repository.py     # leitura e gravação do CSV
│   └── services/
│       └── expense_service.py        # regras: adicionar, atualizar, listar, resumir
├── data/
│   └── expenses.example.csv          # modelo do arquivo de dados
├── .gitignore
├── LICENSE
└── README.md
```

## Como rodar

1. Clone o repositório:

```bash
git clone https://github.com/ViniciusCampas/expense-tracker-cli.git
cd expense-tracker-cli
```

2. Execute os comandos **a partir da raiz do projeto**:

```bash
python -m app.main <comando> [opções]
```

Não há nada para instalar. O arquivo `data/expenses.csv` é criado automaticamente
na primeira execução.

## Comandos

| Comando | Opções | Descrição |
|---|---|---|
| `add` | `--description` (obrigatório), `--amount` (obrigatório), `--category` | Adiciona uma despesa |
| `update` | `--expenseId` (obrigatório), `--description`, `--amount`, `--category` | Atualiza os campos informados |
| `delete` | `--expenseId` (obrigatório) | Exclui a despesa |
| `list` | — | Lista as despesas ativas |
| `summary` | `--month MM`, `--year AA` | Total geral, ou total de um mês/ano |

Para ver a ajuda de qualquer comando: `python -m app.main add --help`.

### Exemplos

```bash
# Adicionar
python -m app.main add --description "Mercado" --amount 100 --category comida
python -m app.main add --description "Cinema" --amount 50

# Atualizar (só o valor)
python -m app.main update --expenseId 2 --amount 60

# Excluir
python -m app.main delete --expenseId 1

# Listar
python -m app.main list

# Totais
python -m app.main summary
python -m app.main summary --month 12 --year 26
```

Saída do `list`:

```text
#   ID    Data          Descrição                  Categoria          Valor
# | 1   | 16-12-26   | Mercado                   | comida          |   100.00
# | 2   | 16-12-26   | Cinema                    | geral           |    50.00
# | 3   | 16-12-26   | Uber                      | transporte      |    30.00
```

### Formatos aceitos

| Campo | Formato |
|---|---|
| `--amount` | número com ponto decimal (ex.: `49.90`), não pode ser negativo |
| `--month` | dois dígitos, de `01` a `12` |
| `--year` | dois dígitos (ex.: `26`); se omitido, usa o ano atual |
| Data da despesa | `DD-MM-AA`, gravada automaticamente no cadastro |

## Formato do arquivo de dados

O arquivo `data/expenses.csv` tem este cabeçalho:

```csv
expenseId,date,description,amount,category,status
1,16-12-26,Mercado,100.0,comida,Active
```

`status` é `Active` para despesas visíveis e `Deactivate` para as excluídas.
O arquivo `data/expenses.csv` contém seus dados pessoais e **não deve ser enviado ao GitHub**;
use o `data/expenses.example.csv` como modelo.

## Arquitetura

O projeto separa responsabilidades em camadas:

- **CLI** (`cli/`): define os comandos e lê os argumentos
- **Models** (`models/`): valida os valores recebidos
- **Services** (`services/`): regras de negócio, sem saber como os dados são gravados
- **Repositories** (`repositories/`): único lugar que lê e escreve no CSV
- **Config** (`config/`): caminhos e configurações

Trocar o CSV por SQLite, por exemplo, exigiria mexer apenas no repositório.

## Autor

**Vinicius Camparini Siqueira**
[GitHub](https://github.com/ViniciusCampas) · [LinkedIn](https://linkedin.com/in/viniciuscamparini)

## Licença

Veja o arquivo [LICENSE](LICENSE).