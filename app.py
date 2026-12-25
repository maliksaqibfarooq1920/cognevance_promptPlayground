import os
import streamlit as st
from google import genai
from google.genai import types
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Page configuration
st.set_page_config(
    page_title="Prompt Engineering Playground",
    page_icon="⚡",
    layout="wide"
)

st.title("⚡ Prompt Engineering Playground")
st.caption("Experiment with prompting techniques and LLM generation parameters.")

# Initialize Gemini Client
api_key = os.getenv("GEMINI_API_KEY") or st.sidebar.text_input("Enter Gemini API Key:", type="password")

if not api_key:
    st.warning("Please provide a valid Gemini API Key to proceed.")
    st.stop()

client = genai.Client(api_key=api_key)

# ---------------------------------------------------------
# Sidebar Controls
# ---------------------------------------------------------
st.sidebar.header("Configuration Controls")

model_choice = st.sidebar.selectbox(
    "Select Model",
    ["gemini-3.5-flash-lite", "gemini-2.5-flash"]
)

temperature = st.sidebar.slider(
    "Temperature",
    min_value=0.0,
    max_value=2.0,
    value=0.7,
    step=0.1,
    help="Higher values make output more creative; lower values make it more deterministic."
)

max_output_tokens = st.sidebar.number_input(
    "Max Tokens",
    min_value=50,
    max_value=4096,
    value=1024,
    step=50,
    help="Limits the length of the generated response."
)

system_instruction = st.sidebar.text_area(
    "System Instruction / Role",
    value="You are a helpful and precise AI assistant.",
    help="Defines the behavior or persona of the AI model."
)

# ---------------------------------------------------------
# Prompt Library (15+ Tested Techniques / Tasks)
# ---------------------------------------------------------
prompt_library = {
    "Custom / Manual Input": "",
    "[Zero-Shot] Text Summarization": "Summarize the following text into three bullet points:\n\n[Insert text here]",
    "[One-Shot] Sentiment Classification": "Classify the sentiment of the text as Positive, Negative, or Neutral.\n\nExample:\nText: 'The product arrived on time and works great!' -> Sentiment: Positive\n\nText: 'The build quality is poor and it broke after two days.' -> Sentiment:",
    "[Few-Shot] Data Extraction": "Extract names and roles into a JSON format.\n\nText: John is a Manager and Sarah is an Engineer.\nJSON: {\"John\": \"Manager\", \"Sarah\": \"Engineer\"}\n\nText: Alice is a Data Scientist and Bob is a Product Owner.\nJSON: {\"Alice\": \"Data Scientist\", \"Bob\": \"Product Owner\"}\n\nText: Mark is a Technical Writer and Clara is a UX Designer.\nJSON:",
    "[Role-Based] Code Reviewer": "Act as a Senior Python Developer. Review the following code snippet for performance and security risks:\n\n```python\n# Insert code here\n```",
    "[Chain-of-Thought] Math Problem": "Solve the following problem step-by-step before providing the final answer:\n\nRoger has 5 tennis balls. He buys 2 more cans of tennis balls. Each can has 3 tennis balls. How many tennis balls does he have now?",
    "[Translation] English to Spanish": "Translate the following passage into professional Spanish:\n\n'Welcome to our platform. We are dedicated to providing the best AI solution for enterprise workflows.'",
    "[Q&A] Technical Explanation": "Explain the concept of Retrieval-Augmented Generation (RAG) to a high school student using a real-world analogy.",
    "[Summarization] Executive Brief": "Create an executive summary of key takeaways from a meeting context:\n\n[Insert meeting notes]",
    "[Code Generation] Python Function": "Write a Python function to calculate the Fibonacci sequence up to n terms using recursion with memoization.",
    "[Role-Based] Interviewer": "Act as an interviewer for a Prompt Engineer position. Ask me 3 challenging technical questions one by one.",
    "[Chain-of-Thought] Logical Puzzle": "Think step-by-step to solve this puzzle:\n\nA man is looking at a photograph of someone. His friend asks who it is. The man replies, 'Brothers and sisters, I have none. But that man's father is my father's son.' Who is in the photograph?",
    "[Data Formatting] CSV Generator": "Convert the following information into a properly formatted CSV table:\n\nAlice, 28, Developer, New York\nBob, 34, Designer, London\nCharlie, 22, Intern, Berlin",
    "[Translation] Idiomatic Adaptation": "Translate the idiom 'Break a leg' into French and explain its cultural context and meaning.",
    "[Safety / Guardrails] Out-of-Scope Filter": "If the request is unrelated to technology or computer science, reply with 'Out of scope'. Otherwise, answer the query:\n\nQuery: How do I cook spaghetti carbonara?",
    "[Code Generation] SQL Query": "Write a SQL query to find the top 5 highest-paid employees in each department from an 'employees' table."
}

# ---------------------------------------------------------
# Main Interface Layout
# ---------------------------------------------------------
col1, col2 = st.columns([1, 1])

with col1:
    st.subheader("Prompt Input")
    
    selected_prompt_key = st.selectbox("Select from Prompt Library:", list(prompt_library.keys()))
    
    default_prompt_value = prompt_library[selected_prompt_key]
    user_prompt = st.text_area("Edit or enter your prompt:", value=default_prompt_value, height=300)
    
    run_button = st.button("🚀 Generate Response", type="primary")

with col2:
    st.subheader("Model Output")
    
    if run_button:
        if not user_prompt.strip():
            st.error("Please enter a prompt before generating.")
        else:
            with st.spinner("Generating response..."):
                try:
                    config = types.GenerateContentConfig(
                        temperature=temperature,
                        max_output_tokens=max_output_tokens,
                        system_instruction=system_instruction
                    )
                    
                    response = client.models.generate_content(
                        model=model_choice,
                        contents=user_prompt,
                        config=config
                    )
                    
                    st.markdown(response.text)
                    
                    st.divider()
                    st.json({
                        "model": model_choice,
                        "temperature": temperature,
                        "max_tokens": max_output_tokens,
                        "system_instruction": system_instruction
                    })
                    
                except Exception as e:
                    st.error(f"An error occurred: {str(e)}")
    else:
        st.info("Select a prompt style or write your own, then click 'Generate Response'.")