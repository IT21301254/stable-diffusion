# Quick Transfer Guide: Windows → Mac

## For You (Sender - Windows)

### 1. Initialize Git Repository (if not already done)
```bash
cd "C:\Users\hp\Desktop\4th year 1st semi\RP\Backend\stable-diffusion"
git init
git add .
git commit -m "Initial commit: Stable Diffusion API"
```

### 2. Push to GitHub
```bash
# Create a new repository on GitHub (github.com/new)
# Then run these commands:

git remote add origin https://github.com/YOUR_USERNAME/YOUR_REPO_NAME.git
git branch -M main
git push -u origin main
```

### 3. Share with Your Friend
Send them:
- GitHub repository URL
- The `SETUP_MAC.md` file (detailed instructions)

---

## For Your Friend (Receiver - Mac)

### Quick Setup (5 Steps)

**Step 1:** Clone the repository
```bash
git clone https://github.com/YOUR_USERNAME/YOUR_REPO_NAME.git
cd YOUR_REPO_NAME
```

**Step 2:** Create virtual environment
```bash
python3 -m venv venv
source venv/bin/activate
```

**Step 3:** Install dependencies
```bash
pip install --upgrade pip

# For Apple Silicon (M1/M2/M3):
pip3 install torch torchvision --index-url https://download.pytorch.org/whl/cpu

# For Intel Mac:
pip3 install torch torchvision

# Install other requirements:
pip install -r requirements.txt
```

**Step 4:** Use the Mac-compatible app
```bash
# Rename the Mac version to replace the original
mv app.py app_windows.py
mv app_mac.py app.py
```

**Step 5:** Run the API
```bash
python app.py
```

**First run:** Models will auto-download (5-15 min, ~5GB)  
**Subsequent runs:** Instant startup using cached models

---

## Key Differences: Windows vs Mac

| Aspect | Windows (Your PC) | Mac (Friend's Laptop) |
|--------|-------------------|----------------------|
| **GPU** | NVIDIA CUDA | Apple MPS or CPU |
| **Device** | `cuda` | `mps` (M1/M2/M3) or `cpu` |
| **Dtype** | `float16` | `float32` |
| **Speed** | Fast (GPU) | Medium (MPS) / Slow (CPU) |
| **Setup** | Manual CUDA install | Built-in (no drivers needed) |

---

## What Gets Transferred via GitHub?

✅ **Included:**
- All Python code (`app.py`, `api.py`, etc.)
- Configuration files (`requirements.txt`, `.gitignore`)
- Documentation (`README.md`, `SETUP_MAC.md`)

❌ **Excluded (via .gitignore):**
- Virtual environments (`stable-diffusion-env/`, `venv/`)
- Generated images (`generated_images/`)
- Model files (`.ckpt`, `.safetensors`) - **These auto-download!**
- System files (`.DS_Store`, `__pycache__/`)

---

## Model Downloads Explained

**The models download automatically!** No manual steps needed.

When your friend runs `python app.py` for the first time:

1. **Hugging Face downloads the model** (~5GB)
2. **Cached locally** at `~/.cache/huggingface/hub/`
3. **Subsequent runs** use the cached version (instant)

**Models are NOT in GitHub** because:
- They're huge (4-5GB)
- GitHub has file size limits
- Auto-download is easier and more reliable

---

## Troubleshooting

### "No module named 'torch'"
```bash
pip install torch torchvision
```

### "CUDA not available"
This is normal on Mac! The `app_mac.py` handles this automatically.

### Model download is slow
- Normal for first run (5-15 minutes)
- Depends on internet speed
- Downloads resume if interrupted

### Out of memory
- Use smaller images
- Reduce `num_inference_steps` in `app.py` (line 61)

---

## Performance Expectations

- **Apple Silicon (M1/M2/M3):** ~10-30 seconds per image
- **Intel Mac:** ~1-3 minutes per image (CPU only)
- **Your Windows PC (CUDA):** ~5-15 seconds per image

---

## Need Help?

Read the detailed guide: `SETUP_MAC.md`
