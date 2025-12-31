# Run Local AI Agent Guide Using Python

This comprehensive guide walks you through building and running a local AI agent using Ollama with the Mistral model, from basic implementation to a full web interface.

---

## Table of Contents

1. [Prerequisites](#prerequisites)
2. [Install Required Python Packages](#install-required-python-packages)
3. [Basic AI Agent](#basic-ai-agent)
4. [AI Agent with Memory](#ai-agent-with-memory)
5. [Web UI for AI Agent](#web-ui-for-ai-agent)
6. [Troubleshooting](#troubleshooting)

---

## Prerequisites

Before starting, ensure you have the following installed:

### 1. Ollama and Mistral Model

Verify Ollama is installed and the Mistral model is downloaded. If not, refer to the [`README.md`](README.md) file for installation instructions.

```bash
# Check if Ollama is running
sudo systemctl status ollama

# Verify Mistral model is downloaded
ollama list

# If Mistral is not downloaded, pull it
ollama pull mistral

# Test Mistral model
ollama run mistral "Hello, how are you?"
```

### 2. Python Installation

Verify Python 3 is installed on your system:

```bash
# Check if Python 3 is installed
python3 --version

# Check where Python is installed
which python3

# List all Python versions
ls -la /usr/bin/python*
```

**Expected output:** Python 3.10 or higher (Python 3.12 recommended for Ubuntu 24.04)

If Python is not installed, install it:

```bash
sudo apt update
sudo apt install -y python3 python3-full
```

---

## Install Required Python Packages

### Understanding the Packages

Before installation, let's understand what each package does:

#### **LangChain**
- **Purpose**: Framework for developing applications powered by language models
- **Features**: Provides tools for chaining LLM calls, managing prompts, and building complex AI workflows
- **Use Case**: Core framework for building our AI agent

#### **LangChain-Community**
- **Purpose**: Community-contributed integrations and tools for LangChain
- **Features**: Includes memory management, document loaders, and various integrations
- **Use Case**: Provides conversational memory for our AI agent to remember chat history

#### **LangChain-Ollama**
- **Purpose**: Official LangChain integration for Ollama
- **Features**: Seamless connection between LangChain and locally-running Ollama models
- **Use Case**: Enables LangChain to communicate with our local Mistral model

### Installation Methods

#### Method 1: Using pip (if available)

```bash
# Install all required packages
pip install langchain langchain-community langchain-ollama

# Verify installation
pip list | grep langchain
```

#### Method 2: Install pip first (if not available)

```bash
# Install pip
sudo apt install -y python3-pip

# Then install packages
pip install langchain langchain-community langchain-ollama
```

#### Method 3: Using Virtual Environment (Recommended Best Practice)

Virtual environments isolate your project dependencies and prevent conflicts with system packages.

```bash
# Install virtual environment tools
sudo apt install -y python3-venv python3-full

# Create a virtual environment
python3 -m venv venv

# Activate the virtual environment
source venv/bin/activate

# Your prompt will change to show (venv)
# Now install packages
pip install langchain langchain-community langchain-ollama

# Verify installation
pip list | grep langchain

# When done, deactivate with:
# deactivate
```

**Note:** Always activate your virtual environment before running the AI agent scripts:
```bash
source venv/bin/activate
```

---

## Basic AI Agent

### Overview

The basic AI agent provides simple question-answering functionality without maintaining conversation history. Each query is treated independently.

**Features:**
- Direct interaction with Mistral model
- No memory of previous conversations
- Fast and lightweight
- Good for single-query tasks

**Limitations:**
- Cannot reference previous messages
- No context retention
- Each interaction is isolated

### Implementation

The [`basic_ai_agent.py`](basic_ai_agent.py) file contains a simple implementation that:
1. Connects to the local Ollama service
2. Uses the Mistral model
3. Processes user input
4. Returns AI-generated responses

### Running the Basic Agent

```bash
# Make sure Ollama is running
sudo systemctl status ollama

# Run the basic agent
python3 basic_ai_agent.py

# If using virtual environment:
source venv/bin/activate
python3 basic_ai_agent.py
```

### Example Interaction

```
You: What is Python?
AI: Python is a high-level programming language...

You: What did I just ask?
AI: I don't have information about your previous question.
(No memory of previous conversation)
```

---

## AI Agent with Memory

### Overview

This enhanced version uses LangChain's Conversational Memory to maintain chat history, enabling context-aware conversations.

**Features:**
- Remembers previous messages
- Maintains conversation context
- Can reference earlier parts of the conversation
- More natural dialogue flow

**How Memory Works:**
- Uses `ConversationBufferMemory` from LangChain
- Stores chat history in memory
- Passes relevant context to the model with each query
- Enables follow-up questions and contextual responses

### Dependencies

The memory functionality requires:
- `langchain-community` (already installed in previous step)
- Additional memory management components from LangChain

### Implementation

The [`ai_agent_with_memory.py`](ai_agent_with_memory.py) file includes:
1. Memory initialization
2. Conversation chain setup
3. History management
4. Context-aware responses

### Running the Agent with Memory

```bash
# Ensure virtual environment is activated (if using one)
source venv/bin/activate

# Run the agent with memory
python3 ai_agent_with_memory.py
```

### Example Interaction

```
You: My name is John
AI: Nice to meet you, John!

You: What is my name?
AI: Your name is John.
(Remembers previous conversation)

You: What is Python?
AI: Python is a programming language...

You: Can you give me an example?
AI: Sure! Here's a Python example...
(Understands "example" refers to Python from previous message)
```

---

## Web UI for AI Agent

### Overview

Build a user-friendly web interface using Streamlit, making the AI agent accessible through a browser.

**Features:**
- Clean, intuitive web interface
- Real-time chat display
- Message history visualization
- Easy to use for non-technical users
- Responsive design

### Install Streamlit

Streamlit is a Python framework for creating web applications with minimal code.

```bash
# Activate virtual environment (if using one)
source venv/bin/activate

# Install Streamlit
pip install streamlit

# Verify installation
streamlit --version
```

### Implementation

The [`ai_agent_with_web_UI.py`](ai_agent_with_web_UI.py) file creates:
1. Web-based chat interface
2. Message display area
3. Input field for user queries
4. Session state management
5. Conversation history display

### Running the Web UI

```bash
# Ensure virtual environment is activated
source venv/bin/activate

# Run the Streamlit app
streamlit run ai_agent_with_web_UI.py
```

**What happens:**
- Streamlit starts a local web server
- Opens your default browser automatically
- Displays the chat interface
- Default URL: `http://localhost:8501`

### Using the Web Interface

1. **Start the application** - Run the command above
2. **Wait for browser** - Streamlit will open automatically
3. **Type your message** - Use the input box at the bottom
4. **Press Enter** - Send your message to the AI
5. **View responses** - See AI replies in the chat area
6. **Continue conversation** - Memory is maintained throughout the session

### Web UI Features

- **Chat History**: All messages are displayed in chronological order
- **Persistent Memory**: Conversation context is maintained
- **Clear Interface**: Clean, modern design
- **Real-time Updates**: Instant response display
- **Session Management**: Each browser session maintains its own conversation

### Stopping the Web UI

```bash
# Press Ctrl+C in the terminal to stop the server
```