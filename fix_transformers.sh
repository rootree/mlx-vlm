#!/bin/bash

# Fix transformers installation for mlx-vlm
echo "🔧 Fixing transformers installation..."
echo ""

# Uninstall the release candidate version
echo "📦 Removing transformers 5.0.0rc1..."
python3 -m pip uninstall transformers -y

# Install stable version
echo "📦 Installing stable transformers version..."
python3 -m pip install 'transformers>=4.46.0'

# Verify installation
echo ""
echo "✅ Verification:"
python3 -c "import mlx.core as mx; print('MLX version:', mx.__version__)"
python3 -c "import mlx_vlm; print('mlx-vlm version:', mlx_vlm.__version__)"
python3 -c "import transformers; print('transformers version:', transformers.__version__)"

echo ""
echo "✅ Done! If you still see the PyTorch warning, it's safe to ignore."
echo "To suppress it, run: export TRANSFORMERS_NO_ADVISORY_WARNINGS=1"
