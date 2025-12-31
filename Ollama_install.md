# Ollama Installation Guide for Ubuntu 24.04 VM

This guide provides step-by-step instructions for installing Ollama on an Ubuntu 24.04 virtual machine.

## What is Ollama?

**Ollama** is an open-source tool that allows you to run large language models (LLMs) locally on your computer. It enables you to run AI models like Llama, Mistral, CodeLlama, and others directly on your machine without needing cloud services or API keys.

### Key Features
- **Local execution**: Run AI models entirely on your hardware
- **Privacy**: Your data never leaves your machine
- **No API costs**: Free to use once installed
- **Easy model management**: Simple commands to download and run different models
- **API compatible**: Provides OpenAI-compatible API endpoints
- **Cross-platform**: Works on macOS, Linux, and Windows

---

## Prerequisites Check

Before installation, verify your VM meets the requirements:

```bash
# Check Ubuntu version
lsb_release -a

# Check available RAM (need at least 8GB)
free -h

# Check available disk space (need at least 20GB free)
df -h /

# Check CPU cores
nproc

# Check if you have GPU (optional)
lspci | grep -i nvidia
```

### System Requirements
- **RAM**: Minimum 8GB (16GB+ recommended for larger models)
- **Storage**: At least 10-20GB free space (models can be 4-7GB each)
- **CPU**: Modern multi-core processor (GPU optional but beneficial)

---

## Part 1: System Preparation

### Step 1.1: Update System

```bash
sudo apt update
sudo apt upgrade -y
sudo apt install -y curl wget
```

### Step 1.2: Install Required Dependencies

```bash
sudo apt install -y \
    ca-certificates \
    gnupg \
    lsb-release
```

---

## Part 2: Install Ollama

### Step 2.1: Download and Install Ollama

```bash
# Official one-line installation
curl -fsSL https://ollama.com/install.sh | sh
```

**What this does:**
- Downloads the Ollama binary
- Installs to `/usr/local/bin/ollama`
- Creates a systemd service at `/etc/systemd/system/ollama.service`
- Starts the service automatically
- Creates an `ollama` user for running the service

### Step 2.2: Verify Installation

```bash
# Check if Ollama binary is installed
which ollama

# Check version
ollama --version

# Check if service is running
sudo systemctl status ollama

# Should show: Active: active (running)
```

Expected output:
```
● ollama.service - Ollama Service
     Loaded: loaded (/etc/systemd/system/ollama.service; enabled; vendor preset: enabled)
     Active: active (running) since ...
```

### Step 2.3: Enable Ollama Service (if not already enabled)

```bash
# Enable Ollama to start on boot
sudo systemctl enable ollama

# Start the Ollama service
sudo systemctl start ollama

# Verify it's running
sudo systemctl status ollama
```

---

## Part 3: Download and Test Mistral Model

### Step 3.1: Download Mistral Model

Mistral is a powerful 7B parameter model that offers excellent performance for general-purpose tasks.

```bash
# Download the Mistral model
ollama pull mistral
```

**What to expect:**
- Download size: ~4.1 GB
- Download time: Depends on your internet speed (typically 5-15 minutes)
- You'll see a progress bar showing the download status

### Step 3.2: Verify Model Download

```bash
# List all downloaded models
ollama list
```

Expected output:
```
NAME              ID              SIZE      MODIFIED
mistral:latest    61e88e884507    4.1 GB    2 minutes ago
```

### Step 3.3: Test Mistral Model

#### Interactive Mode Test

```bash
# Start an interactive chat session with Mistral
ollama run mistral
```

Try these test prompts:
```
>>> Hello! Can you introduce yourself?

>>> What are the main features of the Mistral AI model?

>>> Write a Python function to calculate the Fibonacci sequence

>>> Explain quantum computing in simple terms

>>> /bye
```

**Interactive Commands:**
- `/bye` - Exit the chat
- `/clear` - Clear conversation history
- `/show info` - Show model information
- `/show parameters` - Show model parameters

#### Single Prompt Test

```bash
# Test with a single prompt (non-interactive)
ollama run mistral "What is the capital of France?"

# Test with a coding question
ollama run mistral "Write a bash script to check disk usage"

# Test with output to file
ollama run mistral "Explain Docker in 3 sentences" > mistral_output.txt
cat mistral_output.txt
```

### Step 3.4: Verify Model Information

```bash
# Show detailed model information
ollama show mistral

# Show model parameters
ollama show mistral --modelfile
```

