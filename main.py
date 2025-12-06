import os
import gradio as gr
from openai import OpenAI
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Initialize OpenAI client
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))


def correct_grammar(text, show_explanations=True):
    """
    Corrects grammar in the given text using OpenAI API.
    
    Args:
        text: The text to correct
        show_explanations: Whether to include explanations for corrections
    
    Returns:
        Corrected text with optional explanations
    """
    if not text or not text.strip():
        return "Please enter some text to correct."
    
    if not client.api_key:
        return "Error: OpenAI API key not found. Please set OPENAI_API_KEY in your .env file."
    
    try:
        # Create a prompt for grammar correction
        if show_explanations:
            prompt = f"""Please correct the grammar, spelling, and punctuation in the following text. 
After providing the corrected version, explain the key changes you made.

Original text:
{text}

Provide your response in this format:
CORRECTED TEXT:
[corrected text here]

EXPLANATIONS:
[explanations of key changes here]"""
        else:
            prompt = f"""Please correct the grammar, spelling, and punctuation in the following text. 
Return only the corrected text without any additional explanations.

Text to correct:
{text}"""
        
        # Call OpenAI API
        response = client.chat.completions.create(
            model="gpt-3.5-turbo",
            messages=[
                {"role": "system", "content": "You are a helpful English grammar teacher and corrector. You correct grammar, spelling, and punctuation errors while maintaining the original meaning and style."},
                {"role": "user", "content": prompt}
            ],
            temperature=0.3,
            max_tokens=1000
        )
        
        # Extract the response
        corrected_text = response.choices[0].message.content.strip()
        return corrected_text
    
    except Exception as e:
        return f"Error occurred: {str(e)}"


def create_interface():
    """Create and launch the Gradio interface."""
    
    with gr.Blocks(title="English Grammar Corrector") as demo:

        gr.Markdown(
            """
            # 📝 English Grammar Corrector Chatbot
            
            Enter your text below and get instant grammar corrections with explanations!
            """
        )
        
        with gr.Row():
            with gr.Column():
                text_input = gr.Textbox(
                    label="Enter your text",
                    placeholder="Type or paste your text here...",
                    lines=10,
                    max_lines=20
                )
                
                show_explanations = gr.Checkbox(
                    label="Show explanations",
                    value=True,
                    info="Include explanations for the corrections made"
                )
                
                correct_btn = gr.Button("Correct Grammar", variant="primary", size="lg")
            
            with gr.Column():
                output = gr.Textbox(
                    label="Corrected Text",
                    lines=10,
                    max_lines=20,
                    interactive=False
                )
        
        # Examples
        gr.Markdown("### Examples")
        examples = gr.Examples(
            examples=[
                ["i goes to the store yesterday and buyed some apple."],
                ["She dont like coffee, but he do."],
                ["The book who I read was very interesting."],
            ],
            inputs=text_input
        )
        
        # Footer
        gr.Markdown(
            """
            ---
            **Tips:**
            - Check the "Show explanations" box to understand why corrections were made
            - You can paste longer texts for correction
            - The tool maintains your original meaning while fixing grammar errors
            """
        )
        
        # Connect the button to the function
        correct_btn.click(
            fn=correct_grammar,
            inputs=[text_input, show_explanations],
            outputs=output
        )
        
        # Also allow Enter key to submit
        text_input.submit(
            fn=correct_grammar,
            inputs=[text_input, show_explanations],
            outputs=output
        )
    
    return demo


if __name__ == "__main__":
    demo = create_interface()
    demo.launch(share=True, server_name="127.0.0.1", server_port=7860)
