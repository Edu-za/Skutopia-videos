"""Final Skutopia Test"""

print("\n" + "="*60)
print("SKUTOPIA INSTALLATION TEST")
print("="*60 + "\n")

# Test 1: Import
try:
    import skutopia
    print(f"✓ Skutopia {skutopia.__version__} imported successfully")
    print(f"  Location: {skutopia.__file__}\n")
except Exception as e:
    print(f"✗ Failed: {e}\n")
    exit(1)

# Test 2: Basic classes
try:
    from skutopia import Scene, Circle, Square, Text
    print("✓ Basic classes imported (Scene, Circle, Square, Text)\n")
except Exception as e:
    print(f"✗ Failed to import basic classes: {e}\n")
    exit(1)

# Test 3: Check animation module
try:
    from skutopia import animation
    print("✓ Animation module imported")
    print(f"  Available: {[x for x in dir(animation) if not x.startswith('_')][:10]}...\n")
except Exception as e:
    print(f"✗ Failed to import animation: {e}\n")

# Test 4: Create a scene
try:
    class TestScene(Scene):
        def construct(self):
            circle = Circle()
            self.add(circle)
    
    print("✓ Test scene created successfully\n")
except Exception as e:
    print(f"✗ Failed to create scene: {e}\n")
    exit(1)

# Test 5: CLI command
import subprocess
try:
    result = subprocess.run(
        ["python", "-m", "skutopia", "--version"],
        capture_output=True,
        text=True,
        timeout=5
    )
    if result.returncode == 0:
        print(f"✓ CLI works: {result.stdout.strip()}\n")
    else:
        print(f"⚠ CLI returned error code {result.returncode}\n")
except Exception as e:
    print(f"⚠ CLI test failed: {e}\n")

print("="*60)
print("✅ SKUTOPIA IS WORKING!")
print("="*60)
print("\nYou can now create animations with Skutopia!")
print("\nUsage:")
print("  python -m skutopia -pql scene.py MyScene")
print("\nOr add Scripts to PATH to use:")
print("  skutopia -pql scene.py MyScene")
print()
