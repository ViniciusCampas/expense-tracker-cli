from pathlib import Path

# Diretório principal do projeto
BASE_DIR = Path(__file__).resolve().parents[2]

# Diretório de armazenamento
DATA_DIR = BASE_DIR / 'data'
DATA_DIR.mkdir(parents=True, exist_ok=True)

# Arquivo CSV
FILEPATH = DATA_DIR / 'expenses.csv'
