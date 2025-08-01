import gradio as gr
from scraper import scrape_facebook_ads

def analyze(url):
    try:
        result = scrape_facebook_ads(url)
        return result
    except Exception as e:
        return f"Error: {str(e)}"

with gr.Blocks() as demo:
    gr.Markdown("# ScraperGPT Pro++")
    url_input = gr.Textbox(label="URL", placeholder="Pega aquí la URL de Facebook Ads Library")
    output = gr.Textbox(label="output")
    submit_btn = gr.Button("Submit")
    submit_btn.click(fn=analyze, inputs=url_input, outputs=output)

demo.launch()
