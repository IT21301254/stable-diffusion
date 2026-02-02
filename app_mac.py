from flask import Flask, request, jsonify
import torch
from diffusers import StableDiffusionImg2ImgPipeline
from PIL import Image
import base64
import os
from io import BytesIO
from datetime import datetime
from flask_cors import CORS

app = Flask(__name__)
CORS(app)  # Enable CORS for all routes

# Detect device (MPS for Apple Silicon, CPU for Intel Mac)
if torch.backends.mps.is_available():
    device = "mps"
    dtype = torch.float32
    print("Using Apple Silicon GPU (MPS)")
elif torch.cuda.is_available():
    device = "cuda"
    dtype = torch.float16
    print("Using NVIDIA GPU (CUDA)")
else:
    device = "cpu"
    dtype = torch.float32
    print("Using CPU (this will be slower)")

# Load the model (this will take some time when the server first starts)
print(f"Loading model on {device}...")
pipe = StableDiffusionImg2ImgPipeline.from_pretrained(
    "runwayml/stable-diffusion-v1-5",
    torch_dtype=dtype
)
pipe = pipe.to(device)
print("Model loaded successfully!")

@app.route('/generate', methods=['POST'])
def generate_design():
    try:
        data = request.json
        
        # Extract data from request
        image_data = data.get('image')
        prompt = data.get('prompt', '')
        color_tone = data.get('color_tone', '')
        furniture = data.get('furniture', '')
        
        # Combine the prompts
        full_prompt = f"Please redesign this image with following change. You should change the give image accoording to the following user's input.Interior design in side walls as {color_tone} color tone, with {furniture} and {prompt}"
        full_prompt = full_prompt.strip().replace("  ", " ")
        
        print(f"Processing image with prompt: '{full_prompt}'")
        
        # Clean up the base64 image data
        if image_data.startswith('data:'):
            # Extract the base64 part if it's a data URL
            image_data = image_data.split(',')[1]
        
        # Decode base64 to image
        image_bytes = base64.b64decode(image_data)
        init_image = Image.open(BytesIO(image_bytes)).convert("RGB")
        
        # Resize image to a size that's compatible with Stable Diffusion
        width, height = init_image.size
        # Make dimensions multiples of 8
        width = (width // 8) * 8
        height = (height // 8) * 8
        init_image = init_image.resize((width, height))
        
        # Generate the image
        output_image = pipe(
            prompt=full_prompt,
            image=init_image,
            strength=0.80,  # How much to transform the image
            guidance_scale=7.5,  # How strictly to follow the prompt
            num_inference_steps=30  # More steps = higher quality but slower
        ).images[0]
        
        # Save the image to disk
        save_directory = "generated_images"
        os.makedirs(save_directory, exist_ok=True)
        
        # Create a unique filename using timestamp
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        filename = f"{save_directory}/generated_{timestamp}.png"
        
        # Save the image
        output_image.save(filename)
        print(f"Image saved to {filename}")
        
        # Convert the output image to base64
        buffered = BytesIO()
        output_image.save(buffered, format="PNG")
        img_str = base64.b64encode(buffered.getvalue()).decode()
        
        # Log the first 50 characters of the base64 string for debugging
        print(f"Returning base64 image (first 50 chars): {img_str[:50]}...")
        
        return jsonify({
            'image': img_str,
            'prompt': full_prompt
        })
        
    except Exception as e:
        print(f"Error: {str(e)}")
        return jsonify({'error': str(e)}), 500

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