Expected output will include:
- Model architecture details
- Parameter count
- Quantization information
- System prompt (if any)

### Step 3.5: Test API Endpoint with Mistral

```bash
# Test generate endpoint
curl http://localhost:11434/api/generate -d '{
  "model": "mistral",
  "prompt": "Why is the sky blue?",
  "stream": false
}'

# Test chat endpoint
curl http://localhost:11434/api/chat -d '{
  "model": "mistral",
  "messages": [
    {
      "role": "user",
      "content": "Hello! How are you?"
    }
  ],
  "stream": false
}'
```

### Step 3.6: Performance Test

```bash
# Test response time with a simple prompt
time ollama run mistral "Count from 1 to 10"

# Test with a more complex prompt
time ollama run mistral "Write a short story about a robot learning to paint"
```

---

## Important Notes

### CPU-Only Mode Warning

If you see this warning during installation:
```
WARNING: No NVIDIA/AMD GPU detected. Ollama will run in CPU-only mode.
```

**This is NOT an error!** It simply means:
- ✅ Ollama is installed correctly
- ✅ It will work using your CPU instead of GPU
- ✅ You can run models normally
- ⚠️ Performance will be slower than with a GPU (but still functional)

CPU-only mode is perfectly fine for:
- Learning and experimentation
- Small to medium models (1B-7B parameters)
- Development and testing
- Personal use and chatbots

### Mistral Model Performance on CPU

- **Response time**: 5-30 seconds depending on prompt complexity
- **Memory usage**: ~4-6 GB RAM
- **Best for**: General conversation, coding assistance, text analysis
- **Tip**: For faster responses on CPU, consider smaller models like `phi3:mini` or `llama3.2:1b`

---

## Verification Checklist

After completing all steps, verify:

- [ ] Ollama binary is installed: `which ollama`
- [ ] Ollama version displays: `ollama --version`
- [ ] Service is running: `sudo systemctl status ollama`
- [ ] Port 11434 is listening: `sudo ss -tlnp | grep 11434`
- [ ] Mistral model is downloaded: `ollama list`
- [ ] Interactive chat works: `ollama run mistral`
- [ ] API endpoint responds: `curl http://localhost:11434/api/tags`

---

## Quick Reference Commands

```bash
# Service Management
sudo systemctl status ollama          # Check service status
sudo systemctl restart ollama         # Restart service
sudo journalctl -u ollama -f         # View logs

# Model Management
ollama list                          # List downloaded models
ollama pull <model-name>             # Download a model
ollama rm <model-name>               # Remove a model
ollama show <model-name>             # Show model info

# Running Models
ollama run <model-name>              # Interactive mode
ollama run <model-name> "prompt"     # Single prompt
```

---

## Next Steps

After completing this installation and verification:

1. **Explore other models** - Try `llama3.2`, `phi3`, `codellama`
2. **Create custom models** - Use Modelfiles to customize behavior
3. **Integrate with applications** - Use Python, JavaScript, or REST API
4. **Optimize performance** - Adjust parameters and system resources

---

## Troubleshooting

### Model Download Issues

```bash
# Check internet connectivity
ping -c 3 ollama.com

# Check disk space
df -h

# Retry download with verbose output
ollama pull mistral --verbose

# Clear cache and retry
rm -rf ~/.ollama/models/*
ollama pull mistral
```

### Service Won't Start

```bash
# Check logs
sudo journalctl -u ollama -n 50 --no-pager

# Try manual start
ollama serve
```

### Slow Performance

```bash
# Check system resources
htop

# Try a smaller model
ollama pull phi3:mini
ollama run phi3:mini

# Allocate more CPU cores to VM
# Increase VM RAM allocation
```

---

## Additional Resources

- **Official Website**: https://ollama.com
- **Model Library**: https://ollama.com/library
- **Mistral Model**: https://ollama.com/library/mistral
- **GitHub Repository**: https://github.com/ollama/ollama
- **Documentation**: https://github.com/ollama/ollama/tree/main/docs

---

## Support

If you encounter issues:
1. Check the logs: `sudo journalctl -u ollama -f`
2. Verify system requirements are met
3. Ensure all dependencies are installed
4. Check the official documentation
5. Visit the GitHub issues page

---

**Installation and Verification Complete!** ✅

Your Ollama service is now installed, running, and verified with the Mistral model. You're ready to use AI models locally on your Ubuntu 24.04 VM.