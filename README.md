# ✉️ Cover Letter Generator
 
Paste a job description and your resume bullet points — get a tailored, non-generic cover letter in seconds. Powered by Claude. Built with Python + Flask.
 
![Python](https://img.shields.io/badge/Python-3.9+-blue) ![Flask](https://img.shields.io/badge/Flask-3.0-lightgrey) ![Claude](https://img.shields.io/badge/Powered%20by-Claude-blue)
 
## Features
 
- Two-column workspace: inputs on the left, letter on the right
- Three tone options: Professional, Conversational, or Concise
- Claude picks the most relevant bullets and matches them to job requirements
- Word count display
- One-click copy to clipboard
- Regenerate button for a fresh take
## Demo
 
![screenshot placeholder](https://via.placeholder.com/700x400?text=Add+a+screenshot+here)
 
## Getting Started
 
### 1. Clone the repo
 
```bash
git clone https://github.com/YOUR_USERNAME/cover-letter-generator.git
cd cover-letter-generator
```
 
### 2. Create a virtual environment
 
```bash
python -m venv venv
source venv/bin/activate      # On Windows: venv\Scripts\activate
```
 
### 3. Install dependencies
 
```bash
pip install -r requirements.txt
```
 
### 4. Set your API key
 
```bash
cp .env.example .env
```
 
Edit `.env` with your [Anthropic API key](https://console.anthropic.com/):
 
```
ANTHROPIC_API_KEY=your_api_key_here
```
 
### 5. Run
 
```bash
python app.py
```
 
Open [http://localhost:5000](http://localhost:5000).
 
## Project Structure
 
```
cover-letter-generator/
├── app.py              # Flask backend + Claude API call
├── templates/
│   └── index.html      # Two-column UI
├── requirements.txt
├── .env.example
├── .gitignore
└── README.md
```
 
## How It Works
 
1. User pastes a job description and resume bullets, picks a tone
2. Flask sends a structured prompt to Claude with clear writing instructions
3. Claude returns a tailored cover letter (no generic openers, no fluff)
4. The output renders instantly in the right panel with copy support
## License
 
MIT
