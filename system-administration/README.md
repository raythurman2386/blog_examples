# System Administration Scripts

This directory contains scripts for server setup, system configuration, and administration tasks extracted from blog posts.

## Scripts

### 🍓 `raspberry_pi_llm_setup.sh`
**Source:** `setting-up-a-raspberry-pi-5-to-use-an-offline-llm-in-survival-situations.md`

Comprehensive automated setup script for running Large Language Models on Raspberry Pi with full system optimization.

**Features:**
- Hardware detection and validation
- System package updates and optimization
- Ollama installation and configuration
- LLM model management
- Performance tuning for Pi hardware
- Helper script generation
- System monitoring tools

**Usage:**
```bash
chmod +x raspberry_pi_llm_setup.sh
./raspberry_pi_llm_setup.sh
```

**Supported Models:**
- Phi-3 (3.8B) - Recommended for Pi 5
- Gemma 2B - Lighter option
- Mistral 7B - Requires 8GB RAM

### 🤖 `ollama_simple_install.sh`
**Source:** `setting-up-a-raspberry-pi-5-to-use-an-offline-llm-in-survival-situations.md`

Lightweight script for basic Ollama installation and model management.

**Features:**
- Simple Ollama installation
- Model download and management
- Basic operation commands
- User-friendly interface

**Usage:**
```bash
chmod +x ollama_simple_install.sh

# Install Ollama
./ollama_simple_install.sh install

# Download a model
./ollama_simple_install.sh download phi3

# Run a model
./ollama_simple_install.sh run phi3

# List available models
./ollama_simple_install.sh list
```

## Raspberry Pi Optimization

### Hardware Requirements

**Minimum Specifications:**
- Raspberry Pi 4 with 4GB RAM
- 32GB microSD card (Class 10+)
- Stable power supply (official recommended)

**Recommended Specifications:**
- Raspberry Pi 5 with 8GB RAM
- 64GB+ high-speed microSD card
- Active cooling solution
- Ethernet connection for initial setup

### System Optimizations

**Memory Management:**
```bash
# Increase swap file to 2GB
sudo dphys-swapfile swapoff
sudo sed -i 's/CONF_SWAPSIZE=.*/CONF_SWAPSIZE=2048/' /etc/dphys-swapfile
sudo dphys-swapfile setup
sudo dphys-swapfile swapon
```

**GPU Memory Split:**
```bash
# Allocate minimal GPU memory for headless operation
echo "gpu_mem=16" | sudo tee -a /boot/config.txt
```

**CPU Performance:**
```bash
# Set CPU governor to performance mode
echo 'performance' | sudo tee /sys/devices/system/cpu/cpu*/cpufreq/scaling_governor
```

### Ollama Configuration

**Service Management:**
```bash
# Enable auto-start
sudo systemctl enable ollama

# Start service
sudo systemctl start ollama

# Check status
sudo systemctl status ollama
```

**Model Storage:**
- Default location: `~/.ollama/models/`
- Storage requirements vary by model size
- Phi-3: ~2.3GB
- Gemma 2B: ~1.4GB
- Mistral 7B: ~4.1GB

## Helper Scripts Generated

### `ollama-manager.sh`
Comprehensive Ollama service and model management:

```bash
# Service operations
~/ollama-manager.sh start
~/ollama-manager.sh stop
~/ollama-manager.sh restart
~/ollama-manager.sh status

# Model operations
~/ollama-manager.sh models
~/ollama-manager.sh chat phi3
```

### `pi-monitor.sh`
System monitoring and health checks:

```bash
~/pi-monitor.sh
```

**Monitoring Output:**
- CPU usage and temperature
- Memory and swap utilization
- Disk space availability
- Ollama service status
- Network connectivity
- Available models

## Performance Considerations

### Model Selection Guidelines

**Phi-3 (Recommended):**
- Balanced performance and quality
- Optimized for Pi 5 with 8GB RAM
- Good response speed on Pi hardware

**Gemma 2B:**
- Fastest option for resource-constrained setups
- Works on Pi 4 with 4GB RAM
- Lower quality but acceptable performance

**Mistral 7B:**
- Highest quality responses
- Requires Pi 5 with 8GB RAM
- Slower inference speed

### Temperature Management

**Cooling Solutions:**
- Active cooling fan (recommended)
- Heat sinks for passive cooling
- Case with ventilation
- Temperature monitoring

