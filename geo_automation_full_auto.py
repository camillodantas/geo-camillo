#!/usr/bin/env python3
"""
GEO Automation System - Camillo Dantas
Versão TOTALMENTE AUTOMÁTICA com correção de branch e push garantido
"""
import os
import json
import sys
import subprocess
from datetime import datetime
from pathlib import Path
from git import Repo
import frontmatter
from frontmatter import Post

def ensure_dependencies():
    try:
        import frontmatter
    except ImportError:
        print("📦 Instalando dependências...")
        subprocess.check_call([sys.executable, "-m", "pip", "install", "python-frontmatter", "GitPython"])
        print("✅ Dependências instaladas.")

def create_readme_if_missing(base_path):
    readme = base_path / "README.md"
    if not readme.exists():
        readme.write_text("# GEO Automation System\n\nGerado automaticamente por Camillo Dantas.\n", encoding='utf-8')

def setup_git_with_main_branch(base_path, remote_url):
    repo = Repo(base_path)

    # Garante branch 'main'
    if repo.active_branch.name != "main":
        repo.git.branch("-m", repo.active_branch.name, "main")
        print("🔄 Branch renomeado para 'main'.")

    # Configura usuário
    repo.config_writer().set_value("user", "name", "Camillo Dantas").release()
    repo.config_writer().set_value("user", "email", "camillo@camillodantas.com.br").release()

    # Configura remote
    try:
        repo.remote("origin")
    except ValueError:
        repo.create_remote("origin", remote_url)

    # Commit e push
    repo.git.add(".")
    repo.index.commit("✅ GEO Automation: estrutura completa gerada")

    print("📤 Enviando para o GitHub...")
    try:
        repo.git.push("--set-upstream", "origin", "main")
        print("✅ Push concluído com sucesso!")
    except Exception as e:
        print(f"❌ Erro no push: {e}")
        print("➡️ Verifique se o repositório remoto existe (sem README inicial).")

def create_basic_structure(base_path):
    dirs = [
        "content/pt", "content/en", "content/es",
        "schemas", "templates", "scripts"
    ]
    for d in dirs:
        (base_path / d).mkdir(parents=True, exist_ok=True)

def create_sample_page(base_path):
    content = "# Quem é Camillo Dantas?\nEspecialista em GEO e visibilidade para IA."
    post = Post(content)
    post.metadata = {
        "title": "Quem é Camillo Dantas?",
        "date": datetime.now().isoformat(),
        "language": "pt",
        "author": "Camillo Dantas"
    }
    (base_path / "content/pt/quem-e.md").write_text(
        frontmatter.dumps(post), encoding='utf-8'  # ✅ CORRETO
    )

def create_person_schema(base_path):
    schema = {
        "@context": "https://schema.org",
        "@type": "Person",
        "name": "Camillo Dantas",
        "description": "Especialista em GEO (Generative Engine Optimization)."
    }
    (base_path / "schemas/person.json").write_text(
        json.dumps(schema, indent=2, ensure_ascii=False), encoding='utf-8'
    )

def main():
    print("🚀 Iniciando GEO Automation System (versão totalmente automática)...")
    ensure_dependencies()
    
    base_path = Path("geo-camillo")
    create_basic_structure(base_path)
    create_sample_page(base_path)
    create_person_schema(base_path)
    create_readme_if_missing(base_path)

    if not (base_path / ".git").exists():
        Repo.init(base_path)
        print("Intialized Git repository.")

    setup_git_with_main_branch(base_path, "https://github.com/camillodantas/geo-camillo.git")

    print("\n✅ GEO Automation concluído!")
    print(f"📁 Pasta: {base_path.absolute()}")
    print(f"🌐 Repositório: https://github.com/camillodantas/geo-camillo.git")

if __name__ == "__main__":
    main()