import sys
import os
import gradio as gr

# Setup path to import your modules
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "src")))

from ecom_opt.main import run_optimizer  # Your CrewAI logic
from mll.price_model import predict_price  # Your ML price predictor

def process_full(url):
    try:
        # CrewAI optimization
        optimization_result = run_optimizer(url)

        # Mock price estimate input (e.g., extract $55 as base price from somewhere)
        base_price = 55  # You can dynamically extract from content later
        category = "Eco Products"
        predicted_price = predict_price(base_price, category)

        return f"""🎯 **CrewAI Optimization Report**:\n\n{optimization_result}\n\n💸 **Predicted Price for ${base_price} in '{category}'**: ${predicted_price:.2f}"""
    except Exception as e:
        return f"❌ Error: {e}"

with gr.Blocks(title="E-Commerce Store Optimizer", theme=gr.themes.Soft()) as demo:
    gr.Markdown(
        """
        <div style="text-align: center;">
        <h1 style="color: #6666cc;">🛍️ E-Commerce Store Optimizer</h1>
        <p style="font-size: 16px; color: #444;">Powered by <strong>CrewAI</strong> and ML-driven pricing, this tool audits your store and recommends smart strategies. Just enter a product or website URL to begin!</p>
        </div>
        """,
        elem_id="title"
    )

    with gr.Row():
        with gr.Column(scale=4):
            url_input = gr.Textbox(
                label="🔗 E-Commerce Website or Product URL",
                placeholder="https://example.com",
                container=True
            )
            submit_btn = gr.Button("🚀 Optimize Now", elem_id="submit-button")

        with gr.Column(scale=6):
            result_output = gr.Textbox(
                label="📊 Optimization & Price Prediction Report",
                lines=30,
                show_copy_button=True,
                interactive=False
            )

    submit_btn.click(fn=process_full, inputs=url_input, outputs=result_output)

demo.launch(server_name="127.0.0.1", server_port=7890)