**Thermal Monitoring:**
```bash
# Check CPU temperature
vcgencmd measure_temp

# Monitor during operation
watch -n 1 vcgencmd measure_temp
```

### Network Considerations

**Initial Setup:**
- Internet connection required for model downloads
- Wired connection recommended for stability
- Wi-Fi acceptable for light usage

**Offline Operation:**
- Full offline capability after setup
- No internet required for model inference
- Local model storage on device

## Survival Situation Features

### Power Management

**Battery Backup Solutions:**
- USB power banks (20,000mAh+ recommended)
- Solar charging capabilities
- Low-power mode configurations

**Power Optimization:**
```bash
# Reduce CPU frequency for power saving
echo "powersave" | sudo tee /sys/devices/system/cpu/cpu*/cpufreq/scaling_governor

# Disable unnecessary services
sudo systemctl disable bluetooth
sudo systemctl disable wifi-powersave
```

### Data Backup

**Model Backup:**
```bash
# Backup models directory
tar -czf ollama-models-backup.tar.gz ~/.ollama/models/

# Restore models
tar -xzf ollama-models-backup.tar.gz -C ~/
```

**System Backup:**
```bash
# Create SD card image backup
sudo dd if=/dev/mmcblk0 of=pi-llm-backup.img bs=4M status=progress
```

### Rugged Deployment

**Weatherproofing:**
- Waterproof case selection
- Sealed cable connections
- Desiccant packets for moisture control

**Portability:**
- Lightweight case solutions
- Cable management
- Quick setup procedures

## Security Considerations

### Network Security

**Firewall Configuration:**
```bash
# Basic firewall setup
sudo ufw enable
sudo ufw default deny incoming
sudo ufw allow ssh
sudo ufw allow 11434  # Ollama API port
```

**SSH Hardening:**
```bash
# Disable password authentication
sudo sed -i 's/#PasswordAuthentication yes/PasswordAuthentication no/' /etc/ssh/sshd_config
sudo systemctl restart ssh
```

### Data Privacy

**Local Processing:**
- All AI inference happens locally
- No data sent to external servers
- Complete privacy and control

**Model Isolation:**
- Sandboxed execution environment
- Limited system access
- Secure model storage

## Troubleshooting Guide

### Common Issues

**Model Download Failures:**
- Check internet connectivity
- Verify available disk space
- Restart Ollama service

**Performance Issues:**
- Monitor CPU temperature
- Check memory usage
- Verify power supply stability

**Service Startup Problems:**
- Check system logs: `journalctl -u ollama`
- Verify installation: `ollama --version`
- Restart service: `sudo systemctl restart ollama`

### Diagnostic Commands

```bash
# System information
uname -a
cat /proc/cpuinfo | grep "Model"
free -h
df -h

# Ollama diagnostics
ollama --version
ollama list
systemctl status ollama

# Performance monitoring
htop
iotop
watch -n 1 vcgencmd measure_temp
```

## Advanced Configurations

### API Access

**Remote Access Setup:**
```bash
# Configure Ollama for network access
export OLLAMA_HOST=0.0.0.0:11434
systemctl restart ollama
```

**API Usage Examples:**
```bash
# List models via API
curl http://localhost:11434/api/tags

# Generate text via API
curl -X POST http://localhost:11434/api/generate \
  -H "Content-Type: application/json" \
  -d '{"model": "phi3", "prompt": "Hello, world!"}'
```

### Custom Model Fine-tuning

**Model Customization:**
- Ollama Modelfile creation
- Custom prompt templates
- Parameter tuning for Pi hardware

**Example Modelfile:**
```dockerfile
FROM phi3
PARAMETER temperature 0.7
PARAMETER top_p 0.9
SYSTEM "You are a helpful assistant optimized for offline use."
```

## Dependencies

**System Requirements:**
```bash
# Essential packages
curl
wget
git
systemctl
ufw

# Optional monitoring tools
htop
iotop
lm-sensors
```

**Ollama Dependencies:**
- Automatically managed by installation script
- No manual dependency installation required
- Self-contained runtime environment

## Related Resources

- [Ollama Documentation](https://ollama.ai/docs)
- [Raspberry Pi Official Documentation](https://www.raspberrypi.org/documentation/)
- [Model Performance Benchmarks](https://ollama.ai/library)
- [Pi Cooling Solutions Guide](https://www.raspberrypi.org/documentation/hardware/cooling.md)
