# Python Development Environment Setup Script
# Source: setting-up-a-python-3-development-environment-with-vs-code.md
# Description: Automated setup script for Python development environment
# > **Frankly** the UV package manager makes this script pointless tbh, this post could use updated

import os
import platform
import subprocess
import sys


def run_command(command, description):
    """
    Run a shell command and handle errors

    Args:
        command (str): Command to execute
        description (str): Description of what the command does
    """
    print(f"🔧 {description}...")
    try:
        result = subprocess.run(
            command, shell=True, check=True, capture_output=True, text=True
        )
        print(f"✅ {description} completed successfully")
        return result.stdout
    except subprocess.CalledProcessError as e:
        print(f"❌ Error: {description} failed")
        print(f"   Command: {command}")
        print(f"   Error: {e.stderr}")
        return None


def check_git_installation():
    """Check if Git is installed"""
    print("\n📋 Checking Git installation...")
    result = run_command("git --version", "Checking Git version")
    if result:
        print(f"   {result.strip()}")
        return True
    else:
        print("⚠️  Git is not installed. Please install Git from https://git-scm.com/")
        return False


def check_python_installation():
    """Check if Python 3 is installed"""
    print("\n📋 Checking Python installation...")
    python_version = sys.version
    print(f"✅ Python version: {python_version}")

    if sys.version_info < (3, 8):
        print("⚠️  Python 3.8 or higher is recommended")
        return False
    return True


def check_vscode_installation():
    """Check if VS Code is installed"""
    print("\n📋 Checking VS Code installation...")

    system = platform.system()
    if system == "Windows":
        command = "code --version"
    elif system == "Darwin":  # macOS
        command = "code --version"
    else:  # Linux
        command = "code --version"

    result = run_command(command, "Checking VS Code version")
    if result:
        print("   VS Code is installed")
        return True
    else:
        print("⚠️  VS Code is not installed or not in PATH")
        print("   Please install from https://code.visualstudio.com/")
        return False


def install_python_extension():
    """Install Python extension for VS Code"""
    print("\n🔌 Installing Python extension for VS Code...")
    result = run_command(
        "code --install-extension ms-python.python", "Installing Python extension"
    )
    if result:
        print("✅ Python extension installed successfully")
    else:
        print("⚠️  Please install the Python extension manually through VS Code")


def create_virtual_environment(project_name):
    """Create a Python virtual environment"""
    print(f"\n🐍 Creating virtual environment for '{project_name}'...")

    # Create project directory
    if not os.path.exists(project_name):
        os.makedirs(project_name)
        print(f"📁 Created project directory: {project_name}")

    # Change to project directory
    os.chdir(project_name)

    # Create virtual environment
    venv_command = f"{sys.executable} -m venv venv"
    result = run_command(venv_command, "Creating virtual environment")

    if result is not None:
        print("✅ Virtual environment created successfully")

        # Provide activation instructions
        system = platform.system()
        if system == "Windows":
            activate_cmd = ".\\venv\\Scripts\\activate"
        else:
            activate_cmd = "source venv/bin/activate"

        print("\n💡 To activate the virtual environment, run:")
        print(f"   {activate_cmd}")

        return True
    else:
        print("❌ Failed to create virtual environment")
        return False


def create_sample_python_file(filename="main.py"):
    """Create a sample Python file"""
    print(f"\n📄 Creating sample Python file: {filename}")

    sample_code = '''#!/usr/bin/env python3
"""
Sample Python application
Created by Python Development Environment Setup Script
"""

def main():
    """Main function"""
    print("Hello from Python!")
    print("Your development environment is ready!")
    
    # Example: Simple calculation
    numbers = [1, 2, 3, 4, 5]
    total = sum(numbers)
    average = total / len(numbers)
    
    print(f"Numbers: {numbers}")
    print(f"Sum: {total}")
    print(f"Average: {average}")

if __name__ == "__main__":
    main()
'''

    try:
        with open(filename, "w") as f:
            f.write(sample_code)
        print(f"✅ Created {filename}")
        return True
    except Exception as e:
        print(f"❌ Error creating {filename}: {e}")
        return False


def create_requirements_file():
    """Create a requirements.txt file with common packages"""
    print("\n📦 Creating requirements.txt file...")

    requirements = """# Common Python packages for development
requests>=2.31.0
numpy>=1.24.0
pandas>=2.0.0
matplotlib>=3.7.0
pytest>=7.4.0
black>=23.0.0
flake8>=6.0.0
python-dotenv>=1.0.0
"""

    try:
        with open("requirements.txt", "w") as f:
            f.write(requirements)
        print("✅ Created requirements.txt")
        print("💡 Install packages with: pip install -r requirements.txt")
        return True
    except Exception as e:
        print(f"❌ Error creating requirements.txt: {e}")
        return False


def create_vscode_settings():
    """Create VS Code workspace settings"""
    print("\n⚙️ Creating VS Code workspace settings...")

    # Create .vscode directory
    if not os.path.exists(".vscode"):
        os.makedirs(".vscode")

    # Settings.json
    settings = """{
    "python.defaultInterpreterPath": "./venv/bin/python",
    "python.terminal.activateEnvironment": true,
    "python.linting.enabled": true,
    "python.linting.pylintEnabled": false,
    "python.linting.flake8Enabled": true,
    "python.formatting.provider": "black",
    "python.formatting.blackArgs": ["--line-length", "88"],
    "editor.formatOnSave": true,
    "editor.codeActionsOnSave": {
        "source.organizeImports": true
    },
    "files.exclude": {
        "**/__pycache__": true,
        "**/*.pyc": true
    }
}"""

    # Launch.json for debugging
    launch = """{
    "version": "0.2.0",
    "configurations": [
        {
            "name": "Python: Current File",
            "type": "python",
            "request": "launch",
            "program": "${file}",
            "console": "integratedTerminal",
            "justMyCode": true
        }
    ]
}"""

    try:
        with open(".vscode/settings.json", "w") as f:
            f.write(settings)

        with open(".vscode/launch.json", "w") as f:
            f.write(launch)

        print("✅ Created VS Code workspace settings")
        return True
    except Exception as e:
        print(f"❌ Error creating VS Code settings: {e}")
        return False


def main():
    """Main setup function"""
    print("🚀 Python Development Environment Setup")
    print("=" * 50)

    # Check prerequisites
    git_ok = check_git_installation()
    python_ok = check_python_installation()
    vscode_ok = check_vscode_installation()

    if not all([git_ok, python_ok]):
        print("\n❌ Please install missing prerequisites before continuing.")
        return

    # Install VS Code Python extension
    if vscode_ok:
        install_python_extension()

    # Get project name
    project_name = input(
        "\n📁 Enter your project name (default: my_python_project): "
    ).strip()
    if not project_name:
        project_name = "my_python_project"

    # Create virtual environment
    if create_virtual_environment(project_name):
        # Create project files
        create_sample_python_file()
        create_requirements_file()
        create_vscode_settings()

        print("\n🎉 Setup Complete!")
        print("=" * 30)
        print(f"📁 Project created in: {os.getcwd()}")
        print("\n📝 Next steps:")
        print("1. Activate your virtual environment")
        print("2. Install packages: pip install -r requirements.txt")
        print("3. Open VS Code: code .")
        print("4. Start coding! 🐍")
    else:
        print("\n❌ Setup failed. Please check the errors above.")


if __name__ == "__main__":
    main()
