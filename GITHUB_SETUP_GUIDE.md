# 🚀 How to Get This on GitHub — Step by Step

Follow these steps exactly. It takes about 10 minutes total.

---

## Step 1 — Create a GitHub account

1. Go to **https://github.com**
2. Click **Sign up**
3. Enter your email: `jaydenadenusi1@gmail.com`
4. Choose a username — recommendation: **`jayden-adenusi`**
5. Complete email verification

---

## Step 2 — Create the repository

1. Once logged in, click the **+** icon (top right) → **New repository**
2. Fill in:
   - **Repository name:** `qa-portfolio`
   - **Description:** `QA Automation Portfolio — Selenium, Playwright, BDD/Cucumber, Postman API, JMeter | ISTQB Certified`
   - **Visibility:** ✅ Public (must be public so recruiters can see it)
   - **Do NOT** tick "Add a README file" (we already have one)
3. Click **Create repository**

---

## Step 3 — Install Git on your computer

**Windows:**
- Download from: https://git-scm.com/download/win
- Install with default settings
- Open **Git Bash** after installation

**Mac:**
- Open Terminal and type: `git --version`
- If not installed, it will prompt you to install it

---

## Step 4 — Upload the portfolio

Open **Git Bash** (Windows) or **Terminal** (Mac) and run these commands one by one:

```bash
# 1. Navigate to where you saved the qa-portfolio folder
#    (adjust the path to wherever you unzipped it)
cd ~/Downloads/qa-portfolio

# 2. Set up your Git identity (one-time setup)
git config --global user.name "Jayden Adenusi"
git config --global user.email "jaydenadenusi1@gmail.com"

# 3. Initialise the repository
git init

# 4. Add all files
git add .

# 5. Make your first commit
git commit -m "Initial commit — QA automation portfolio: Selenium, Playwright, BDD, Postman, JMeter"

# 6. Connect to GitHub (replace YOUR_USERNAME if different)
git remote add origin https://github.com/jayden-adenusi/qa-portfolio.git

# 7. Push to GitHub
git branch -M main
git push -u origin main
```

When prompted for a password, use a **Personal Access Token** (not your GitHub password):
- Go to GitHub → Settings → Developer Settings → Personal Access Tokens → Tokens (classic)
- Click **Generate new token** → tick `repo` scope → copy the token
- Paste it as your password

---

## Step 5 — Verify it's live

1. Go to: **https://github.com/jayden-adenusi/qa-portfolio**
2. You should see your README displayed beautifully with all sections
3. The CI badge will activate once the GitHub Actions workflow runs

---

## Step 6 — Add the link to your CV

Your portfolio URL will be:
```
https://github.com/jayden-adenusi/qa-portfolio
```

Add this to your CV header contact line, right next to your LinkedIn link.

---

## Step 7 — Pin the repo on your GitHub profile (optional but recommended)

1. Go to your GitHub profile: **https://github.com/jayden-adenusi**
2. Click **Customize your profile**
3. Pin `qa-portfolio` so it's the first thing recruiters see

---

## ✅ Checklist

- [ ] GitHub account created
- [ ] Repository created as **Public**
- [ ] All files pushed successfully
- [ ] README displays correctly on the repo page
- [ ] Portfolio URL added to CV
- [ ] Portfolio URL added to LinkedIn profile (About section)

---

## 🆘 Common issues

| Problem | Fix |
|---|---|
| `git: command not found` | Install Git (Step 3) |
| `remote origin already exists` | Run `git remote remove origin` then retry Step 6 |
| Authentication failed | Use a Personal Access Token, not your password |
| Files not showing | Run `git status` to check what's staged |
