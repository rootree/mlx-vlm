# Computer Use with MLX-VLM

<div align="center">

![MLX-VLM Computer Control](https://img.shields.io/badge/MLX--VLM-Computer%20Control-blue)
![macOS](https://img.shields.io/badge/platform-macOS-lightgrey)
![Apple Silicon](https://img.shields.io/badge/optimized-Apple%20Silicon-orange)
![License](https://img.shields.io/badge/license-MIT-green)

</div>

A powerful tool that leverages Vision Language Models (VLMs) to enable AI-driven control of your Mac through visual understanding and contextual reasoning.

<p align="center">
  <i>Automate your workflow with natural language commands and visual intelligence</i>
</p>

## 🤖 Current Implementation Status
The project now supports both Level 1 (GUI Agent) and Level 2 (Autonomous GUI Agent) capabilities:

- **Level 1 (GUI Agent)**: Basic visual understanding and action capabilities
- **Level 2 (Autonomous GUI Agent)**: Enhanced memory, planning, reasoning, and human-in-the-loop functionality

*Community help is more than welcome!* We're looking for contributors to help us enhance these capabilities further. Join us in building the future of computer automation.


## 🔍 Overview

Computer Use with MLX-VLM transforms how you interact with your Mac by combining the power of:

- **MLX** - Apple's machine learning framework optimized for Apple Silicon
- **Vision Language Models (VLMs)** - AI models that understand both visual and textual information
- **Automation** - Seamless execution of tasks across your Mac's interface

By processing screenshots and visual information from your screen, the system understands the current state of applications and executes appropriate actions to accomplish tasks you specify in natural language.

## ✨ Key Features

- **Mac-Native Performance**: Optimized for Apple Silicon with MLX for efficient, local processing
- **Visual Understanding**: Interprets screen content, UI elements, and application states
- **Contextual Reasoning**: Makes intelligent decisions based on visual context
- **Cross-Application Automation**: Works across multiple applications and system interfaces
- **Natural Language Control**: Simple, human-like instructions to control your computer
- **Privacy-Focused**: All processing happens locally on your device
- **Customizable**: Adapt to your specific workflow and preferences
- **Autonomous Operation**: Level 2 agent can plan and execute multi-step tasks with minimal supervision
- **Voice Control**: Hands-free operation with voice commands using local speech recognition

## 🚀 Getting Started

### Prerequisites

- **macOS** running on Apple Silicon (M series)
- **Python 3.8+**
- **pip** (Python package manager)

### Installation
1. **Install MLX-VLM package**:
   ```bash
   pip install mlx-vlm
   ```

2. **Clone the repository**:
   ```bash
   git clone https://github.com/Blaizzy/mlx-vlm.git
   ```

3. **Navigate to computer control directory**:
   ```bash
   cd computer_use
   ```

4. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

## 💻 Usage

### Quick Start

Launch the standard application with:

```bash
python main.py
```

### Autonomous GUI Agent

For enhanced autonomous operation with planning capabilities:

```bash
python autonomous_gui_agent.py
```

This launches the Level 2 autonomous agent that can:
- Plan and execute multi-step tasks
- Maintain context across actions
- Make decisions based on visual feedback
- Request human assistance when needed

### Voice Control Interface

For hands-free operation, you can use the voice-enabled autonomous agent:

```bash
python autonomous_gui_agent_voice.py
```

This launches a voice-controlled version that:
- Listens for your voice commands using your Mac's microphone
- Converts speech to text using local speech recognition using [mlx-whisper](https://github.com/ml-explore/mlx-examples)
- Processes your commands and executes them visually
- Provides audio feedback on actions taken

Voice commands work just like text commands, so you can say things like:

### Command Examples

Control your Mac with natural language instructions like:

```
"Open Safari and navigate to apple.com"
"Open the notifications tab and click on the first notification"
"Open the email app and reply to the most recent email"
```

## ⚙️ How It Works

1. **Screen Capture**: The system takes screenshots of your Mac display
2. **Visual Analysis**: MLX-VLM processes the visual information to understand:
   - UI elements and their states
   - Text content on screen
   - Application context
   - System status
3. **Instruction Processing**: Your natural language commands are interpreted
4. **Action Planning**: The system determines the sequence of actions needed
5. **Execution**: Actions are performed through macOS APIs or simulated inputs (click, scroll, etc)

## 🔒 Privacy & Security

- **Local Processing**: All AI inference happens on your Mac using MLX
- **No Cloud Dependency**: Your screenshots and data never leave your device
- **Permission Control**: Fine-grained control over what the system can access
- **Transparent Operation**: Clear visibility into actions being performed

## 🛠️ Troubleshooting

### ⚡ Quick Setup Checklist

Before running the application, complete these steps:

1. ✅ **Screen Recording**: System Settings → Privacy & Security → Screen Recording → Add Python/Terminal
2. ✅ **Accessibility**: System Settings → Privacy & Security → Accessibility → Add Python/Terminal  
3. ✅ **Microphone** (for voice): System Settings → Privacy & Security → Microphone → Add Python/Terminal
4. ✅ **Restart Terminal** after granting permissions
5. ✅ Install dependencies: `pip install -r requirements.txt`
6. ✅ Install torchvision: `pip install torchvision --index-url https://download.pytorch.org/whl/cpu`

**Find your Python path:** Run `which python3` in Terminal and use that path when adding to permissions.

**🚀 Interactive Setup (Recommended):**
```bash
cd computer_use
bash setup_permissions.sh
```
This script will guide you through the entire setup process!

**📖 Need detailed instructions?** See [PERMISSIONS_GUIDE.md](PERMISSIONS_GUIDE.md) for step-by-step setup with troubleshooting.

**🧪 Verify your setup:**
```bash
cd computer_use
python3 verify_permissions.py
```

---

### Common Issues

#### macOS Permissions Setup

**IMPORTANT:** This application requires specific macOS permissions to function properly. Follow these steps carefully:

##### 1. Screen Recording Permission

The app needs screen recording permission to capture your screen for visual analysis.

**Steps:**
1. Open **System Settings** (or **System Preferences** on older macOS)
2. Navigate to **Privacy & Security** → **Screen Recording**
3. Look for your Python executable or Terminal in the list
4. If not present, click the **"+"** button to add it manually:
   - For standard Python: `/usr/bin/python3` or `/usr/local/bin/python3`
   - For virtual environment: `/path/to/your/venv/bin/python3`
   - For Homebrew Python: `/opt/homebrew/bin/python3`
   - For Terminal: `/Applications/Utilities/Terminal.app`
5. Check the box next to the added application to enable permission
6. **Restart your Terminal** and re-run the script

**Testing Screen Recording:**
```bash
python3 -c "from PIL import ImageGrab; img = ImageGrab.grab(); print('✓ Screen recording works!')"
```

##### 2. System Audio Recording Permission (for voice control)

Required for `autonomous_gui_agent_voice.py` to capture voice commands.

**Steps:**
1. Open **System Settings** → **Privacy & Security** → **Microphone**
2. Find and enable your Python executable or Terminal (same as above)
3. Test with:
   ```bash
   python3 -c "import sounddevice as sd; print(sd.query_devices()); print('✓ Audio access works!')"
   ```

##### 3. Accessibility Permission (for mouse/keyboard control)

Required for automated mouse clicks and keyboard input.

**Steps:**
1. Open **System Settings** → **Privacy & Security** → **Accessibility**
2. Add your Python executable or Terminal
3. Enable the checkbox
4. **Restart Terminal**

**Testing Accessibility:**
```bash
python3 -c "import pyautogui; pyautogui.moveTo(100, 100); print('✓ Mouse control works!')"
```

##### 4. Adding Custom Applications (Python executables)

**Problem:** macOS may show "This app cannot be opened" or block adding custom executables.

**Solution:**

**Method 1: Using Terminal to find your Python path**
```bash
# Find your Python executable path
which python3

# If using a virtual environment
source /path/to/venv/bin/activate
which python3
```

Copy the output path (e.g., `/Users/yourname/.venv/bin/python3`) and use it in the steps below.

**Method 2: Navigate to the executable in Finder**
1. Open **Finder** → Press `Cmd + Shift + G`
2. Paste your Python path (without the filename)
   - Example: `/opt/homebrew/bin/` or `/Users/yourname/.venv/bin/`
3. Find the `python3` executable
4. Drag and drop it into the Privacy & Security permission list

**Method 3: Unlock System Settings (if + button is greyed out)**
1. In **Privacy & Security** settings, click the 🔒 **lock icon** at the bottom
2. Enter your password to unlock
3. Now the **"+"** button should be clickable
4. Navigate to your Python executable and add it

**Method 4: Using Terminal Command**
```bash
# Reset permissions database (requires restart)
tccutil reset ScreenCapture
tccutil reset Microphone
tccutil reset Accessibility

# Then re-add permissions through System Settings
```

**Method 5: For "App Not Verified" errors**
If macOS blocks the Python executable:
1. Try running the script once (it will be blocked)
2. Open **System Settings** → **Privacy & Security**
3. Look for a message about blocked app at the bottom
4. Click **"Open Anyway"** or **"Allow"**
5. Re-run the script

##### 5. Torchvision ImportError

If you get an error like `ImportError: AutoVideoProcessor requires the Torchvision library`:

**Fix:**
```bash
pip install torchvision --index-url https://download.pytorch.org/whl/cpu
```

This installs the CPU-only version of torchvision, which is sufficient for MLX-VLM's processor initialization.

**Verification:**
```bash
cd computer_use
python3 test_torchvision_fix.py
```

##### 6. GenerationResult AttributeError

If you get an error like `AttributeError: 'GenerationResult' object has no attribute 'lower'`:

This issue has been fixed in the latest version. Make sure you have the latest code:

**Fix:**
```bash
cd /path/to/mlx-vlm
git pull origin main
```

The fix ensures that the text is properly extracted from `GenerationResult` objects returned by MLX-VLM's `generate()` function. See [GENERATION_RESULT_FIX.md](GENERATION_RESULT_FIX.md) for details.

**Verification:**
```bash
cd computer_use
python3 test_generation_result_fix.py
```

#### tkinter Module Not Found

If you get an error like `ModuleNotFoundError: No module named '_tkinter'`:

**Quick Fix:**
```bash
cd computer_use
bash fix_tkinter.sh
```

**Manual Fix:**
1. Install python-tk via Homebrew:
   ```bash
   brew install python-tk@3.14
   ```

2. If using a virtual environment, you may need to recreate it to include tkinter support.

**Note:** The autonomous GUI agents have been updated to work without tkinter! Visual overlays will be disabled, but all core functionality (screen capture, mouse control, VLM processing) remains fully operational.

#### Missing Dependencies

If you encounter import errors for other modules, install all dependencies:

```bash
cd computer_use
pip install -r requirements.txt
```

This will install:
- `pyautogui` - For mouse and keyboard control
- `pynput` - For enhanced input simulation
- `pyperclip` - For clipboard operations
- `sounddevice` & `soundfile` - For audio processing
- `rich` - For beautiful console output
- `mlx-vlm` - MLX Vision Language Models

#### Other Common Issues

- **Permission Errors After Following Above Steps**: Completely quit and restart Terminal (Cmd+Q, not just close window)
- **Performance Issues**: Try reducing the screenshot resolution or using a smaller model
- **Application Compatibility**: Some applications with non-standard UI elements may have limited support
- **"Operation not permitted" errors**: Make sure all three permissions (Screen Recording, Accessibility, Microphone) are enabled

### Getting Help

- Check the [Issues](https://github.com/yourusername/computer_use/issues) page
- Join our [Discord community](https://discord.gg/yourdiscord)

## 🤝 Contributing

We welcome contributions! Here's how to get started:

1. **Fork the repository**
2. **Create your feature branch**:
   ```bash
   git checkout -b feature/amazing-feature
   ```
3. **Make your changes**
4. **Run tests**:
   ```bash
   python -m pytest
   ```
5. **Commit your changes**:
   ```bash
   git commit -m 'Add some amazing feature'
   ```
6. **Push to the branch**:
   ```bash
   git push origin feature/amazing-feature
   ```
7. **Open a Pull Request**

Please read [CONTRIBUTING.md](CONTRIBUTING.md) for detailed guidelines.

## 📜 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🙏 Acknowledgments

- The **MLX team at Apple** for creating the MLX framework
- **Our community of testers and contributors** who help improve the project

---

<p align="center">
  <i>Made with ❤️ for Mac users who love automation and AI</i>
</p>