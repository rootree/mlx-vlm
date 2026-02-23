#!/usr/bin/env python3
"""
Environment Checker for MLX-VLM
Checks Python version and package versions to help diagnose issues.
"""
import sys
import platform

def check_environment():
    print("=" * 70)
    print("MLX-VLM Environment Checker")
    print("=" * 70)

    # Python version
    print(f"\n✓ Python Version: {sys.version}")
    print(f"  Executable: {sys.executable}")
    print(f"  Platform: {platform.platform()}")
    print(f"  Architecture: {platform.machine()}")

    python_version = sys.version_info
    if python_version >= (3, 12):
        print("  ✓ Python 3.14+ (Recommended)")
    elif python_version >= (3, 10):
        print("  ⚠ Python 3.10-3.11 (Consider upgrading to 3.14+)")
    else:
        print("  ✗ Python < 3.10 (Not supported)")

    # Check packages
    print("\n" + "=" * 70)
    print("Package Versions")
    print("=" * 70)

    packages = {
        'mlx_vlm': 'mlx-vlm',
        'mlx': 'mlx',
        'transformers': 'transformers',
        'datasets': 'datasets',
    }

    for module_name, display_name in packages.items():
        try:
            module = __import__(module_name)
            version = getattr(module, '__version__', 'unknown')
            print(f"✓ {display_name}: {version}")

            # Check transformers version
            if module_name == 'transformers':
                if version.startswith('5.0.0rc') or version >= '5.0.0':
                    print("  ✓ transformers 5.0.0+ (Good)")
                elif version >= '4.57.0':
                    print("  ⚠ Consider upgrading to transformers>=5.0.0rc1")
                else:
                    print("  ✗ transformers < 4.57.0 (Update required)")

        except ImportError as e:
            print(f"✗ {display_name}: Not installed ({e})")

    print("\n" + "=" * 70)
    print("Recommendations")
    print("=" * 70)

    if python_version < (3, 12):
        print("\n⚠ Consider upgrading to Python 3.14:")
        print("  rm -rf .venv")
        print("  python3.14 -m venv .venv")
        print("  source .venv/bin/activate")
        print("  pip install --upgrade pip")
        print("  pip install mlx-vlm")

    try:
        import transformers
        if not transformers.__version__.startswith('5.0.0'):
            print("\n⚠ Update transformers to fix known issues:")
            print("  pip install 'transformers>=5.0.0rc1'")
    except ImportError:
        pass

    print("\n" + "=" * 70)

if __name__ == "__main__":
    check_environment()
