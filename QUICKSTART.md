# 🚀 QUICK START GUIDE - Push to GitHub in 5 Minutes

## Step 1: Create GitHub Repository (2 minutes)

### On GitHub.com:

1. Go to https://github.com/new
2. Enter:
   - **Repository name:** `rag-chatbot-endee`
   - **Description:** `Retrieval-Augmented Generation chatbot using Endee vector database`
   - **Public:** ✓ (checked)
   - **Do NOT initialize** with README/gitignore (we have them)
3. Click **"Create repository"**

---

## Step 2: Push Your Code (3 minutes)

### Copy & Paste in PowerShell:

```powershell
cd "c:\Users\Bhoomika\Documents\endee_lab\rag-chatbot-endee"

# Configure git if not done yet
git config --global user.name "Your Name"
git config --global user.email "your@email.com"

# Add your GitHub repo
git remote add origin https://github.com/YOUR_USERNAME/rag-chatbot-endee.git

# Push to GitHub
git branch -M main
git push -u origin main
```

**⚠️ Replace `YOUR_USERNAME` with your GitHub username!**

---

## Step 3: Verify on GitHub (1 minute)

Visit: `https://github.com/YOUR_USERNAME/rag-chatbot-endee`

You should see:
- ✅ All Python files
- ✅ README.md displayed beautifully
- ✅ .gitignore
- ✅ requirements.txt
- ✅ data/ folder with ai_notes.txt

---

## That's It! 🎉

Your project is now on GitHub and ready for evaluation!

---

## Optional: Test Before Submitting

```powershell
# Create virtual environment
python -m venv venv
venv\Scripts\Activate.ps1

# Install dependencies
pip install -r requirements.txt

# Start Endee (in another PowerShell window)
docker run -d -p 8000:8000 --name endee endee/endee:latest

# Run embedding pipeline
python embed_and_store.py

# Test the chatbot
python rag_chat.py
```

---

## Troubleshooting

### "fatal: remote origin already exists"
```powershell
git remote remove origin
git remote add origin https://github.com/YOUR_USERNAME/rag-chatbot-endee.git
```

### "Authentication failed"
Use GitHub Personal Access Token instead:
```powershell
git remote set-url origin https://YOUR_TOKEN@github.com/YOUR_USERNAME/rag-chatbot-endee.git
```

Get token: https://github.com/settings/tokens (enable `repo` scope)

### "branch 'main' set up to track 'origin/main'"
This is good! It means push was successful.

---

## Final Checklist

- [ ] GitHub repository created (public)
- [ ] Code pushed successfully
- [ ] All files visible on GitHub
- [ ] README looks good
- [ ] No errors in push
- [ ] Ready to submit link by Feb 11

---

**GitHub Repository URL:**  
https://github.com/YOUR_USERNAME/rag-chatbot-endee

**Submit this link for evaluation!** ✅
