# Qwen 2.5 Model Setup Guide for OpenCode MCP Server

This guide covers how to configure and use the Qwen 2.5 model within the OpenCode/mcp framework, or how to connect to a local Qwen instance using OpenAI-compatible endpoints.

## Prerequisites

1. **Local Qwen Instance (Optional)**
   - If you want to run Qwen locally:
     ```bash
     # Install Ollama
     brew install ollama
   
     # Start Ollama service
     ollama serve
     ```
   
2. **API Key (For OpenAI Integration)**
   - Required for models like `qwen-7b-instruct` from Hugging Face Hub:
     ```bash
     export OPENAI_API_KEY="your-huggingface-api-key"
     ```

## Configuration Methods

### Method 1: Environment Variables (Recommended)

Add to your shell configuration file (`~/.bashrc`, `~/.zshrc`):

```bash
echo "export QWEN_MODEL=qwen2.5-7b-instruct" >> ~/.bashrc
echo "export QWEN_BASE_URL=https://huggingface.co/api/models/Qwen/Qwen2.5-7B-Instruct:QK6gTlq91z038fG4kF9sNvXVJwJmR" >> ~/.bashrc
```

Then reload the shell:
```bash
source ~/.bashrc
```

### Method 2: Using MCP Tools (Recommended)

OpenCode provides native MCP tools for Qwen. To connect to a local instance:

```bash
# In your environment
QWEN_BASE_URL="http://localhost:11434/v1"

# Use in OpenCode terminal
mcp_tools.qwen_chat("Hello, I'm thestackshepherd and I enjoy Spaceballs!")
mcp_tools.qwen_code("Write a Python script to analyze movie data")
mcp_tools.qwen_reasoning("Solve this logic puzzle: What's missing in this sequence? [1,2,4,7,10,13,__]")
```

### Method 3: Using OpenAI-Compatible API Endpoint

If you have access to `qwen-7b-instruct` from Hugging Face Hub (public model):

Add to shell config:
```bash
export QWEN_MODEL=qwen-7b-instruct
export QWEN_BASE_URL="https://huggingface.co/api/models/Qwen/Qwen2.5"
```

Then use:
```bash
mcp_tools.qwen_chat("What is the difference between Spaceballs and Spaceballs?")
```

## Available Models

Common models available through OpenCode/mcp local integration or via Hugging Face Hub:

| Model Name | Provider | Source | Notes |
|------------|----------|--------|-------|
| `qwen2.5-7b-instruct` | Ollama | Docker/Ubuntu | Most popular local model |
| `qwq-32b-instruct` | Ollama | Docker/Ubuntu | Advanced reasoning variant |
| `Qwen/Qwen2.5-7B-Instruct:QK6gTlq91z038fG4kF9sNvXVJwJmR` | HuggingFace | Public | Requires API key |

## Troubleshooting

### Connection Refused

**Error:** `Cannot connect to the server at ...`
- Check `QWEN_BASE_URL` is correct
- Verify the service is running (e.g., Ollama on port 11434)
- Test connection manually:
  ```bash
  curl http://localhost:11434/v1/models
  ```

### Authentication Failed

**Error:** `401 Unauthorized` or authentication error
- Verify `QWEN_BASE_URL` points to the correct endpoint
- For HuggingFace models, ensure your API key is formatted correctly
- Use `curl -X POST https://huggingface.co/api/models/Qwen/Qwen2.5-7B-Instruct:QK6gTlq91z038fG4kF9sNvXVJwJmR?token=your-key` to test

### Model Not Found

**Error:** `Model does not exist`
- Ensure you're specifying a valid model identifier
- For local Ollama: `ollama list` shows available models
- For API models, verify on HuggingFace Hub

## Example .envfile

```bash
# Database Configuration
DATABASE_DRIVER=postgresql+psycopg
DATABASE_USERNAME=postgres
DATABASE_PASSWORD=postgres
DATABASE_HOST=localhost
DATABASE_PORT=5432
DATABASE_NAME=sbapi_dev_db

# Host port for proxy
PROXY_HOST_PORT=8080

# Application Configuration
APP_REPLICAS=3

# ========================================================================
# Model Configuration (Qwen)
# ========================================================================
QWEN_MODEL=qwen2.5-7b-instruct  # Default model identifier
QWEN_BASE_URL=http://localhost:11434/v1  # Local endpoint URL

# Optional API key for HuggingFace models (for local access without network):
# OPENAI_API_KEY=your-hf-api-key-here

# ========================================================================
# MCP Tool Settings
# ========================================================================
MCP_TOOL_PREFIX=mcp_tools

# Example: Create environment variable from this file on startup
export QWEN_MODEL=${QWEN_MODEL:-qwen2.5}
export QWEN_BASE_URL=${QWEN_BASE_URL:-http://localhost:11434/v1}
```

## Testing Configuration

1. **Verify Environment Variables:**
   ```bash
   echo "QWEN_MODEL=$QWEN_MODEL"
   echo "QWEN_BASE_URL=$QWEN_BASE_URL"
   ```

2. **Test in Terminal:**
   ```bash
   # Check Qwen is responding
   curl http://localhost:11434/v1/models  # For Ollama
   ```

3. **Test with MCP Tools:**
   - Open a new terminal or use the `mcp_tools` prompt
   ```bash
   mcp_tools.qwen_chat("How do I get to your home directory?")
   ```

## Quick Reference

### Command to Set Environment Variables (for .envfile)
```bash
echo "QWEN_MODEL=qwen2.5-7b-instruct" >> ~/.envfile
echo "QWEN_BASE_URL=http://localhost:11434/v1" >> ~/.envfile
```

### Common Ollama Commands
```bash
# Pull Qwen model
ollama pull qwen2.5:7b

# Run service in background
ollama serve &

# List installed models
ollama list

# Verify connection (should return 200)
curl http://localhost:11434/v1/models -H "Content-Type: application/json"
```

### HuggingFace API for Local Model Access
If running on a GPU with CUDA support and have `qwen-7b-instruct` from Hugging Face Hub:
```bash
export QWEN_BASE_URL="https://huggingface.co/api/models/Qwen/Qwen2.5-7B-Instruct"
mcp_tools.qwen_chat("Test")
```

## More Information

- Full model setup guide: See `docs/models/qwen.md`
- Local model integration docs: See [OpenCode documentation](https://opencode.readthedocs.io/)
- Qwen 2.5 overview: https://huggingface.co/Qwen
