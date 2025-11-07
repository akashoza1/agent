# Quick Start - 5 Minutes to Running Agent

## 1. Install Python
Make sure you have Python 3.8+ installed:
```bash
python --version
```

## 2. Install Dependencies
```bash
pip install -r requirements.txt
```

## 3. Get API Key
Go to: https://platform.openai.com/api-keys

- Sign up / Log in
- Click "Create new secret key"
- Copy the key (starts with `sk-...`)

## 4. Configure API Key
```bash
# Copy the example file
cp .env.example .env

# Edit .env and add your key:
# OPENAI_API_KEY=sk-your-actual-key-here
```

On Mac/Linux:
```bash
echo "OPENAI_API_KEY=sk-your-actual-key-here" > .env
```

On Windows (PowerShell):
```powershell
"OPENAI_API_KEY=sk-your-actual-key-here" | Out-File -FilePath .env -Encoding utf8
```

## 5. Run Demo
```bash
python agent_demo.py
```

## That's It! 🎉

The agent will demonstrate:
- Calculations
- Information search
- File operations
- Complex multi-step tasks

### Try Interactive Mode
```bash
python agent_demo.py interactive
```

### Costs
~$0.05 per demo run (very cheap!)

### Troubleshooting

**"No module named 'openai'"**
→ Run: `pip install -r requirements.txt`

**"OPENAI_API_KEY not found"**
→ Make sure your .env file exists and has your key

**"Python not found"**
→ Try `python3` instead of `python`

For detailed help, see [README.md](README.md)
