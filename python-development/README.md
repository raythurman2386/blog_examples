# Python Development Scripts

This directory contains scripts for Python environment setup, development tools, and configuration management extracted from blog posts.

## Scripts

### 🐍 `setup_python_env.py`
**Source:** `setting-up-a-python-3-development-environment-with-vs-code.md`

Comprehensive automated setup script for Python development environment with VS Code integration.

**Features:**
- Cross-platform compatibility (Windows, macOS, Linux)
- Prerequisite checking (Git, Python, VS Code)
- Virtual environment creation and management
- VS Code extension installation
- Project structure generation
- Development tool configuration

**Usage:**
```bash
python setup_python_env.py
```

**What it creates:**
- Project directory with virtual environment
- Sample Python files with best practices
- VS Code workspace configuration
- Requirements.txt with common packages
- Launch configurations for debugging

## Development Environment Components

### Prerequisites Verification

**Git Installation:**
- Version checking
- Installation guidance
- Configuration validation

**Python Version:**
- Python 3.8+ requirement verification
- Version compatibility checking
- Virtual environment capability testing

**VS Code Integration:**
- Installation detection
- Extension management
- Workspace configuration

### Virtual Environment Management

**Environment Creation:**
```bash
python -m venv venv
```

**Activation Commands:**
- Windows: `.\venv\Scripts\activate`
- macOS/Linux: `source venv/bin/activate`

**Package Management:**
```bash
pip install -r requirements.txt
```

### VS Code Configuration

**Settings.json:**
```json
{
    "python.defaultInterpreterPath": "./venv/bin/python",
    "python.terminal.activateEnvironment": true,
    "python.linting.enabled": true,
    "python.formatting.provider": "black"
}
```

**Launch.json:**
```json
{
    "name": "Python: Current File",
    "type": "python",
    "request": "launch",
    "program": "${file}",
    "console": "integratedTerminal"
}
```

## Best Practices Implemented

### Code Quality Tools

**Black Formatter:**
- Automatic code formatting
- PEP 8 compliance
- Consistent style enforcement

**Flake8 Linter:**
- Syntax error detection
- Style guide enforcement
- Code complexity analysis

**Pytest Framework:**
- Unit testing capabilities
- Test discovery automation
- Coverage reporting

### Project Structure

```
my_python_project/
├── venv/                 # Virtual environment
├── .vscode/             # VS Code settings
│   ├── settings.json
│   └── launch.json
├── main.py              # Sample application
├── requirements.txt     # Dependencies
└── README.md           # Project documentation
```

### Dependencies Management

**Common Development Packages:**
```txt
requests>=2.31.0     # HTTP library
numpy>=1.24.0        # Numerical computing
pandas>=2.0.0        # Data analysis
matplotlib>=3.7.0    # Plotting library
pytest>=7.4.0        # Testing framework
black>=23.0.0        # Code formatter
flake8>=6.0.0        # Linting tool
python-dotenv>=1.0.0 # Environment variables
```

## Environment Setup Features

### Cross-Platform Support

**Windows Specifics:**
- PowerShell command compatibility
- Windows path handling
- VS Code Windows integration

**macOS/Linux Support:**
- Bash shell commands
- Unix path conventions
- Package manager integration

### Error Handling

**Graceful Failures:**
- Missing prerequisite detection
- Installation failure recovery
- User guidance provision

**Validation Checks:**
- Command availability verification
- Service status monitoring
- Configuration correctness

## Advanced Configuration

### Development Tools Integration

**Git Configuration:**
```bash
git config --global user.name "Your Name"
git config --global user.email "your.email@example.com"
```

**Pre-commit Hooks:**
```yaml
repos:
  - repo: https://github.com/psf/black
    rev: stable
    hooks:
      - id: black
  - repo: https://github.com/pycqa/flake8
    rev: stable
    hooks:
      - id: flake8
```

### Performance Optimization

**Memory Management:**
- Virtual environment isolation
- Dependency version pinning
- Resource usage monitoring

**Development Speed:**
- Hot reloading configuration
- Debugging setup optimization
- Test execution acceleration

## Troubleshooting Guide

### Common Issues

**Virtual Environment Problems:**
- Path resolution issues
- Activation script failures
- Package installation errors

**VS Code Integration:**
- Extension loading failures
- Python interpreter detection
- Debugging configuration errors

**Permission Issues:**
- Script execution policies
- File system permissions
- Package installation rights

### Resolution Strategies

**Environment Conflicts:**
```bash
# Clean installation
rm -rf venv
python -m venv venv
pip install --upgrade pip
pip install -r requirements.txt
```

**VS Code Reset:**
```bash
# Reset VS Code settings
rm -rf .vscode
# Re-run setup script
python setup_python_env.py
```

## Extension Capabilities

### Custom Project Templates

**Web Development:**
- Flask/Django project structure
- API development templates
- Frontend integration setup

**Data Science:**
- Jupyter notebook integration
- Scientific computing libraries
- Visualization tool setup

**Machine Learning:**
- TensorFlow/PyTorch setup
- Model development structure
- Training pipeline templates

### Configuration Profiles

**Development Profile:**
- Debug configurations
- Testing frameworks
- Development dependencies

**Production Profile:**
- Optimized settings
- Production dependencies
- Deployment configurations

## Automation Features

### Batch Operations

**Multi-project Setup:**
- Template application
- Bulk configuration
- Standardized structure

**Update Management:**
- Dependency updates
- Configuration synchronization
- Tool version management

### Integration Hooks

**Git Integration:**
- Repository initialization
- Initial commit creation
- Branch strategy setup

**CI/CD Preparation:**
- GitHub Actions templates
- Testing configuration
- Deployment scripts

## Dependencies

**Core Requirements:**
```bash
# System dependencies
python >= 3.8
git >= 2.0
curl or wget

# Optional enhancements
docker
poetry
pipenv
```

**VS Code Extensions:**
- Python (ms-python.python)
- GitLens (eamodio.gitlens)
- Auto DocString (njpwerner.autodocstring)
- Python Test Explorer (littlefoxteam.vscode-python-test-adapter)

## Related Resources

- [Python.org Downloads](https://www.python.org/downloads/)
- [VS Code Python Tutorial](https://code.visualstudio.com/docs/python/python-tutorial)
- [Virtual Environments Guide](https://docs.python.org/3/tutorial/venv.html)
- [PEP 8 Style Guide](https://pep8.org/)
