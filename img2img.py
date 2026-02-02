# Save this as img2img.py
import torch
from diffusers import StableDiffusionImg2ImgPipeline
from PIL import Image
import argparse

def modify_image(input_image_path, prompt, output_path="modified_image.png", strength=0.75):
    # Load the image-to-image model
    pipe = StableDiffusionImg2ImgPipeline.from_pretrained(
        "runwayml/stable-diffusion-v1-5",
        torch_dtype=torch.float16
    )
    pipe = pipe.to("cuda")
    
    # Load the initial image
    init_image = Image.open(input_image_path).convert("RGB")
    
    # Resize to appropriate dimensions (must be multiples of 8)
    width, height = init_image.size
    width = (width // 8) * 8
    height = (height // 8) * 8
    init_image = init_image.resize((width, height))
    
    print(f"Processing image with prompt: '{prompt}'")
    
    # Generate the modified image
    result = pipe(
        prompt=prompt,
        image=init_image,
        strength=strength,  # Controls how much to transform the image (0-1)
        guidance_scale=7.5  # Controls how closely to follow the prompt
    )
    
    # Save the result
    result.images[0].save(output_path)
    print(f"Modified image saved to {output_path}")
    
    return output_path

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Modify an interior design image based on a text prompt")
    parser.add_argument("--image", type=str, required=True, help="Path to the input image")
    parser.add_argument("--prompt", type=str, required=True, help="Text prompt describing the desired changes")
    parser.add_argument("--output", type=str, default="modified_image.png", help="Path to save the output image")
    parser.add_argument("--strength", type=float, default=0.75, help="Strength of transformation (0.0 to 1.0)")
    
    args = parser.parse_args()
    
    modify_image(args.image, args.prompt, args.output, args.strength)

