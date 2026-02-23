#!/bin/bash

# Fix script for tkinter and other dependencies for Computer Use GUI Agents
echo "🔧 Setting up Computer Use GUI Agent dependencies..."
echo ""

# Colors for output
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
RED='\033[0;31m'
NC='\033[0m' # No Color

# Check if running on macOS
if [[ "$OSTYPE" != "darwin"* ]]; then
    echo -e "${RED}❌ This script is designed for macOS only${NC}"
    exit 1
fi

# Install Python dependencies
echo -e "${GREEN}📦 Installing Python dependencies...${NC}"
python3 -m pip install -r requirements.txt

# Check if tkinter is available
echo ""
echo -e "${GREEN}🔍 Checking tkinter availability...${NC}"
if python3 -c "import tkinter" 2>/dev/null; then
    echo -e "${GREEN}✅ tkinter is already installed${NC}"
else
    echo -e "${YELLOW}⚠️  tkinter is not available${NC}"
    echo ""
    echo "tkinter is required for visual overlays (optional feature)."
    echo "To install tkinter, you need to install python-tk via Homebrew:"
    echo ""
    echo -e "${YELLOW}brew install python-tk@3.14${NC}"
    echo ""
    echo "Or if you're using a virtual environment, you may need to:"
    echo "1. Install python-tk globally: brew install python-tk@3.14"
    echo "2. Recreate your virtual environment to include tkinter"
    echo ""
    echo -e "${GREEN}💡 Note: The GUI agents will still work without tkinter!${NC}"
    echo "   Visual overlays will be disabled, but all core functionality remains."
fi

# Grant screen recording permissions reminder
echo ""
echo -e "${YELLOW}⚙️  Important: Screen Recording Permissions${NC}"
echo "To use the GUI agents, you need to grant screen recording permissions:"
echo "1. Go to System Settings > Privacy & Security > Screen Recording"
echo "2. Enable access for Terminal (or your IDE)"
echo ""

# Test the installation
echo -e "${GREEN}🧪 Testing installation...${NC}"
echo ""

if python3 -c "import mlx.core as mx; print('✅ MLX:', mx.__version__)" 2>/dev/null; then
    :
else
    echo -e "${RED}❌ MLX not found. Installing from parent requirements...${NC}"
    python3 -m pip install -r ../requirements.txt
fi

python3 -c "import mlx_vlm; print('✅ mlx-vlm:', mlx_vlm.__version__)" 2>/dev/null || echo -e "${RED}❌ mlx-vlm not found${NC}"
python3 -c "import pyautogui; print('✅ pyautogui installed')" 2>/dev/null || echo -e "${RED}❌ pyautogui not found${NC}"
python3 -c "import pynput; print('✅ pynput installed')" 2>/dev/null || echo -e "${RED}❌ pynput not found${NC}"
python3 -c "import rich; print('✅ rich installed')" 2>/dev/null || echo -e "${RED}❌ rich not found${NC}"

echo ""
echo -e "${GREEN}✨ Setup complete!${NC}"
echo ""
echo "You can now run:"
echo "  - Basic GUI agent:        python3 gui_agent.py"
echo "  - Autonomous GUI agent:   python3 autonomous_gui_agent.py"
echo "  - Voice-enabled agent:    python3 autonomous_gui_agent_voice.py"
