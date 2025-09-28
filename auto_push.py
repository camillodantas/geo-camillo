#!/usr/bin/env python3
import os
import subprocess
from pathlib import Path

def auto_push():
    base_path = Path(".")
    readme_path = base_path / "README.md"

    # Cria README se não existir
    if not readme_path.exists():
        readme_path.write_text("# GEO Automation System\nGerado automaticamente por Camillo Dantas.\n", encoding='utf-8')

    # Executa os comandos Git
    commands = [
        "git add .",
        'git commit -m "Initial commit with README"',
        "git push -u origin main"
    ]

    for cmd in commands:
        print(f"➡️ Executando: {cmd}")
        result = subprocess.run(cmd, shell=True, capture_output=True, text=True)
        if result.returncode != 0:
            print(f"❌ Erro: {result.stderr}")
            return
        else:
            print(f"✅ Sucesso: {result.stdout.strip()}")

    print("🎉 Push concluído com sucesso!")

if __name__ == "__main__":
    auto_push()