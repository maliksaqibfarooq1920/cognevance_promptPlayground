
import os
import gradio as gr
from google import genai
from google.genai import types
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Initialize Gemini Client
api_key = os.getenv("GEMINI_API_KEY")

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

def generate_response(user_prompt, model_choice, temperature, max_tokens, system_instruction):
    if not api_key:
        return "Error: GEMINI_API_KEY is not set in your .env file."
    if not user_prompt.strip():
        return "Please enter a prompt."
    
    try:
        client = genai.Client(api_key=api_key)
        config = types.GenerateContentConfig(
            temperature=temperature,
            max_output_tokens=int(max_tokens),
            system_instruction=system_instruction
        )
        response = client.models.generate_content(
            model=model_choice,
            contents=user_prompt,
            config=config
        )
        return response.text
    except Exception as e:
        return f"An error occurred: {str(e)}"

def load_template(prompt_key):
    return prompt_library.get(prompt_key, "")

with gr.Blocks(title="Prompt Engineering Playground") as demo:
    gr.Markdown("# ⚡ Prompt Engineering Playground")
    gr.Markdown("Experiment with prompting techniques and LLM generation parameters.")
    
    with gr.Row():
        with gr.Column():
            model_choice = gr.Dropdown(
    choices=["gemini-3.5-flash-lite", "gemini-2.5-flash"], 
    value="gemini-3.5-flash-lite", 
    label="Select Model"
)
            temperature = gr.Slider(minimum=0.0, maximum=2.0, value=0.7, step=0.1, label="Temperature")
            max_tokens = gr.Number(value=1024, label="Max Tokens")
            system_instruction = gr.Textbox(value="You are a helpful and precise AI assistant.", label="System Instruction / Role", lines=2)
            
            prompt_select = gr.Dropdown(choices=list(prompt_library.keys()), value="Custom / Manual Input", label="Select from Prompt Library")
            prompt_input = gr.Textbox(label="Prompt Input", lines=8)
            
            prompt_select.change(fn=load_template, inputs=prompt_select, outputs=prompt_input)
            
            submit_btn = gr.Button("🚀 Generate Response", variant="primary")
            
        with gr.Column():
            output_text = gr.Textbox(label="Model Response", lines=18)
            
    submit_btn.click(
        fn=generate_response,
        inputs=[prompt_input, model_choice, temperature, max_tokens, system_instruction],
        outputs=output_text
    )

if __name__ == "__main__":
    demo.launch()