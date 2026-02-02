# Stable Diffusion API Setup Guide for Mac

This guide will help you set up and run the Stable Diffusion API on macOS.

## Prerequisites

- macOS (Apple Silicon M1/M2/M3 or Intel)
- Python 3.8 or higher
- Git installed
- At least 10GB of free disk space (for models)

## Step 1: Clone the Repository

```bash
# Clone the repository from GitHub
git clone <your-github-repo-url>
cd stable-diffusion

# Or if your friend already has the code, skip to Step 2
```

## Step 2: Set Up Python Virtual Environment

```bash
# Create a virtual environment
python3 -m venv venv

# Activate the virtual environment
source venv/bin/activate

# You should see (venv) in your terminal prompt
```

## Step 3: Install Dependencies

```bash
# Upgrade pip
pip install --upgrade pip

# Install PyTorch for Mac
# For Apple Silicon (M1/M2/M3):
pip3 install torch torchvision --index-url https://download.pytorch.org/whl/cpu

# For Intel Mac:
pip3 install torch torchvision

# Install other requirements
pip install -r requirements.txt
```

## Step 4: Understanding Model Downloads

**IMPORTANT:** The models will download automatically when you first run the app!

- The Stable Diffusion model (`runwayml/stable-diffusion-v1-5`) is about **4-5 GB**
- It will be downloaded from Hugging Face automatically
- Models are cached in: `~/.cache/huggingface/hub/`
- First run will take 5-15 minutes depending on internet speed
- Subsequent runs will use the cached model (instant startup)

**You don't need to manually download anything!**

## Step 5: Modify app.py for Mac (CPU/MPS)

Since Mac doesn't have CUDA, you need to modify `app.py`:

### For Apple Silicon (M1/M2/M3) - Use MPS (Metal Performance Shaders):

```python
# Change line 17-19 in app.py from:
pipe = StableDiffusionImg2ImgPipeline.from_pretrained(
    "runwayml/stable-diffusion-v1-5",
    torch_dtype=torch.float16
)
pipe = pipe.to("cuda")

# To:
pipe = StableDiffusionImg2ImgPipeline.from_pretrained(
    "runwayml/stable-diffusion-v1-5",
    torch_dtype=torch.float32  # Use float32 for MPS
)
pipe = pipe.to("mps")  # Use Metal Performance Shaders
```

### For Intel Mac - Use CPU:

```python
# Change line 17-19 in app.py from:
pipe = StableDiffusionImg2ImgPipeline.from_pretrained(
    "runwayml/stable-diffusion-v1-5",
    torch_dtype=torch.float16
)
pipe = pipe.to("cuda")

# To:
pipe = StableDiffusionImg2ImgPipeline.from_pretrained(
    "runwayml/stable-diffusion-v1-5",
    torch_dtype=torch.float32
)
pipe = pipe.to("cpu")  # Use CPU
```

## Step 6: Run the API

```bash
# Make sure virtual environment is activated
source venv/bin/activate

# Run the Flask app
python app.py
```

**First Run:** The app will download the model (5-15 minutes). You'll see:
```
Downloading (…)lve/main/model_index.json: 100%
Downloading (…)ch_model.safetensors: 100%
...
Model loaded successfully!
 * Running on http://0.0.0.0:5000
```

**Subsequent Runs:** The app will start immediately using cached models.

## Step 7: Test the API

Open a new terminal and test:

```bash
curl http://localhost:5000/generate -X POST -H "Content-Type: application/json" -d '{
  "image": "base64_encoded_image_here",
  "prompt": "modern minimalist design",
  "color_tone": "warm",
  "furniture": "wooden furniture"
}'
```

Or use Postman/Insomnia to test the `/generate` endpoint.

## Performance Notes

- **Apple Silicon (M1/M2/M3):** Good performance with MPS acceleration (~10-30 seconds per image)
- **Intel Mac:** Slower on CPU (~1-3 minutes per image)
- **Image Generation:** First generation is slower, subsequent ones are faster

## Troubleshooting

### Issue: "No module named 'torch'"
```bash
pip install torch torchvision
```

### Issue: "CUDA not available" error
Make sure you changed `pipe.to("cuda")` to `pipe.to("mps")` or `pipe.to("cpu")`

### Issue: Model download fails
- Check internet connection
- Try again (downloads resume automatically)
- Manually clear cache: `rm -rf ~/.cache/huggingface/`

### Issue: Out of memory
- Reduce image size in the request
- Use CPU instead of MPS
- Close other applications

## File Structure

```
stable-diffusion/
├── app.py              # Main Flask API server
├── api.py              # Test script
├── requirements.txt    # Python dependencies
├── generated_images/   # Output folder (created automatically)
└── README.md          # This file
```

## Deactivating Virtual Environment

When you're done:
```bash
deactivate
```

## Next Steps

- Connect your frontend to `http://localhost:5000/generate`
- Adjust `strength` and `guidance_scale` in `app.py` for different effects
- Deploy to a server for production use

## Questions?

Contact the developer or check the documentation at:
- [Diffusers Documentation](https://huggingface.co/docs/diffusers)
- [Stable Diffusion](https://huggingface.co/runwayml/stable-diffusion-v1-5)
