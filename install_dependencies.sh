#!/bin/bash
# Installation script for mlx-vlm dependencies

echo "=== Installing MLX-VLM Dependencies ==="
echo ""

# Find Python executable
PYTHON_CMD=""
if command -v python3 &> /dev/null; then
    PYTHON_CMD="python3"
elif command -v python &> /dev/null; then
    PYTHON_CMD="python"
else
    echo "Error: Python not found. Please install Python 3.10 or higher."
    exit 1
fi

echo "Using Python: $PYTHON_CMD"
$PYTHON_CMD --version
echo ""

# Check Python version
PYTHON_VERSION=$($PYTHON_CMD -c "import sys; print(f'{sys.version_info.major}.{sys.version_info.minor}')")
echo "Python version: $PYTHON_VERSION"

# Upgrade pip
echo ""
echo "Upgrading pip..."
$PYTHON_CMD -m pip install --upgrade pip

# Install core dependencies
echo ""
echo "Installing MLX and core dependencies..."
$PYTHON_CMD -m pip install mlx>=0.30.0

echo ""
echo "Installing remaining dependencies..."
$PYTHON_CMD -m pip install -r requirements.txt

# Verify installation
echo ""
echo "=== Verifying Installation ==="
$PYTHON_CMD -c "import mlx.core as mx; print('✓ mlx installed successfully')"
$PYTHON_CMD -c "import mlx_vlm; print(f'✓ mlx-vlm version: {mlx_vlm.__version__}')"
$PYTHON_CMD -c "import transformers; print(f'✓ transformers version: {transformers.__version__}')"

echo ""
echo "=== Installation Complete ==="
