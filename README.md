# CVI_Participant_Engagement_NLP
Scrap qualitative participant engagement records via CVG Participant Case Note .csv file from CommCare system. Use AI tools to code engagement as categorical types. Inquiry correlations between timeliness, engagement type, and frequency of "positive" interactions to Risk and Need score reductions.


# Local Development Setup

This guide explains how to configure the **CVI Participant Engagement NLP** project on a new computer.

The project uses Python 3, Git, GitHub, and Visual Studio Code. Each computer maintains its own Python virtual environment, while source code and project documentation are synchronized through GitHub.

## Prerequisites

Ensure the following are installed:

- Git
- Python 3
- Visual Studio Code
- Ubuntu/Linux terminal (or WSL on Windows)

Verify the installations:

```bash
git --version
python3 --version
code --version
```

If the `code` command is unavailable, open the project folder through VS Code manually or configure the VS Code command-line launcher.

## Step 1 — Clone the GitHub Repository

Navigate to the directory where you want to store your projects:

```bash
cd ~/Projects
```

Clone the existing repository:

```bash
git clone https://github.com/branyawn/CVI_Participant_Engagement_NLP.git cvi-nlp
```

Enter the project directory:

```bash
cd cvi-nlp
```

Cloning automatically creates the local Git repository, downloads tracked files, and configures the remote connection named `origin`.

**Note:** Do not run `git init` or `git remote add origin` after cloning. Those steps are already handled by `git clone`.

## Step 2 — Open the Project in VS Code

From the project root:

```bash
code .
```

The period (`.`) represents the current directory.

To open an individual file:

```bash
code README.md
```

To view hidden files, including `.gitignore`:

```bash
ls -la
```

## Step 3 — Verify Git Configuration

Check the repository status:

```bash
git status
```

Verify the remote connection:

```bash
git remote -v
```

Confirm the active branch:

```bash
git branch --show-current
```

Expected configuration:

- Branch: `main`
- Remote: `origin`
- Repository: `branyawn/CVI_Participant_Engagement_NLP`

## Step 4 — Confirm the Project Structure

The project is organized around:

```text
cvi-nlp/
├── data/
│   ├── synthetic/       # Fictional test data
│   └── private/         # Local-only data (never commit)
├── outputs/             # Generated reports
├── src/                 # Python source code
├── tests/               # Automated tests
├── .gitignore
├── README.md
└── requirements.txt     # Added when external packages are needed
```

Git does not track empty directories, so some directories may not exist immediately after cloning.

Create any missing directories:

```bash
mkdir -p src tests data/synthetic data/private outputs
```

## Step 5 — Install Python Virtual Environment Support

Check your installed Python version:

```bash
python3 --version
```

On Ubuntu/Debian, install the virtual-environment support package when necessary:

```bash
sudo apt update
sudo apt install python3-venv
```

For systems where the default interpreter is Python 3.14 and the generic package does not provide the required support:

```bash
sudo apt install python3.14-venv
```

Use the version-specific package corresponding to your installed Python version.

If virtual-environment creation fails with an `ensurepip is not available` error, this package is typically the missing dependency.

## Step 6 — Create the Virtual Environment

From the project root:

```bash
cd ~/Projects/cvi-nlp
python3 -m venv .venv
```

This creates a local `.venv` directory containing an isolated Python environment.

**Do not commit `.venv` to GitHub.** Each computer should create its own environment.

If a previous creation attempt failed and left an incomplete `.venv`, verify that you are in the project root, then recreate it:

```bash
rm -rf .venv
python3 -m venv .venv
```

Only remove `.venv` if it is the project's disposable virtual-environment directory.

## Step 7 — Activate and Verify the Environment

On Ubuntu/Linux or a Bash-based WSL terminal:

```bash
source .venv/bin/activate
```

Your terminal prompt should now begin with:

```text
(.venv)
```

Verify the active Python interpreter:

```bash
which python
python --version
python -m pip --version
```

The interpreter path should point to:

```text
~/Projects/cvi-nlp/.venv/bin/python
```

To exit the environment:

```bash
deactivate
```

Whenever you open a new terminal session, reactivate the environment before running project scripts.

## Step 8 — Install Project Dependencies

If the repository contains a `requirements.txt` file, install its packages into the activated environment:

```bash
python -m pip install -r requirements.txt
```

If `requirements.txt` has not been created yet, skip this step. The initial project can use Python's standard library without installing additional packages.

As the project develops, dependencies will be documented so the same application can run on multiple machines.

## Step 9 — Verify `.gitignore`

The repository's `.gitignore` should exclude local private data, generated files, virtual environments, and secrets.

Recommended rules:

```gitignore
# Private data and generated outputs
data/private/
outputs/

# Ignore CSV datasets by default
*.csv

# Permit fictional sample datasets
!data/synthetic/*.csv

# Python temporary files
__pycache__/
*.py[cod]
.pytest_cache/

# Virtual environments
.venv/
venv/

# Environment variables and credentials
.env
.env.*
!.env.example

# Editor and operating system files
.vscode/
.DS_Store
Thumbs.db
```

Verify the ignore behavior:

```bash
git check-ignore -v .venv/
git check-ignore -v data/private/case_notes.csv
```

**Data protection:** Actual CVG participant case notes and RNR datasets must not be committed to the public GitHub repository. Use synthetic records for development and testing. Real participant data should only be accessed through an authorized, appropriately secured workflow.

A `.gitignore` prevents ordinary accidental staging of untracked matching files, but it is not a security control and does not protect files already tracked by Git.

## Step 10 — Run the Python Application

Once `src/main.py` exists, activate your virtual environment and run:

```bash
python src/main.py
```

During early development, use the VS Code integrated terminal to inspect errors and debug the program.

## Step 11 — Synchronize Work Between Computers

Before beginning work on either computer:

```bash
cd ~/Projects/cvi-nlp
git pull --ff-only origin main
source .venv/bin/activate
```

After completing a development milestone:

```bash
git status
git add <specific-files>
git diff --cached
git commit -m "feat: describe completed work"
git push origin main
```

Replace `<specific-files>` with the actual source or documentation paths.

Review `git diff --cached` before every commit to ensure no private data or secrets are included.

On the other computer, run:

```bash
git pull --ff-only origin main
```

Always push completed work before switching machines to avoid conflicting local changes.

## Final Setup Checklist

- [ ] Git, Python 3 and VS Code are installed.
- [ ] Repository is cloned to `~/Projects/cvi-nlp`.
- [ ] Git remote points to the correct GitHub repository.
- [ ] Active branch is `main`.
- [ ] Required project directories exist.
- [ ] Python virtual environment is created.
- [ ] `.venv` activates successfully.
- [ ] Python and pip execute from the virtual environment.
- [ ] Dependencies are installed if required.
- [ ] `.gitignore` protects local datasets and configuration.
- [ ] Project source code runs successfully once available.
- [ ] Git working tree is clean after setup.

---

**Development convention:** This is a single-developer learning project using the `main` branch. Development proceeds through small, descriptive commits, with emphasis on Python fundamentals, reproducible data processing, testing, and responsible AI-assisted development.