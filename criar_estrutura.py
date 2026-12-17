
from pathlib import Path

# ============================================================
# CRIACAO DA ESTRUTURA - AGENTE UBER MISSOES
# ============================================================

RAIZ = Path(
    "/home/shaos/projetos/python/agente_uber_missoes"
)

# Diretorios do projeto
DIRETORIOS = [
    "app",
    "app/parser",
    "app/banco",
    "app/validacao",
    "dados",
    "logs",
    "testes",
]

# Arquivos iniciais
ARQUIVOS = [
    "app/__init__.py",
    "app/parser/__init__.py",
    "app/parser/missao.py",
    "app/parser/atividade.py",
    "app/banco/__init__.py",
    "app/banco/gravar_atividades.py",
    "app/validacao/__init__.py",
    "app/validacao/validar_atividades.py",
    "testes/__init__.py",
    "README.md",
]

# ============================================================
# EXECUCAO
# ============================================================

print("\nCRIANDO ESTRUTURA DO PROJETO")
print("=" * 55)

if not RAIZ.is_dir():
    raise SystemExit(f"Diretorio principal nao encontrado: {RAIZ}")

for diretorio in DIRETORIOS:
    caminho = RAIZ / diretorio
    caminho.mkdir(parents=True, exist_ok=True)
    print(f"[DIR]  {diretorio}")

for arquivo in ARQUIVOS:
    caminho = RAIZ / arquivo

    if caminho.exists():
        print(f"[EXISTE] {arquivo}")
        continue

    caminho.parent.mkdir(parents=True, exist_ok=True)
    caminho.touch()
    print(f"[FILE] {arquivo}")

print("=" * 55)
print("ESTRUTURA CONCLUIDA!")
print(f"Projeto: {RAIZ}")
