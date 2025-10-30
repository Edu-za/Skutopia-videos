"""Quick test to verify Skutopia installation"""

print("Testing Skutopia installation...")
print("=" * 60)

# Test 1: Import skutopia
try:
    import skutopia
    print("✓ Successfully imported skutopia")
    print(f"  Version: {skutopia.__version__}")
    print(f"  Location: {skutopia.__file__}")
except ImportError as e:
    print(f"✗ Failed to import skutopia: {e}")
    exit(1)

# Test 2: Import common classes
try:
    from skutopia import Scene, Circle, Square, Text
    print("✓ Successfully imported Scene, Circle, Square, Text")
except ImportError as e:
    print(f"✗ Failed to import classes: {e}")
    exit(1)

# Test 3: Import animations
try:
    from skutopia.animation import Create, Transform, Write
    print("✓ Successfully imported Create, Transform, Write")
except ImportError as e:
    print(f"✗ Failed to import animations: {e}")
    exit(1)

# Test 4: Create a simple scene
try:
    class TestScene(Scene):
        def construct(self):
            circle = Circle()
    
    print("✓ Successfully created test scene class")
except Exception as e:
    print(f"✗ Failed to create scene: {e}")
    exit(1)

print("=" * 60)
print("✅ All tests passed! Skutopia is working correctly!")
print("")
print("You can now use Skutopia:")
print("  python -m skutopia -pql scene.py MyScene")
print("")
