# Mini AI Agent Demo - POC

A simple demonstration of an AI agent that can use tools, make decisions, and solve tasks autonomously.

## What This Demo Shows

This agent can:
- **Use Tools**: Calculator, web search, file operations, weather lookup
- **Plan & Execute**: Break down tasks and execute them step-by-step
- **Think Autonomously**: Make decisions about which tools to use
- **Interact Naturally**: Understand requests and provide helpful responses

## What You'll Need

### 1. Software to Install
- **Python 3.8+** - [Download here](https://www.python.org/downloads/)
- **Git** (you already have this!)
- A code editor (VS Code recommended, but any will work)

### 2. API Key (Choose ONE)
You need an API key from one of these providers:

**Option A: OpenAI (Recommended for beginners)**
- Go to: https://platform.openai.com/api-keys
- Sign up and create an API key
- Cost: ~$0.10 for 100 requests

**Option B: Anthropic Claude**
- Go to: https://console.anthropic.com/
- Sign up and create an API key
- Cost: Similar to OpenAI

## Quick Start Guide

### Step 1: Install Python
```bash
# Check if you have Python installed
python --version
# OR
python3 --version

# Should show Python 3.8 or higher
```

If you don't have Python, download from python.org

### Step 2: Set Up the Project
```bash
# Install required packages
pip install -r requirements.txt

# OR if pip doesn't work:
pip3 install -r requirements.txt
```

### Step 3: Add Your API Key
1. Copy the example environment file:
   ```bash
   cp .env.example .env
   ```

2. Open `.env` file in any text editor

3. Add your API key:
   ```
   OPENAI_API_KEY=sk-your-key-here
   # OR
   ANTHROPIC_API_KEY=sk-ant-your-key-here
   ```

### Step 4: Run the Demo!
```bash
python agent_demo.py
```

## What the Demo Does

The demo will show the agent:
1. **Solving a math problem** using the calculator tool
2. **Looking up information** using search
3. **Writing a file** with generated content
4. **Responding to a complex request** that requires multiple tools

## File Structure

```
mini-agent-demo/
├── README.md              # This file
├── requirements.txt       # Python dependencies
├── .env.example          # Template for your API key
├── .env                  # Your actual API key (don't commit!)
├── agent.py              # Main agent code
├── agent_demo.py         # Demo script
└── tools.py              # Tool definitions
```

## How It Works

1. **Agent Core** (`agent.py`): The brain of the agent that decides what to do
2. **Tools** (`tools.py`): Functions the agent can call (calculator, search, etc.)
3. **Demo** (`agent_demo.py`): Shows the agent in action

## Troubleshooting

### "No module named 'openai'"
Run: `pip install -r requirements.txt`

### "API key not found"
Make sure your `.env` file exists and has your API key

### "Permission denied"
On Mac/Linux, try: `python3` instead of `python`

## Next Steps

Once you have this working, you can:
- Add more tools to the agent
- Customize the agent's behavior
- Build a web interface
- Connect to real APIs (weather, databases, etc.)

## Cost Warning

This demo uses paid APIs. Each demo run costs approximately:
- OpenAI: $0.01 - $0.05 per run
- Anthropic: $0.01 - $0.05 per run

Monitor your usage on the respective platforms.

## Questions?

The code is heavily commented to help you understand each part!
