# Complete Beginner's Guide to AI Agents

This guide explains everything you need to know to understand and run this AI agent demo, even if you've never worked with AI, APIs, or Python before.

## Table of Contents
1. [What is an AI Agent?](#what-is-an-ai-agent)
2. [What You Need](#what-you-need)
3. [Understanding the Parts](#understanding-the-parts)
4. [Step-by-Step Setup](#step-by-step-setup)
5. [How to Run](#how-to-run)
6. [Understanding the Code](#understanding-the-code)
7. [Common Issues](#common-issues)

---

## What is an AI Agent?

### Simple Explanation
An AI agent is like a smart assistant that can:
- **Think**: Understand what you're asking
- **Use Tools**: Perform actions like calculating, searching, or writing files
- **Make Decisions**: Choose which tools to use to solve your problem
- **Work Autonomously**: Complete tasks without step-by-step instructions

### Real Example
You ask: "What's 15 times 23, and save the answer to a file?"

The agent:
1. **Thinks**: "I need to calculate, then write to a file"
2. **Uses calculator tool**: Gets result (345)
3. **Uses file writing tool**: Saves "345" to a file
4. **Responds**: "The result is 345, and I've saved it to result.txt"

### Why AI Agents Matter
- **Azure AI Foundry** (where you mentioned you should be working) is Microsoft's platform for building these kinds of AI agents
- **This demo** shows you the core concepts without needing Azure access
- **Agentic AI** is one of the hottest areas in AI right now (2024-2025)

---

## What You Need

### 1. Python
**What it is**: A programming language (the code runs using Python)

**How to get it**:
- Go to https://www.python.org/downloads/
- Download Python 3.8 or newer
- Run the installer
- ✅ Check "Add Python to PATH" during installation (important!)

**Test it works**:
```bash
python --version
```
Should show: `Python 3.x.x`

### 2. An API Key
**What it is**: A password that lets you use AI services

**Why you need it**: The AI "brain" (GPT or Claude) runs on company servers, not your computer

**How to get it** (OpenAI - recommended):
1. Go to https://platform.openai.com/
2. Click "Sign Up" (free to create account)
3. Add payment method (required, but you get free credits)
4. Go to https://platform.openai.com/api-keys
5. Click "Create new secret key"
6. Copy the key (looks like: `sk-proj-abc123...`)
7. **Keep it secret!** (like a password)

**Cost**: ~$0.05 per demo run (very cheap!)

### 3. A Code Editor (Optional but Helpful)
**What it is**: A program to edit text files

**Options**:
- **VS Code** (recommended): https://code.visualstudio.com/
- **Notepad** (Windows) or **TextEdit** (Mac) work too
- Any text editor

---

## Understanding the Parts

### Files in This Project

```
mini-agent-demo/
│
├── README.md              ← Overview and main documentation
├── QUICKSTART.md          ← Super quick 5-minute guide
├── BEGINNERS_GUIDE.md     ← This file! Detailed explanations
│
├── requirements.txt       ← List of Python packages needed
├── .env.example           ← Template for your API key
├── .env                   ← YOUR API key (you create this)
│
├── agent.py               ← The "brain" of the agent
├── tools.py               ← Functions the agent can use
├── agent_demo.py          ← Demo that shows it working
│
├── test_setup.py          ← Test if everything is set up
├── setup.sh               ← Auto-setup for Mac/Linux
└── setup.bat              ← Auto-setup for Windows
```

### Key Concepts

#### 1. **Agent** (`agent.py`)
The decision-maker. It:
- Receives your request
- Decides what to do
- Calls tools
- Gives you an answer

#### 2. **Tools** (`tools.py`)
Functions the agent can call:
- `calculate()` - Does math
- `search_information()` - Looks up info
- `write_file()` - Creates files
- `read_file()` - Reads files
- `get_weather()` - Gets weather (simulated)
- `get_current_time()` - Gets date/time

#### 3. **API**
The connection to the AI model (GPT or Claude):
- Your code sends a request
- The AI server processes it
- Sends back a response
- You pay per request (pennies)

---

## Step-by-Step Setup

### Option A: Automatic Setup (Easiest)

**Mac/Linux**:
```bash
./setup.sh
```

**Windows**:
```
setup.bat
```

This installs everything automatically!

### Option B: Manual Setup

#### Step 1: Install Python Packages
```bash
pip install -r requirements.txt
```

This installs:
- `openai` - To connect to OpenAI's API
- `anthropic` - Alternative (Claude)
- `python-dotenv` - To load your API key safely

#### Step 2: Create .env File
```bash
# Copy the example
cp .env.example .env
```

Then edit `.env` with your API key:
```
OPENAI_API_KEY=sk-proj-your-actual-key-here
```

**Mac/Linux shortcut**:
```bash
echo "OPENAI_API_KEY=sk-proj-your-key-here" > .env
```

**Windows (PowerShell)**:
```powershell
"OPENAI_API_KEY=sk-proj-your-key-here" | Out-File -FilePath .env -Encoding utf8
```

#### Step 3: Test Your Setup
```bash
python test_setup.py
```

Should show all green checkmarks ✓

---

## How to Run

### 1. Full Demo (Recommended First Run)
```bash
python agent_demo.py
```

Shows the agent doing 5 different tasks automatically.

### 2. Interactive Mode
```bash
python agent_demo.py interactive
```

Type your own requests and watch the agent work!

### 3. Test Individual Parts
```bash
python agent.py
```

Runs a simple calculation test.

---

## Understanding the Code

### How It Works (Simple Flow)

```
You: "Calculate 5 * 10 and save to file.txt"
│
├─→ agent.py receives your message
│
├─→ agent.py sends to OpenAI API:
│   "Here's what the user wants. I have these tools: [calculator, file_writer, ...]"
│
├─→ OpenAI responds:
│   "Use calculator tool with expression='5 * 10'"
│
├─→ agent.py calls: calculate("5 * 10")
│   Result: "50"
│
├─→ agent.py sends result back to OpenAI:
│   "Calculator returned 50. What next?"
│
├─→ OpenAI responds:
│   "Use write_file tool with filename='file.txt', content='50'"
│
├─→ agent.py calls: write_file("file.txt", "50")
│   Result: "Successfully wrote to file.txt"
│
└─→ agent.py responds to you:
    "I calculated 5 * 10 = 50 and saved it to file.txt"
```

### Key Code Snippets

#### Creating an Agent
```python
from agent import MiniAgent

# Create agent
agent = MiniAgent(api_provider="openai")

# Give it a task
response = agent.run("What is 2 + 2?")
```

#### Defining a Tool
```python
def calculate(expression: str) -> str:
    """Calculate a math expression."""
    result = eval(expression)
    return f"Result: {result}"
```

The agent can call this automatically!

---

## Common Issues

### "Python not found"
**Problem**: Python isn't installed or not in PATH

**Fix**:
- Reinstall Python and check "Add to PATH"
- Or use `python3` instead of `python`

### "pip not found"
**Problem**: pip (Python package installer) not available

**Fix**:
```bash
python -m pip install -r requirements.txt
```

### "No module named 'openai'"
**Problem**: Packages not installed

**Fix**:
```bash
pip install -r requirements.txt
```

### "OPENAI_API_KEY not found"
**Problem**: .env file missing or incorrect

**Fix**:
1. Make sure `.env` file exists (not `.env.example`)
2. Check it has: `OPENAI_API_KEY=sk-proj-...`
3. No spaces around `=`
4. Key starts with `sk-proj-` or `sk-`

### "Invalid API key"
**Problem**: API key is wrong or expired

**Fix**:
- Go to https://platform.openai.com/api-keys
- Create a new key
- Update `.env` file

### "Rate limit exceeded"
**Problem**: Too many requests too fast

**Fix**:
- Wait a minute and try again
- You might need to add credits to your OpenAI account

### "Insufficient credits"
**Problem**: Out of free credits

**Fix**:
- Add payment method to OpenAI account
- Costs are very low (~$0.05 per demo)

---

## What to Show in Your Demo/POC

When presenting this to stakeholders:

### 1. **Show the Problem**
"Traditional software needs explicit instructions for every step."

### 2. **Show the Agent**
"This AI agent figures out what to do autonomously."

### 3. **Live Demo**
Run `python agent_demo.py` to show:
- Math calculations
- Information lookup
- File operations
- Complex multi-step tasks

### 4. **Interactive Demo**
Let them ask questions in interactive mode!

### 5. **Explain the Value**
- "This is how Azure AI Foundry agents work"
- "Same concepts as Microsoft's Copilot Studio"
- "Foundation for building production agents"

### 6. **Next Steps**
- "This is a local demo"
- "Next: Move to Azure AI Foundry"
- "Add real APIs, databases, business logic"

---

## Learning More

### Concepts to Research
- **Function Calling**: How AI chooses tools
- **Prompt Engineering**: Writing good instructions for AI
- **RAG (Retrieval Augmented Generation)**: Adding knowledge
- **LangChain/LlamaIndex**: Agent frameworks

### Azure AI Foundry
When you get access:
- Similar concepts to this demo
- More tools and integrations
- Enterprise features (security, scaling)
- This demo prepared you for that!

### Improving This Demo
Try adding:
- More tools (email, database, web scraping)
- Better error handling
- A web interface (Flask/FastAPI)
- Memory between conversations
- Different AI models

---

## Glossary

- **API**: Application Programming Interface - how programs talk to each other
- **Agent**: AI that can make decisions and use tools autonomously
- **Tool/Function**: Action the agent can perform
- **LLM**: Large Language Model - the AI "brain" (GPT, Claude)
- **Token**: Unit of text the AI processes (roughly 4 chars = 1 token)
- **Environment Variable**: Secret configuration (like your API key)
- **Python Package**: Reusable code library
- **pip**: Python package installer
- **Prompt**: Instructions you give to the AI
- **Agentic AI**: AI systems that can plan and act autonomously

---

## You've Got This! 🚀

Don't worry if this seems like a lot - once you run it once, it'll click!

**Start here**:
1. Install Python
2. Get API key
3. Run: `python test_setup.py`
4. Run: `python agent_demo.py`

That's it! The rest is just understanding what's happening behind the scenes.

Good luck with your demo! 🎉
