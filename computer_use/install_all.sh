#!/bin/bash

# Complete Fix Script for MLX-VLM Computer Use Autonomous GUI Agent
# This script installs all required dependencies

set -e  # Exit on error

echo "🔧 MLX-VLM Computer Use - Complete Setup"
echo "=========================================="
echo ""

# Colors
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
NC='\033[0m' # No Color

# Check if we're on macOS
if [[ "$OSTYPE" != "darwin"* ]]; then
    echo "❌ This script is for macOS only (requires Apple Silicon for MLX)"
    exit 1
fi

# Get the Python executable
if command -v python3 &> /dev/null; then
    PYTHON=python3
elif command -v python &> /dev/null; then
    PYTHON=python
else
    echo "❌ Python not found. Please install Python 3.10 or later."
    exit 1
fi

echo -e "${BLUE}Using Python: $($PYTHON --version)${NC}"
echo ""

# Step 1: Install MLX and core dependencies
echo -e "${GREEN}Step 1/4: Installing MLX and core dependencies...${NC}"
cd /Users/churaiv/IdeaProjects/mlx-vlm
$PYTHON -m pip install -q -r requirements.txt
echo "✅ Core dependencies installed"
echo ""

# Step 2: Install mlx-vlm in editable mode
echo -e "${GREEN}Step 2/4: Installing mlx-vlm in editable mode...${NC}"
$PYTHON -m pip install -q -e .
echo "✅ mlx-vlm installed"
echo ""

# Step 3: Install computer_use dependencies
echo -e "${GREEN}Step 3/4: Installing computer_use dependencies...${NC}"
cd computer_use
$PYTHON -m pip install -q -r requirements.txt
echo "✅ Computer_use dependencies installed"
echo ""

# Step 4: Verify installation
echo -e "${GREEN}Step 4/4: Verifying installation...${NC}"
$PYTHON << 'EOF'
import sys

def test_import(module_name, display_name=None):
    display_name = display_name or module_name
    try:
        if module_name == "mlx.core":
            import mlx.core as mx
            print(f"✅ {display_name}: {mx.__version__}")
        elif module_name == "mlx_vlm":
            import mlx_vlm
            print(f"✅ {display_name}: {mlx_vlm.__version__}")
        elif module_name == "transformers":
            import transformers
            print(f"✅ {display_name}: {transformers.__version__}")
        else:
            __import__(module_name)
            print(f"✅ {display_name}")
        return True
    except ImportError as e:
        print(f"❌ {display_name}: {e}")
        return False

success = True
success &= test_import("mlx.core", "MLX")
success &= test_import("mlx_vlm", "mlx-vlm")
success &= test_import("transformers", "transformers")
success &= test_import("pyautogui", "pyautogui")
success &= test_import("pynput", "pynput")
success &= test_import("pyperclip", "pyperclip")
success &= test_import("rich", "rich")
success &= test_import("sounddevice", "sounddevice")
success &= test_import("soundfile", "soundfile")

print()
try:
    import tkinter
    print("✅ tkinter: Available (visual overlays enabled)")
except ImportError:
    print("⚠️  tkinter: Not available (visual overlays disabled)")
    print("   To enable: brew install python-tk@3.14")

if not success:
    sys.exit(1)
EOF

echo ""
echo "=========================================="
echo -e "${GREEN}✨ Installation Complete!${NC}"
echo "=========================================="
echo ""
echo "You can now run:"
echo "  cd /Users/churaiv/IdeaProjects/mlx-vlm/computer_use"
echo "  python3 autonomous_gui_agent.py"
echo ""
echo -e "${YELLOW}Note: Remember to grant Screen Recording permissions!${NC}"
echo "  System Settings > Privacy & Security > Screen Recording"
echo ""
