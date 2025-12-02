import gradio as gr
from tutor_core import get_ai_tutor_response

def create_basic_interface():
    demo = gr.Interface(
        fn=get_ai_tutor_response,
        inputs=gr.Textbox(
            lines=2,
            placeholder="Ask the AI Tutor a question...",
            label="Your Question"
        ),
        outputs=gr.Markdown(label="AI Tutor's Answer"),
        title="🧠 AI Tutor (Basic)",
        description="Ask any question and get a clear explanation.",
        allow_flagging="never",
    )
    return demo

if __name__ == "__main__":
    demo = create_basic_interface()
    demo.launch()