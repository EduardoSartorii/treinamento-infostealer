import os
import argparse
import time
from tqdm import tqdm  # barra de progresso

# Logo ASCII descolado
ASCII_LOGO = r"""
   ___                             
  / _ \  ___  ___  ___  __ _  ___  
 / /_)/ / _ \/ __|/ __|/ _` |/ _ \ 
/ ___/ |  __/\__ \\__ \ (_| | (_) |
\/      \___||___/|___/\__, |\___/ 
                        |___/      

      🔎 Keyword File Scanner
"""

# Extensões de arquivos consideradas como texto
TEXT_EXTENSIONS = {
    ".txt",
    ".csv",
    ".json",
    ".log",
    ".md",
    ".xml",
    ".yaml",
    ".yml",
    ".ini",
    ".conf",
}

# Configuração do argparse
parser = argparse.ArgumentParser(
    description="Busca por uma palavra-chave em arquivos de texto."
)
parser.add_argument(
    "--keyword", required=True, help="Palavra-chave para buscar nos arquivos"
)
parser.add_argument(
    "-d",
    "--dir",
    default=os.getcwd(),
    help="Diretório base para iniciar a busca (padrão: diretório atual)",
)
args = parser.parse_args()

keyword = args.keyword.lower()
base_dir = os.path.abspath(args.dir)

# Print logo
print(ASCII_LOGO)
print(f"📂 Diretório: {base_dir}")
print(f"🔑 Palavra-chave: '{keyword}'\n")

# Indexar arquivos antes de iniciar (para progresso e ETA)
files_to_search = []
total_size = 0
for root, _, files in os.walk(base_dir):
    for file in files:
        file_path = os.path.join(root, file)
        _, ext = os.path.splitext(file)
        if ext.lower() in TEXT_EXTENSIONS:
            try:
                size = os.path.getsize(file_path)
                files_to_search.append((file_path, size))
                total_size += size
            except Exception:
                continue

print(
    f"📊 {len(files_to_search)} arquivos de texto encontrados ({total_size/1024/1024:.2f} MB)\n"
)

start_time = time.time()
matches = []
processed_size = 0

# Barra de progresso com tqdm
with tqdm(total=total_size, unit="B", unit_scale=True, desc="🔍 Processando") as pbar:
    for file_path, fsize in files_to_search:
        rel_path = os.path.relpath(file_path, base_dir)
        try:
            with open(file_path, "r", encoding="utf-8", errors="ignore") as f:
                for lineno, line in enumerate(f, start=1):
                    if keyword in line.lower():
                        matches.append((rel_path, lineno, line.strip()))

                    # Atualiza progresso
                    processed_size += len(line.encode("utf-8", errors="ignore"))
                    pbar.update(len(line.encode("utf-8", errors="ignore")))

        except Exception as e:
            matches.append((rel_path, "ERRO", f"Não foi possível ler arquivo: {e}"))
            processed_size += fsize
            pbar.update(fsize)

elapsed = time.time() - start_time

# Resumo
print("\n" + "=" * 60)
print(f"✅ Busca finalizada em {elapsed:.2f} segundos.")
print(f"📌 Total de matches encontrados: {len(matches)}")
print("=" * 60 + "\n")

# Exibe todos os resultados no final
if matches:
    for rel_path, lineno, content in matches:
        if lineno == "ERRO":
            print(f"\033[91m[ERRO]\033[0m {rel_path}: {content}")
        else:
            print(f"\033[92m[MATCH]\033[0m {rel_path} (linha {lineno}): {content}")
else:
    print("Nenhum resultado encontrado.")
