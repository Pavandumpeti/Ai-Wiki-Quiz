# 📤 How to Push Your Code to GitHub

## **Option 1: Push to Your Own GitHub Repository (Recommended)**

### **Step 1: Create a new repository on GitHub**
1. Go to https://github.com/new
2. Create repository name: `AI_WIKI-QUIZ-GENERATOR` (or any name)
3. Leave it empty (do NOT initialize with README)
4. Click "Create repository"

### **Step 2: Change the remote URL**
```powershell
cd d:\Mern-Project\DeepKlarity-assginment\AI_WIKI-QUIZ-GENERATOR

# Replace YOUR_USERNAME with your GitHub username
git remote set-url origin https://github.com/YOUR_USERNAME/AI_WIKI-QUIZ-GENERATOR.git
```

### **Step 3: Push your code**
```powershell
git push -u origin main
```

---

## **Option 2: Fork the Original Repository**

### **Step 1: Fork on GitHub**
1. Go to https://github.com/shubhoo3/AI_WIKI-QUIZ-GENERATOR
2. Click "Fork" button (top right)
3. GitHub creates a copy under your account

### **Step 2: Update remote URL**
```powershell
# Replace YOUR_USERNAME with your GitHub username
git remote set-url origin https://github.com/YOUR_USERNAME/AI_WIKI-QUIZ-GENERATOR.git
```

### **Step 3: Push your code**
```powershell
git push -u origin main
```

### **Step 4: (Optional) Create Pull Request**
- Go to your forked repo on GitHub
- Click "Pull requests"
- Click "New pull request"
- This sends your changes back to the original repo for review

---

## **Option 3: Create a Completely New Repository**

If you want to start fresh with your own complete project:

```powershell
# Initialize new git repository
cd d:\Mern-Project\DeepKlarity-assginment\AI_WIKI-QUIZ-GENERATOR
git init

# Remove old origin
git remote remove origin

# Add new remote
git remote add origin https://github.com/YOUR_USERNAME/YOUR_REPO_NAME.git

# Create initial commit
git add .
git commit -m "Initial commit: Wiki Quiz Generator with SQLite"

# Push to GitHub
git push -u origin main
```

---

## **What Gets Pushed**

Your repository will include:

### **Backend Files**
```
backend/
  ├── main.py ✅ (Updated with SQLite)
  ├── main_sqlite.py ✅ (New SQLite version)
  ├── db_sqlite.py ✅ (New SQLite database module)
  ├── setup_db.py ✅ (MySQL setup helper)
  ├── test_gemini.py
  ├── requirements.txt
  ├── quiz_database.db ⚠️ (Should be ignored in .gitignore)
  └── myenv/ ⚠️ (Virtual environment - should be ignored)
```

### **Frontend Files**
```
frontend/
  ├── src/
  │   ├── App.js ✅
  │   ├── App.css ✅
  │   ├── index.js ✅
  │   └── index.css ✅
  ├── public/
  │   ├── index.html ✅
  │   ├── manifest.json ✅
  │   └── robots.txt ✅
  ├── package.json ✅
  └── node_modules/ ⚠️ (Should be ignored in .gitignore)
```

### **Root Files**
```
├── README.md ✅
├── MYSQL_SETUP.md ✅
└── .gitignore ✅ (Should ignore venv, node_modules, .db files)
```

---

## **Create/Update .gitignore**

Make sure you have a `.gitignore` file:

```
# Python
__pycache__/
*.py[cod]
*$py.class
*.so
.Python
env/
venv/
ENV/
myenv/
.venv

# Node
node_modules/
npm-debug.log
yarn-error.log
.npm

# Database
*.db
*.sqlite
*.sqlite3

# IDE
.vscode/
.idea/
*.swp
*.swo
*~

# OS
.DS_Store
Thumbs.db

# Environment
.env
.env.local
```

**Add to git:**
```powershell
# Add .gitignore
git add .gitignore
git commit -m "Add .gitignore to exclude dependencies and environment files"
git push
```

---

## **Troubleshooting**

### **Error: Permission denied (publickey)**
You need to set up SSH keys:
1. Go to https://github.com/settings/keys
2. Generate SSH key
3. Add to GitHub
4. Use SSH URL instead: `git@github.com:YOUR_USERNAME/REPO.git`

### **Error: Authentication failed**
1. Use Personal Access Token instead of password
2. Go to https://github.com/settings/tokens
3. Create new token with `repo` permission
4. Use token as password when pushing

### **Error: Cannot push to origin**
Check your permissions:
```powershell
git remote -v
# Should show YOUR_USERNAME, not shubhoo3
```

---

## **Quick Commands Summary**

```powershell
# 1. Check status
git status

# 2. View commit history
git log --oneline

# 3. Add all changes
git add .

# 4. Commit changes
git commit -m "Your message"

# 5. Push to GitHub
git push origin main

# 6. Pull latest changes
git pull origin main

# 7. Create new branch
git checkout -b feature-name

# 8. Switch branch
git checkout main
```

---

## **After Pushing to GitHub**

### **Share your repository**
- Copy the repo link
- Share with team members
- URL: `https://github.com/YOUR_USERNAME/AI_WIKI-QUIZ-GENERATOR`

### **Continue Development**
```powershell
# Make changes
# ... edit files ...

# Commit and push
git add .
git commit -m "Feature: Add new feature description"
git push origin main
```

### **Collaborate**
- Add collaborators in GitHub Settings
- They can then push changes directly
- Or use pull requests for code review

---

## **Next Steps**

1. ✅ Create your own GitHub repository
2. ✅ Update remote URL
3. ✅ Push code: `git push -u origin main`
4. ✅ Share repository link
5. ✅ Add collaborators if needed

Your project is now safely backed up and shareable on GitHub! 🎉
