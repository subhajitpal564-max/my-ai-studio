
import gradio as gr

def generate_image(prompt):
   # এখানে তোমার Image AI model-এর code থাকবে
   return None

def generate_video(image):
   # এখানে তোমার Video AI model-এর code থাকবে
   return None

with gr.Blocks(title="My AI Studio") as app:

   gr.Markdown("# 🎨 My AI Studio")
   gr.Markdown("AI Image & Video Generator")

   with gr.Tab("🖼️ Image Generator"):
       prompt = gr.Textbox(
           label="Describe your image"
       )
       image_btn = gr.Button("Generate Image")
       image_output = gr.Image()

       image_btn.click(
           generate_image,
           inputs=prompt,
           outputs=image_output
       )

   with gr.Tab("🎬 Image → Video"):
       image_input = gr.Image(
           type="pil",
           label="Upload Image"
       )
       video_btn = gr.Button("Generate Video")
       video_output = gr.Video()

       video_btn.click(
           generate_video,
           inputs=image_input,
           outputs=video_output
       )

app.launch()
