#!/usr/bin/env python3
"""
Quick start script for Hotel Finder API.
This script will set up everything and start the server.
"""
import subprocess
import sys
import os
from pathlib import Path


def print_step(message):
    """Print a step message."""
    print(f"\n{'='*60}")
    print(f"  {message}")
    print(f"{'='*60}\n")


def run_command(command, description):
    """Run a shell command and handle errors."""
    print(f"🔄 {description}...")
    try:
        result = subprocess.run(
            command,
            shell=True,
            check=True,
            capture_output=True,
            text=True
        )
        print(f"✅ {description} - OK")
        return True
    except subprocess.CalledProcessError as e:
        print(f"❌ Erro em: {description}")
        print(f"Erro: {e.stderr}")
        return False


def main():
    """Main setup and run function."""
    print("\n" + "="*60)
    print("  🏨 HOTEL FINDER API - QUICK START")
    print("="*60)
    
    # Check Python version
    print_step("Verificando Python")
    python_version = sys.version_info
    if python_version.major < 3 or (python_version.major == 3 and python_version.minor < 10):
        print("❌ Python 3.10 ou superior é necessário!")
        print(f"   Versão atual: {sys.version}")
        sys.exit(1)
    print(f"✅ Python {python_version.major}.{python_version.minor}.{python_version.micro}")
    
    # Check if venv exists
    print_step("Verificando Ambiente Virtual")
    venv_path = Path("venv")
    if not venv_path.exists():
        print("📦 Criando ambiente virtual...")
        if not run_command(f"{sys.executable} -m venv venv", "Criar venv"):
            sys.exit(1)
    else:
        print("✅ Ambiente virtual já existe")
    
    # Determine activation command
    if sys.platform == "win32":
        activate_cmd = "venv\\Scripts\\activate"
        pip_cmd = "venv\\Scripts\\pip"
        python_cmd = "venv\\Scripts\\python"
    else:
        activate_cmd = "source venv/bin/activate"
        pip_cmd = "venv/bin/pip"
        python_cmd = "venv/bin/python"
    
    # Install dependencies
    print_step("Instalando Dependências")
    if not run_command(
        f"{pip_cmd} install -r requirements.txt",
        "Instalar dependências"
    ):
        print("⚠️  Tentando atualizar pip...")
        run_command(f"{pip_cmd} install --upgrade pip", "Atualizar pip")
        if not run_command(
            f"{pip_cmd} install -r requirements.txt",
            "Instalar dependências (2ª tentativa)"
        ):
            sys.exit(1)
    
    # Create dataset
    print_step("Criando Dataset")
    dataset_path = Path("dataset/hoteis.xlsx")
    if not dataset_path.exists():
        print("📊 Criando dataset de exemplo...")
        if not run_command(f"{python_cmd} create_dataset.py", "Criar dataset"):
            sys.exit(1)
    else:
        print("✅ Dataset já existe")
    
    # Create .env if not exists
    print_step("Configurando Ambiente")
    env_path = Path(".env")
    if not env_path.exists():
        print("📝 Criando arquivo .env...")
        env_example = Path(".env.example")
        if env_example.exists():
            import shutil
            shutil.copy(".env.example", ".env")
            print("✅ Arquivo .env criado")
        else:
            print("⚠️  .env.example não encontrado, criando .env básico...")
            with open(".env", "w") as f:
                f.write("API_V1_STR=/api/v1\n")
                f.write("PROJECT_NAME=Hotel Finder API\n")
                f.write("PORT=8000\n")
    else:
        print("✅ Arquivo .env já existe")
    
    # Success message
    print("\n" + "="*60)
    print("  ✅ SETUP COMPLETO!")
    print("="*60)
    print("\n📚 Documentação disponível em:")
    print("   • Swagger UI: http://localhost:8000/docs")
    print("   • ReDoc: http://localhost:8000/redoc")
    print("\n🚀 Iniciando servidor...\n")
    
    # Start server
    try:
        if sys.platform == "win32":
            subprocess.run(
                f"{python_cmd} -m uvicorn app.main:app --reload --host 0.0.0.0 --port 8000",
                shell=True
            )
        else:
            subprocess.run(
                f"{python_cmd} -m uvicorn app.main:app --reload --host 0.0.0.0 --port 8000",
                shell=True
            )
    except KeyboardInterrupt:
        print("\n\n👋 Servidor encerrado. Até logo!")


if __name__ == "__main__":
    main()
