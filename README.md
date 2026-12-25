# Cognevance Technologies - Internship Project Submission

## Project Title: Prompt Engineering Playground (Level 1)

### Overview
An interactive web application built with Python, Gradio, and the Google GenAI SDK to experiment with core prompting techniques and adjust LLM generation parameters.

### Key Features
- **Prompt Library:** 15+ pre-built prompt templates covering Zero-Shot, Few-Shot, Chain-of-Thought, Role-Based, Summarization, Code Generation, and Translation.
- **Dynamic Parameter Controls:** Interactive UI controls for Temperature, Max Tokens, Model selection, and System Instructions.
- **Model Output Inspection:** Real-time generation feedback for prompt analysis.

### Technologies & Models Used
- **Language / UI Framework:** Python 3, Gradio
- **LLM SDK:** `google-genai`
- **Models Supported:** `gemini-3.5-flash-lite`, `gemini-2.5-flash`
- **Security:** `python-dotenv` for environment variable handling

### How to Run Locally
1. Clone the repository:
   ```bash
   git clone [link removed]
   cd cognevance_promptPlayground
   ```
2. Install dependencies:
   ```bash
   pip install gradio google-genai python-dotenv
   ```
3. Create a `.env` file with your Gemini API Key:
   ```text
   GEMINI_API_KEY=your_gemini_api_key_here
   ```
4. Run the application:
   ```bash
   python app.py
   ```
Step 2: Push to GitHub
Go to [link removed] and create a Public repository named cognevance_promptPlayground.
Open your terminal in VS Code inside your project directory and run these commands (replace YOUR_USERNAME with your GitHub username):
git init
git add .
git commit -m "Initial commit for Level 1 Prompt Engineering Playground"
git branch -M main
git remote add origin [link removed]
git push -u origin main