# Raspberry Pi Offline LLM Setup Script
# Source: setting-up-a-raspberry-pi-5-to-use-an-offline-llm-in-survival-situations.md
# Description: Automated setup script for running LLMs on Raspberry Pi

#!/bin/bash

set -e  # Exit on any error

# Colors for output
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
NC='\033[0m' # No Color

# Logging function
log() {
    echo -e "${BLUE}[$(date +'%Y-%m-%d %H:%M:%S')]${NC} $1"
}

error() {
    echo -e "${RED}[ERROR]${NC} $1" >&2
}

success() {
    echo -e "${GREEN}[SUCCESS]${NC} $1"
}

warning() {
    echo -e "${YELLOW}[WARNING]${NC} $1"
}

# Check if running on Raspberry Pi
check_raspberry_pi() {
    log "Checking if running on Raspberry Pi..."
    
    if grep -q "Raspberry Pi" /proc/cpuinfo; then
        success "Detected Raspberry Pi"
        
        # Get Pi model info
        model=$(grep "Model" /proc/cpuinfo | cut -d: -f2 | xargs)
        log "Model: $model"
        
        # Check memory
        memory=$(free -h | grep "Mem:" | awk '{print $2}')
        log "Available Memory: $memory"
        
        # Recommend Pi 5 with 8GB for best performance
        if echo "$model" | grep -q "Raspberry Pi 5" && echo "$memory" | grep -q "8"; then
            success "Excellent! Pi 5 with 8GB RAM detected - optimal for LLM performance"
        else
            warning "For best performance, Raspberry Pi 5 with 8GB RAM is recommended"
        fi
    else
        warning "Not running on Raspberry Pi - script may work but performance not guaranteed"
    fi
}

# Update system packages
update_system() {
    log "Updating system packages..."
    
    sudo apt update
    sudo apt upgrade -y
    
    # Install essential packages
    sudo apt install -y curl wget git htop vim
    
    success "System updated successfully"
}

# Install Ollama
install_ollama() {
    log "Installing Ollama..."
    
    # Check if Ollama is already installed
    if command -v ollama &> /dev/null; then
        warning "Ollama is already installed"
        ollama --version
        return 0
    fi
    
    # Download and install Ollama
    curl -fsSL https://ollama.ai/install.sh | sh
    
    # Verify installation
    if command -v ollama &> /dev/null; then
        success "Ollama installed successfully"
        ollama --version
    else
        error "Ollama installation failed"
        exit 1
    fi
}

# Configure Ollama service
configure_ollama() {
    log "Configuring Ollama service..."
    
    # Enable and start Ollama service
    sudo systemctl enable ollama
    sudo systemctl start ollama
    
    # Check service status
    if sudo systemctl is-active --quiet ollama; then
        success "Ollama service is running"
    else
        warning "Ollama service is not running, attempting to restart..."
        sudo systemctl restart ollama
        sleep 5
        
        if sudo systemctl is-active --quiet ollama; then
            success "Ollama service restarted successfully"
        else
            error "Failed to start Ollama service"
            sudo systemctl status ollama
        fi
    fi
}

# Download and setup LLM models
setup_models() {
    log "Setting up LLM models..."
    
    # List of recommended models for Raspberry Pi
    declare -a models=("phi3" "gemma:2b" "mistral:7b")
    
    echo "Available models for Raspberry Pi:"
    echo "1. Phi-3 (3.8B) - Recommended for Pi 5"
    echo "2. Gemma 2B - Lighter option"
    echo "3. Mistral 7B - Requires 8GB RAM"
    echo "4. Skip model download"
    
    read -p "Select model to download (1-4): " choice
    
    case $choice in
        1)
            selected_model="phi3"
            ;;
        2)
            selected_model="gemma:2b"
            ;;
        3)
            selected_model="mistral:7b"
            ;;
        4)
            log "Skipping model download"
            return 0
            ;;
        *)
            warning "Invalid choice, defaulting to Phi-3"
            selected_model="phi3"
            ;;
    esac
    
    log "Downloading model: $selected_model"
    log "This may take several minutes depending on your internet connection..."
    
    # Download the selected model
    if ollama pull "$selected_model"; then
        success "Model $selected_model downloaded successfully"
        
        # Test the model
        log "Testing model..."
        echo "Hello, how are you?" | ollama run "$selected_model" --verbose
        
    else
        error "Failed to download model $selected_model"
        exit 1
    fi
}

