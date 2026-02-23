import sys
import platform
print("=" * 60)
print("Python Environment Information")
print("=" * 60)
print(f"Python Version: {sys.version}")
print(f"Python Executable: {sys.executable}")
print(f"Platform: {platform.platform()}")
print(f"Architecture: {platform.machine()}")
print("=" * 60)
# Test mlx-vlm import
try:
    import mlx_vlm
    print(f"✓ mlx-vlm version: {mlx_vlm.__version__}")
except Exception as e:
    print(f"✗ Error importing mlx-vlm: {e}")
try:
    import mlx
    print(f"✓ mlx installed successfully")
except Exception as e:
    print(f"✗ Error importing mlx: {e}")
print("=" * 60)
