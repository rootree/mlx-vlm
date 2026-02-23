# MLX Installation Fix

## Problem
You're getting `ModuleNotFoundError: No module named 'mlx'` when trying to import mlx_vlm, or seeing PyTorch-related warnings.

## Solution

Run these commands in your terminal **in order**:

### 1. Install MLX (the core dependency)
```bash
cd /Users/churaiv/IdeaProjects/mlx-vlm
python3 -m pip install 'mlx>=0.30.0'
```

### 2. Install transformers (stable version)
```bash
python3 -m pip install --upgrade 'transformers>=4.46.0'
```

### 3. Install all other dependencies
```bash
python3 -m pip install -r requirements.txt
```

### 3. Verify the installation
```bash
python3 -c "import mlx.core as mx; print('MLX version:', mx.__version__)"
python3 -c "import mlx_vlm; print('mlx-vlm version:', mlx_vlm.__version__)"
python3 -c "import transformers; print('transformers version:', transformers.__version__)"
```

## Alternative: Using the installation script

I've created two installation scripts for you:

### Option 1: Python script (recommended)
```bash
cd /Users/churaiv/IdeaProjects/mlx-vlm
python3 install_deps.py
```

### Option 2: Bash script
```bash
cd /Users/churaiv/IdeaProjects/mlx-vlm
bash install_dependencies.sh
```

## If MLX Installation Fails

MLX only works on Apple Silicon Macs (M1, M2, M3, M4). If you're on an Intel Mac, you'll need to:

1. Use a different machine with Apple Silicon, or
2. Use a cloud service with Apple Silicon support

## PyTorch Warning (Can be Ignored)

If you see a warning like:
```
PyTorch was not found. Models won't be available and only tokenizers, configuration and file/data utilities can be used.
```

**This is normal and safe to ignore!** MLX-VLM uses the MLX framework (not PyTorch), so you don't need PyTorch installed. The warning comes from the transformers library, which supports multiple backends.

To suppress this warning, you can optionally set an environment variable:
```bash
export TRANSFORMERS_NO_ADVISORY_WARNINGS=1
```

Or add it to your `~/.zshrc`:
```bash
echo 'export TRANSFORMERS_NO_ADVISORY_WARNINGS=1' >> ~/.zshrc
source ~/.zshrc
```

## Verify Your Mac Type
```bash
uname -m
```
- If it shows `arm64` → You have Apple Silicon (MLX will work)
- If it shows `x86_64` → You have Intel (MLX won't work)

## Still Having Issues?

### Check Python version (should be 3.10+)
```bash
python3 --version
```

### Check if you're in a virtual environment
```bash
which python3
```

### Reinstall pip
```bash
python3 -m ensurepip --upgrade
python3 -m pip install --upgrade pip
```

### Force reinstall MLX
```bash
python3 -m pip uninstall mlx -y
python3 -m pip install --no-cache-dir 'mlx>=0.30.0'
```

## Quick Fix (All-in-One)

```bash
cd /Users/churaiv/IdeaProjects/mlx-vlm && \
python3 -m pip install --upgrade pip && \
python3 -m pip install 'mlx>=0.30.0' && \
python3 -m pip install --upgrade 'transformers>=4.46.0' && \
python3 -m pip install -r requirements.txt && \
python3 -c "import mlx.core as mx; import mlx_vlm; import transformers; print('✓ All packages installed successfully!')"
```
