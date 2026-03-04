import gradio as gr
from src.rag_agent import generate_answer

def chat(message, history):
    response = generate_answer(message)
    history.append((message, response))
    return history, history

with gr.Blocks() as demo:
    gr.Markdown("# AI Document Assistant")

    chatbot = gr.Chatbot()
    msg = gr.Textbox(placeholder="Ask a question about the documents")
    clear = gr.Button("Clear")

    msg.submit(chat, [msg, chatbot], [chatbot, chatbot])
    clear.click(lambda: None, None, chatbot, queue=False)

demo.launch()