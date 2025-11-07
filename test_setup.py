"""
Test script to verify your setup is correct.
Run this before running the full demo.
"""

import sys
import os


def test_python_version():
    """Test if Python version is adequate."""
    print("Testing Python version...", end=" ")
    version = sys.version_info
    if version.major >= 3 and version.minor >= 8:
        print(f"✓ Python {version.major}.{version.minor}.{version.micro}")
        return True
    else:
        print(f"❌ Python {version.major}.{version.minor} (need 3.8+)")
        return False


def test_packages():
    """Test if required packages are installed."""
    print("\nTesting required packages...")
    packages = {
        "openai": "OpenAI API client",
        "anthropic": "Anthropic API client (optional)",
        "dotenv": "Environment variable loader"
    }

    all_good = True
    for package, description in packages.items():
        try:
            if package == "dotenv":
                __import__("dotenv")
            else:
                __import__(package)
            print(f"  ✓ {package:12} - {description}")
        except ImportError:
            print(f"  ❌ {package:12} - {description} - NOT INSTALLED")
            if package != "anthropic":  # Anthropic is optional
                all_good = False

    return all_good


def test_env_file():
    """Test if .env file exists and has an API key."""
    print("\nTesting .env configuration...")

    if not os.path.exists(".env"):
        print("  ❌ .env file not found")
        print("     Run: cp .env.example .env")
        return False

    print("  ✓ .env file exists")

    # Try to load .env
    try:
        from dotenv import load_dotenv
        load_dotenv()

        openai_key = os.getenv("OPENAI_API_KEY")
        anthropic_key = os.getenv("ANTHROPIC_API_KEY")

        if openai_key and openai_key != "sk-your-openai-key-here":
            print("  ✓ OpenAI API key configured")
            return True
        elif anthropic_key and anthropic_key != "sk-ant-your-anthropic-key-here":
            print("  ✓ Anthropic API key configured")
            return True
        else:
            print("  ❌ No valid API key found in .env")
            print("     Edit .env and add your API key")
            return False

    except Exception as e:
        print(f"  ❌ Error loading .env: {e}")
        return False


def test_tools():
    """Test if tools module works."""
    print("\nTesting tools module...")
    try:
        from tools import TOOLS, execute_tool
        print(f"  ✓ Tools module loaded ({len(TOOLS)} tools available)")

        # Test calculator
        result = execute_tool("calculate", {"expression": "2 + 2"})
        if "4" in result:
            print("  ✓ Calculator tool working")
        else:
            print(f"  ⚠️  Calculator test unexpected result: {result}")

        return True
    except Exception as e:
        print(f"  ❌ Error loading tools: {e}")
        return False


def main():
    """Run all tests."""
    print("="*60)
    print("  Mini AI Agent - Setup Test")
    print("="*60)
    print()

    results = []

    # Run tests
    results.append(("Python Version", test_python_version()))
    results.append(("Required Packages", test_packages()))
    results.append(("Environment Config", test_env_file()))
    results.append(("Tools Module", test_tools()))

    # Summary
    print("\n" + "="*60)
    print("  Test Summary")
    print("="*60)

    all_passed = True
    for test_name, passed in results:
        status = "✓ PASS" if passed else "❌ FAIL"
        print(f"  {status:8} - {test_name}")
        if not passed:
            all_passed = False

    print()

    if all_passed:
        print("🎉 All tests passed! You're ready to run the demo.")
        print("\nRun: python agent_demo.py")
    else:
        print("⚠️  Some tests failed. Please fix the issues above.")
        print("\nFor help:")
        print("  - See QUICKSTART.md for setup instructions")
        print("  - See README.md for detailed documentation")
        print("  - Run setup script: ./setup.sh (Mac/Linux) or setup.bat (Windows)")

    print("="*60)
    print()


if __name__ == "__main__":
    main()
