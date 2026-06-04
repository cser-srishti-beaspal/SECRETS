# GitHub Secrets Demonstration Project

This is a bare-minimum project designed to illustrate how to store, access, and use secrets securely using **GitHub Secrets** and **GitHub Actions**.

---

## How It Works

1. **GitHub Secrets Storage**: Sensitive information (like API tokens, passwords, keys) is stored securely in your GitHub repository settings.
2. **Accessing Secrets**: The GitHub Actions workflow (`.github/workflows/verify-secrets.yml`) retrieves the secret securely and injects it as an environment variable (`MY_SECRET_TOKEN`) only for the duration of the job run.
3. **Execution**: The script `main.py` reads the environment variable and processes it.
4. **Log Masking**: If a secret is accidentally or intentionally printed to the logs, GitHub Actions automatically detects it and masks it as `***` to prevent exposure.

---

## Step-by-Step Setup Guide

To run this illustration, follow these steps:

### Step 1: Add the Secret to GitHub
1. Go to your repository page on GitHub.
2. Click on the **Settings** tab (gear icon at the top of the repository page).
3. In the left sidebar, expand **Secrets and variables** and click on **Actions**.
4. Click on the green **New repository secret** button.
5. Fill in the details:
   - **Name**: `MY_SECRET_TOKEN`
   - **Secret**: Enter any value you want to test (e.g., `MySuperSecretTokenValue123!`).
6. Click **Add secret**.

### Step 2: Push the Code to GitHub
Push these files to your repository's `main` branch. This will automatically trigger the GitHub Actions workflow.

```bash
git init
git add .
git commit -m "Initialize project for GitHub Secrets demo"
git branch -M main
git remote add origin <your-github-repo-url>
git push -u origin main
```

### Step 3: Run and Verify the Action
1. Go to the **Actions** tab on GitHub.
2. Under the workflow list on the left, click **Verify GitHub Secrets**.
3. If you want to trigger it manually, click the **Run workflow** dropdown on the right and select **Run workflow**.
4. Click on the running job (`run-verification`).
5. Open the **Run Python Verification Script** step.
6. Observe the output:
   - It will successfully detect the token.
   - It will print the exact length of the token (proving it was read correctly).
   - In the line showing `Direct print: ***`, the actual value is replaced by asterisks (`***`), illustrating GitHub's automatic log masking feature.
