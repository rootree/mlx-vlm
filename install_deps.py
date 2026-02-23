#!/usr/bin/env python3
"""
Installation script for mlx-vlm dependencies.
Run this script to install all required packages.
"""

import subprocess
import sys

def run_command(cmd, description):
    """Run a shell command and print the output."""
    print(f"\n{'='*60}")
    print(f"{description}")
    print(f"{'='*60}")
    try:
        result = subprocess.run(
            cmd,
            shell=True,
            check=True,
            stdout=subprocess.PIPE,
            stderr=subprocess.STDOUT,
            text=True
        )
        print(result.stdout)
        return True
    except subprocess.CalledProcessError as e:
        print(f"Error: {e}")
        print(e.stdout)
        return False

def main():
    print("MLX-VLM Dependency Installer")
    print(f"Python version: {sys.version}")
    print(f"Python executable: {sys.executable}")

    # Upgrade pip
    run_command(
        f"{sys.executable} -m pip install --upgrade pip",
        "Upgrading pip..."
    )

    # Install MLX first (most important)
    success = run_command(
        f"{sys.executable} -m pip install 'mlx>=0.30.0'",
        "Installing MLX..."
    )

    if not success:
        print("\n❌ Failed to install MLX. Please check your Python environment.")
        sys.exit(1)

    # Install remaining dependencies
    run_command(
        f"{sys.executable} -m pip install -r requirements.txt",
        "Installing remaining dependencies from requirements.txt..."
    )

    # Verify installation
    print(f"\n{'='*60}")
    print("Verifying Installation")
    print(f"{'='*60}")

    try:
        import mlx.core as mx
        print(f"✓ MLX installed successfully (version: {mx.__version__})")
    except ImportError as e:
        print(f"❌ MLX import failed: {e}")
        sys.exit(1)

    try:
        import mlx_vlm
        print(f"✓ mlx-vlm loaded (version: {mlx_vlm.__version__})")
    except ImportError as e:
        print(f"⚠️  mlx-vlm import failed: {e}")

    try:
        import transformers
        print(f"✓ transformers installed (version: {transformers.__version__})")
    except ImportError as e:
        print(f"❌ transformers import failed: {e}")

    print(f"\n{'='*60}")
    print("Installation complete!")
    print(f"{'='*60}")

if __name__ == "__main__":
    main()
