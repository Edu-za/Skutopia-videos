#!/usr/bin/env python3
"""
Skutopia Installation Verification Script
==========================================

This script performs comprehensive checks to verify that Skutopia
is installed correctly and functioning properly.

Usage:
    python verify_installation.py [--verbose]
"""

import sys
import subprocess
import argparse
from pathlib import Path


class SkutopiaVerifier:
    """Verifies Skutopia installation."""
    
    def __init__(self, verbose: bool = False):
        self.verbose = verbose
        self.tests_passed = 0
        self.tests_failed = 0
        self.warnings = []
    
    def print_header(self, text: str):
        """Print a section header."""
        print(f"\n{'='*60}")
        print(f"{text}")
        print(f"{'='*60}\n")
    
    def print_test(self, name: str, passed: bool, message: str = ""):
        """Print test result."""
        if passed:
            self.tests_passed += 1
            symbol = "✓"
            color = ""
        else:
            self.tests_failed += 1
            symbol = "✗"
            color = ""
        
        status = f"{symbol} {name}"
        print(f"{status:<50} {'PASS' if passed else 'FAIL'}")
        
        if message and (not passed or self.verbose):
            print(f"  → {message}")
    
    def test_python_version(self):
        """Test Python version."""
        self.print_header("Python Environment")
        
        version = sys.version_info
        version_str = f"{version.major}.{version.minor}.{version.micro}"
        
        if version.major >= 3 and version.minor >= 8:
            self.print_test(
                "Python version >= 3.8",
                True,
                f"Found Python {version_str}"
            )
            return True
        else:
            self.print_test(
                "Python version >= 3.8",
                False,
                f"Found Python {version_str}, need 3.8+"
            )
            return False
    
    def test_skutopia_import(self):
        """Test if skutopia can be imported."""
        self.print_header("Package Import Tests")
        
        try:
            import skutopia
            self.print_test(
                "Import skutopia",
                True,
                f"Version: {getattr(skutopia, '__version__', 'unknown')}"
            )
            return True
        except ImportError as e:
            self.print_test(
                "Import skutopia",
                False,
                f"ImportError: {e}"
            )
            return False
    
    def test_skutopia_submodules(self):
        """Test if skutopia submodules can be imported."""
        submodules = [
            "skutopia.scene",
            "skutopia.mobject",
            "skutopia.animation",
            "skutopia.camera",
            "skutopia.utils",
        ]
        
        all_passed = True
        for module in submodules:
            try:
                __import__(module)
                self.print_test(f"Import {module}", True)
            except ImportError as e:
                self.print_test(f"Import {module}", False, str(e))
                all_passed = False
        
        return all_passed
    
    def test_common_classes(self):
        """Test if common classes can be imported."""
        self.print_header("Common Classes Import Test")
        
        test_imports = [
            ("skutopia", "Scene"),
            ("skutopia", "Circle"),
            ("skutopia", "Square"),
            ("skutopia", "Text"),
            ("skutopia.animation", "Create"),
            ("skutopia.animation", "Transform"),
        ]
        
        all_passed = True
        for module, class_name in test_imports:
            try:
                mod = __import__(module, fromlist=[class_name])
                getattr(mod, class_name)
                self.print_test(f"Import {class_name} from {module}", True)
            except (ImportError, AttributeError) as e:
                self.print_test(
                    f"Import {class_name} from {module}",
                    False,
                    str(e)
                )
                all_passed = False
        
        return all_passed
    
    def test_cli_command(self):
        """Test if skutopia CLI command works."""
        self.print_header("CLI Command Tests")
        
        try:
            result = subprocess.run(
                ["skutopia", "--version"],
                capture_output=True,
                text=True,
                timeout=10
            )
            
            if result.returncode == 0:
                self.print_test(
                    "CLI command 'skutopia --version'",
                    True,
                    result.stdout.strip()
                )
                return True
            else:
                self.print_test(
                    "CLI command 'skutopia --version'",
                    False,
                    f"Exit code: {result.returncode}"
                )
                return False
        
        except FileNotFoundError:
            self.print_test(
                "CLI command 'skutopia --version'",
                False,
                "Command not found. Is skutopia in PATH?"
            )
            return False
        except subprocess.TimeoutExpired:
            self.print_test(
                "CLI command 'skutopia --version'",
                False,
                "Command timed out"
            )
            return False
        except Exception as e:
            self.print_test(
                "CLI command 'skutopia --version'",
                False,
                str(e)
            )
            return False
    
    def test_cli_help(self):
        """Test if skutopia help command works."""
        try:
            result = subprocess.run(
                ["skutopia", "--help"],
                capture_output=True,
                text=True,
                timeout=10
            )
            
            if result.returncode == 0 and "skutopia" in result.stdout.lower():
                self.print_test("CLI command 'skutopia --help'", True)
                return True
            else:
                self.print_test(
                    "CLI command 'skutopia --help'",
                    False,
                    "Unexpected output"
                )
                return False
        
        except Exception as e:
            self.print_test("CLI command 'skutopia --help'", False, str(e))
            return False
    
    def test_no_manim_imports(self):
        """Test that old manim imports don't work (confirms clean rebrand)."""
        self.print_header("Rebranding Verification")
        
        try:
            import manim
            self.print_test(
                "Old 'manim' package NOT importable",
                False,
                "Warning: 'manim' is still importable. This may cause conflicts."
            )
            self.warnings.append(
                "Both 'manim' and 'skutopia' are installed. "
                "Consider uninstalling 'manim' to avoid conflicts."
            )
            return False
        except ImportError:
            self.print_test(
                "Old 'manim' package NOT importable",
                True,
                "Good! Only skutopia is available."
            )
            return True
    
    def test_dependencies(self):
        """Test if key dependencies are available."""
        self.print_header("Dependencies Check")
        
        dependencies = [
            "numpy",
            "scipy",
            "PIL",  # Pillow
            "pycairo",
            "manimpango",
        ]
        
        all_passed = True
        for dep in dependencies:
            try:
                __import__(dep)
                self.print_test(f"Dependency: {dep}", True)
            except ImportError:
                self.print_test(
                    f"Dependency: {dep}",
                    False,
                    "Not installed (may be optional)"
                )
                # Don't fail for optional dependencies
                # all_passed = False
        
        return all_passed
    
    def test_create_simple_scene(self):
        """Test creating a simple scene object."""
        self.print_header("Functional Tests")
        
        try:
            from skutopia import Scene, Circle
            
            class TestScene(Scene):
                def construct(self):
                    circle = Circle()
            
            # Try to instantiate
            scene = TestScene()
            
            self.print_test(
                "Create Scene instance",
                True,
                "Scene object created successfully"
            )
            return True
        
        except Exception as e:
            self.print_test(
                "Create Scene instance",
                False,
                str(e)
            )
            return False
    
    def print_summary(self):
        """Print test summary."""
        self.print_header("Test Summary")
        
        total = self.tests_passed + self.tests_failed
        pass_rate = (self.tests_passed / total * 100) if total > 0 else 0
        
        print(f"Total tests: {total}")
        print(f"Passed: {self.tests_passed}")
        print(f"Failed: {self.tests_failed}")
        print(f"Pass rate: {pass_rate:.1f}%")
        
        if self.warnings:
            print(f"\n⚠ Warnings ({len(self.warnings)}):")
            for warning in self.warnings:
                print(f"  - {warning}")
        
        print()
        
        if self.tests_failed == 0:
            print("✅ All tests passed! Skutopia is ready to use.")
            return True
        else:
            print("❌ Some tests failed. Please review the errors above.")
            return False
    
    def run_all_tests(self):
        """Run all verification tests."""
        print("="*60)
        print("SKUTOPIA INSTALLATION VERIFICATION")
        print("="*60)
        
        # Run tests
        self.test_python_version()
        self.test_skutopia_import()
        self.test_skutopia_submodules()
        self.test_common_classes()
        self.test_cli_command()
        self.test_cli_help()
        self.test_no_manim_imports()
        self.test_dependencies()
        self.test_create_simple_scene()
        
        # Print summary
        success = self.print_summary()
        
        return success


def main():
    parser = argparse.ArgumentParser(
        description="Verify Skutopia installation"
    )
    parser.add_argument(
        '--verbose',
        action='store_true',
        help='Show detailed output for all tests'
    )
    
    args = parser.parse_args()
    
    verifier = SkutopiaVerifier(verbose=args.verbose)
    success = verifier.run_all_tests()
    
    sys.exit(0 if success else 1)


if __name__ == "__main__":
    main()
