# Save this as test_txt2img.py
import torch
from diffusers import StableDiffusionPipeline

# Load the text-to-image model
pipe = StableDiffusionPipeline.from_pretrained(
    "runwayml/stable-diffusion-v1-5",
    torch_dtype=torch.float16
)
pipe = pipe.to("cuda")

# Generate an image from a text prompt
prompt = "a modern interior design with minimalist furniture, bright lighting, wooden flooring with a sofa"
image = pipe(prompt, height=512, width=512).images[0]

# Save the image
image.save("text2img_result2.png")
print("Image generated and saved as text2img_result.png")