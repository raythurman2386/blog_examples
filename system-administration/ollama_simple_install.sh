# Ollama Installation and Management Script
# Source: setting-up-a-raspberry-pi-5-to-use-an-offline-llm-in-survival-situations.md
# Description: Simple script to install and manage Ollama LLM runtime

#!/bin/bash

# Simple Ollama installation and management

install_ollama() {
    echo "🤖 Installing Ollama..."
    curl -fsSL https://ollama.ai/install.sh | sh
    echo "✅ Ollama installation complete!"
}

download_model() {
    local model=${1:-"phi3"}
    echo "📥 Downloading model: $model"
    ollama pull "$model"
    echo "✅ Model $model downloaded!"
}

run_model() {
    local model=${1:-"phi3"}
    echo "🚀 Starting $model..."
    ollama run "$model"
}

list_models() {
    echo "📋 Available models:"
    ollama list
}

# Main menu
case "$1" in
    install)
        install_ollama
        ;;
    download)
        download_model "$2"
        ;;
    run)
        run_model "$2"
        ;;
    list)
        list_models
        ;;
    *)
        echo "Usage: $0 {install|download|run|list} [model_name]"
        echo "Examples:"
        echo "  $0 install"
        echo "  $0 download phi3"
        echo "  $0 run phi3"
        echo "  $0 list"
        ;;
esac