# Optimize system for LLM performance
optimize_system() {
    log "Optimizing system for LLM performance..."
    
    # Increase swap size for better memory management
    if [ ! -f /swapfile ] || [ $(stat -c%s /swapfile) -lt 2147483648 ]; then
        log "Setting up 2GB swap file..."
        sudo dphys-swapfile swapoff
        sudo sed -i 's/CONF_SWAPSIZE=.*/CONF_SWAPSIZE=2048/' /etc/dphys-swapfile
        sudo dphys-swapfile setup
        sudo dphys-swapfile swapon
        success "Swap file configured"
    fi
    
    # GPU memory split (if applicable)
    log "Optimizing GPU memory split..."
    if grep -q "gpu_mem" /boot/config.txt; then
        sudo sed -i 's/gpu_mem=.*/gpu_mem=16/' /boot/config.txt
    else
        echo "gpu_mem=16" | sudo tee -a /boot/config.txt
    fi
    
    # CPU governor for performance
    log "Setting CPU governor to performance mode..."
    echo 'performance' | sudo tee /sys/devices/system/cpu/cpu*/cpufreq/scaling_governor
    
    success "System optimizations applied"
}

# Create helper scripts
create_helper_scripts() {
    log "Creating helper scripts..."
    
    # Create Ollama management script
    cat > ~/ollama-manager.sh << 'EOF'
#!/bin/bash

# Ollama Management Script

case "$1" in
    start)
        echo "Starting Ollama service..."
        sudo systemctl start ollama
        ;;
    stop)
        echo "Stopping Ollama service..."
        sudo systemctl stop ollama
        ;;
    restart)
        echo "Restarting Ollama service..."
        sudo systemctl restart ollama
        ;;
    status)
        sudo systemctl status ollama
        ;;
    models)
        echo "Available models:"
        ollama list
        ;;
    chat)
        if [ -z "$2" ]; then
            echo "Usage: $0 chat <model_name>"
            echo "Available models:"
            ollama list
            exit 1
        fi
        echo "Starting chat with $2..."
        ollama run "$2"
        ;;
    *)
        echo "Usage: $0 {start|stop|restart|status|models|chat <model>}"
        exit 1
        ;;
esac
EOF
    
    chmod +x ~/ollama-manager.sh
    success "Created ollama-manager.sh helper script"
    
    # Create system monitor script
    cat > ~/pi-monitor.sh << 'EOF'
#!/bin/bash

# Raspberry Pi System Monitor for LLM Performance

echo "🔍 Raspberry Pi System Monitor"
echo "============================="

# CPU Information
echo "🖥️  CPU Usage:"
top -bn1 | grep "Cpu(s)" | awk '{print "    " $2 " user, " $4 " system, " $8 " idle"}'

# Memory Usage
echo "🧠 Memory Usage:"
free -h | grep -E "Mem|Swap" | awk '{print "    " $1 " " $3 "/" $2 " (" $3/$2*100 "%)"}'

# Temperature
echo "🌡️  Temperature:"
temp=$(vcgencmd measure_temp | sed 's/temp=//')
echo "    CPU: $temp"

# Disk Usage
echo "💾 Disk Usage:"
df -h / | tail -n 1 | awk '{print "    Root: " $3 "/" $2 " (" $5 " used)"}'

# Ollama Status
echo "🤖 Ollama Status:"
if systemctl is-active --quiet ollama; then
    echo "    Service: Running ✅"
    echo "    Models:"
    ollama list | tail -n +2 | awk '{print "      - " $1}'
else
    echo "    Service: Stopped ❌"
fi

# Network Status
echo "🌐 Network:"
if ping -c 1 google.com &> /dev/null; then
    echo "    Internet: Connected ✅"
else
    echo "    Internet: Disconnected ❌"
fi
EOF
    
    chmod +x ~/pi-monitor.sh
    success "Created pi-monitor.sh system monitor script"
}

# Setup completion message
setup_complete() {
    echo ""
    success "🎉 Raspberry Pi LLM Setup Complete!"
    echo "========================================="
    echo ""
    echo "📋 What's been installed:"
    echo "   ✅ System updates"
    echo "   ✅ Ollama LLM runtime"
    echo "   ✅ System optimizations"
    echo "   ✅ Helper scripts"
    echo ""
    echo "🔧 Helper Scripts:"
    echo "   ~/ollama-manager.sh - Manage Ollama service and models"
    echo "   ~/pi-monitor.sh - Monitor system performance"
    echo ""
    echo "🚀 Quick Start:"
    echo "   1. Reboot your Pi: sudo reboot"
    echo "   2. Run a model: ollama run phi3"
    echo "   3. Monitor system: ~/pi-monitor.sh"
    echo ""
    echo "💡 Tips:"
    echo "   - Use 'ollama list' to see available models"
    echo "   - Check ~/ollama-manager.sh for management commands"
    echo "   - Monitor temperature during heavy usage"
    echo ""
    warning "A reboot is recommended to apply all optimizations"
}

# Main execution
main() {
    echo "🍓 Raspberry Pi Offline LLM Setup Script"
    echo "========================================"
    echo ""
    
    # Check prerequisites
    check_raspberry_pi
    
    # Confirm installation
    read -p "Continue with installation? (y/N): " confirm
    if [[ ! $confirm =~ ^[Yy]$ ]]; then
        log "Installation cancelled"
        exit 0
    fi
    
    # Run installation steps
    update_system
    install_ollama
    configure_ollama
    setup_models
    optimize_system
    create_helper_scripts
    setup_complete
}

# Run main function
main "$@"
