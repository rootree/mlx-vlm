#!/bin/bash
# macOS Permissions Quick Fix Script
# This script helps you set up the necessary permissions for Computer Use

echo "=============================================="
echo "🔧 macOS Permissions Setup Helper"
echo "=============================================="
echo ""

# Colors
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
NC='\033[0m' # No Color

# Find Python path
echo "🔍 Detecting Python executable..."
PYTHON_PATH=$(which python3)
echo -e "${GREEN}✓${NC} Found Python at: ${PYTHON_PATH}"
echo ""

# Check if running in virtual environment
if [[ "$VIRTUAL_ENV" != "" ]]; then
    echo -e "${YELLOW}⚠${NC}  You're in a virtual environment: $VIRTUAL_ENV"
    echo "   Make sure to add THIS Python path to permissions, not the system Python"
    echo ""
fi

# Instructions
echo "=============================================="
echo "📋 Required Permissions Setup"
echo "=============================================="
echo ""

echo "1️⃣  SCREEN RECORDING PERMISSION"
echo "   Path: System Settings → Privacy & Security → Screen Recording"
echo "   Action: Click '+' and add: ${PYTHON_PATH}"
echo "   Or add: /Applications/Utilities/Terminal.app"
echo ""

echo "2️⃣  ACCESSIBILITY PERMISSION"
echo "   Path: System Settings → Privacy & Security → Accessibility"
echo "   Action: Click '+' and add: ${PYTHON_PATH}"
echo "   Or add: /Applications/Utilities/Terminal.app"
echo ""

echo "3️⃣  MICROPHONE PERMISSION (optional - for voice control)"
echo "   Path: System Settings → Privacy & Security → Microphone"
echo "   Action: Click '+' and add: ${PYTHON_PATH}"
echo "   Or add: /Applications/Utilities/Terminal.app"
echo ""

echo "=============================================="
echo "🔓 How to Add Custom Applications"
echo "=============================================="
echo ""

echo "METHOD 1: Using Finder (Recommended)"
echo "   1. Copy this path: ${PYTHON_PATH%/*}"
echo "   2. Open Finder"
echo "   3. Press: Cmd + Shift + G"
echo "   4. Paste the path and press Enter"
echo "   5. Drag 'python3' file into Privacy settings"
echo ""

echo "METHOD 2: Using System Settings"
echo "   1. Click the 🔒 lock icon (bottom-left)"
echo "   2. Enter your password"
echo "   3. Click the '+' button"
echo "   4. Navigate to: ${PYTHON_PATH%/*}"
echo "   5. Select 'python3' and click 'Open'"
echo ""

echo "=============================================="
echo "❓ If macOS Blocks the Application"
echo "=============================================="
echo ""

echo "Option 1: Allow After First Run"
echo "   1. Try running your script (it will fail)"
echo "   2. Go to: System Settings → Privacy & Security"
echo "   3. Scroll down and click 'Open Anyway'"
echo ""

echo "Option 2: Reset Permissions Database"
echo "   Run these commands (then re-add permissions):"
echo "   $ tccutil reset ScreenCapture"
echo "   $ tccutil reset Accessibility"
echo "   $ tccutil reset Microphone"
echo ""

echo "Option 3: Disable Gatekeeper Temporarily"
echo "   $ sudo spctl --master-disable"
echo "   (Add permissions, then re-enable with:)"
echo "   $ sudo spctl --master-enable"
echo ""

# Offer to open System Settings
echo "=============================================="
read -p "📱 Open System Settings now? (y/n): " -n 1 -r
echo ""
if [[ $REPLY =~ ^[Yy]$ ]]; then
    echo "Opening System Settings → Privacy & Security..."
    open "x-apple.systempreferences:com.apple.preference.security?Privacy"
    echo ""
    echo -e "${GREEN}✓${NC} System Settings opened"
    echo "   Navigate to: Screen Recording, Accessibility, or Microphone"
    echo ""
fi

# Offer to copy Python path
echo "=============================================="
read -p "📋 Copy Python path to clipboard? (y/n): " -n 1 -r
echo ""
if [[ $REPLY =~ ^[Yy]$ ]]; then
    echo "${PYTHON_PATH}" | pbcopy
    echo -e "${GREEN}✓${NC} Python path copied to clipboard!"
    echo "   You can now paste it in System Settings"
    echo ""
fi

# Test permissions
echo "=============================================="
read -p "🧪 Test permissions now? (y/n): " -n 1 -r
echo ""
if [[ $REPLY =~ ^[Yy]$ ]]; then
    echo ""
    echo "Running permission tests..."
    echo "If tests fail, you may need to:"
    echo "1. Add permissions as shown above"
    echo "2. Restart Terminal (Cmd+Q, then re-open)"
    echo "3. Run this script again"
    echo ""
    read -p "Press Enter to continue..."
    python3 verify_permissions.py
fi

echo ""
echo "=============================================="
echo "✅ Setup Complete!"
echo "=============================================="
echo ""
echo "Next steps:"
echo "1. Restart Terminal completely (Cmd+Q, then re-open)"
echo "2. Navigate to: cd computer_use"
echo "3. Run: python3 autonomous_gui_agent.py"
echo ""
echo "For detailed help, see: PERMISSIONS_GUIDE.md"
echo "=============================================="
