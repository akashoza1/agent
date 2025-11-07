# 🚀 START HERE - Your First Steps

**Never used Python or AI APIs before? This is for you!**

## The Fastest Path to Running Your Demo

### Step 1: Do You Have Python?
Open a terminal (Command Prompt on Windows, Terminal on Mac) and type:
```bash
python --version
```

**✓ If you see "Python 3.x.x"** → Go to Step 2

**✗ If you see an error** → Install Python:
- Go to https://www.python.org/downloads/
- Download and run installer
- ✅ **CHECK "Add Python to PATH"** (very important!)
- Restart your terminal
- Try `python --version` again

### Step 2: Install Packages
In your terminal, navigate to this folder and run:
```bash
pip install -r requirements.txt
```

This installs the tools the agent needs. Takes ~1 minute.

### Step 3: Get an API Key
1. Go to https://platform.openai.com/signup
2. Create account (free)
3. Add payment method (required but costs ~$0.05 per demo)
4. Go to https://platform.openai.com/api-keys
5. Click "Create new secret key"
6. **Copy the key** (starts with `sk-proj-` or `sk-`)

### Step 4: Add Your API Key
Create a file called `.env` in this folder with this content:
```
OPENAI_API_KEY=sk-proj-paste-your-key-here
```

**Quick way (Mac/Linux):**
```bash
echo "OPENAI_API_KEY=sk-proj-your-key-here" > .env
```

**Quick way (Windows PowerShell):**
```powershell
"OPENAI_API_KEY=sk-proj-your-key-here" | Out-File -FilePath .env -Encoding utf8
```

### Step 5: Test It
```bash
python test_setup.py
```

If you see green checkmarks ✓, you're ready!

### Step 6: Run the Demo! 🎉
```bash
python agent_demo.py
```

Watch the AI agent work its magic!

---

## What You'll See

The agent will:
1. ✓ Solve math problems using its calculator tool
2. ✓ Search for information
3. ✓ Create and read files
4. ✓ Handle complex multi-step tasks
5. ✓ Make autonomous decisions

All without you programming each step!

---

## Try Interactive Mode

After the demo, try:
```bash
python agent_demo.py interactive
```

Then ask it things like:
- "What is 150 times 89?"
- "Get the current time"
- "Write a file called test.txt with a haiku about AI"

---

## Need Help?

### Quick Fixes

**"python not found"**
→ Use `python3` instead of `python`

**"No module named 'openai'"**
→ Run: `pip install -r requirements.txt`

**"API key not found"**
→ Check your .env file exists and has your key

### More Help

- **5-minute guide**: [QUICKSTART.md](QUICKSTART.md)
- **Understand everything**: [BEGINNERS_GUIDE.md](BEGINNERS_GUIDE.md)
- **Present this demo**: [PRESENTATION_GUIDE.md](PRESENTATION_GUIDE.md)
- **Technical details**: [README.md](README.md)

---

## Questions You Might Have

**Q: Will this cost money?**
A: Yes, ~$0.05 per demo run. Very cheap!

**Q: Do I need Azure?**
A: No! This runs completely locally. It only connects to OpenAI's API.

**Q: Is this the same as Azure AI Foundry?**
A: Same concepts! This teaches you the foundation. Azure adds enterprise features.

**Q: Can I break anything?**
A: Nope! It's completely safe to experiment.

**Q: What if I get stuck?**
A: Read [BEGINNERS_GUIDE.md](BEGINNERS_GUIDE.md) - it explains everything!

---

## That's It!

You now have a working AI agent demo.

**Three commands and you're done:**
```bash
pip install -r requirements.txt
echo "OPENAI_API_KEY=your-key" > .env
python agent_demo.py
```

Good luck! 🚀
