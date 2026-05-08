# LangChain Gemini Chatbot

A simple Streamlit chat app that uses LangChain with Google's Gemini model.

## Setup

1. Create and activate a virtual environment:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

2. Install dependencies:

```bash
pip install -r requirements.txt
```

3. Create a `.env` file:

```bash
cp .env.example .env
```

4. Add your Gemini API key to `.env`:

```bash
GEMINI_API_KEY=your_actual_api_key_here
```

## Run The App

```bash
streamlit run app.py
```

## Connect To GitHub

After creating an empty GitHub repository, run these commands from this folder:

```bash
git init
git add .
git commit -m "Initial commit"
git branch -M main
git remote add origin https://github.com/YOUR-USERNAME/YOUR-REPO-NAME.git
git push -u origin main
```

Do not commit your `.env` file. It contains your private API key and is ignored by `.gitignore`.
