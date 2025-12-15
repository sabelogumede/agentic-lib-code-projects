#!/usr/bin/env python3
"""
Setup verification script for Agent Project.
Run this to verify your installation and configuration.
"""

import sys
import os


def check_mark(passed):
    return "✓" if passed else "✗"


def main():
    print("=" * 60)
    print("Agent Project - Setup Verification")
    print("=" * 60)
    print()

    checks_passed = 0
    total_checks = 0

    # Check 1: Python version
    total_checks += 1
    python_version = sys.version_info
    python_ok = python_version.major == 3 and python_version.minor >= 8
    print(f"{check_mark(python_ok)} Python Version: {
        python_version.major}.{python_version.minor}.{python_version.micro}"
        )
    if python_ok:
        checks_passed += 1
    else:
        print("  ⚠️  Python 3.8+ required")
    print()

    # Check 2: Required packages
    total_checks += 1
    packages = ["openai", "dotenv", "httpx"]
    all_packages_ok = True

    for package in packages:
        module_name = "python_dotenv" if package == "dotenv" else package
        try:
            __import__(module_name)
            print(f"  {check_mark(True)} {package} installed")
        except ImportError:
            print(f"  {check_mark(False)} {package} NOT installed")
            all_packages_ok = False

    if all_packages_ok:
        checks_passed += 1
        print(f"{check_mark(True)} All required packages installed")
    else:
        print(f"{check_mark(False)} Some packages missing")
        print("  Run: pip install -r requirements.txt")
    print()

    # Check 3: Environment file
    total_checks += 1
    env_exists = os.path.exists(".env")
    print(f"{check_mark(env_exists)} .env file exists")
    if env_exists:
        checks_passed += 1
    else:
        print("  ⚠️  Create .env file: cp .env.example .env")
    print()

    # Check 4: API Key
    total_checks += 1
    from dotenv import load_dotenv
    load_dotenv()

    api_key = os.getenv("OPENAI_API_KEY")
    has_api_key = (
        api_key and api_key != "your-api-key-here" and api_key.strip() != ""
    )
    print(f"{check_mark(has_api_key)} OpenAI API Key configured")

    if not has_api_key:
        print("  ⚠️  Add your API key to .env file")
        print("  Get your key from: https://platform.openai.com/api-keys")
    else:
        checks_passed += 1
        print(f"  Key starts with: {api_key[:10]}...")
    print()

    # Check 5: Configuration loads
    total_checks += 1
    try:
        from config import client, DEFAULT_MODEL
        print(f"{check_mark(True)} Configuration module loads successfully")
        print(f"  Model: {DEFAULT_MODEL}")
        checks_passed += 1
    except Exception as e:
        print(f"{check_mark(False)} Configuration module failed to load")
        print(f"  Error: {e}")
    print()

    # Check 6: Test API connection (if key is set)
    if has_api_key:
        total_checks += 1
        try:
            print("Testing OpenAI API connection...")
            response = client.chat.completions.create(
                model="gpt-3.5-turbo",
                messages=[{"role": "user", "content": "Say 'test'"}],
                max_tokens=5
            )
            print(f"{check_mark(True)} OpenAI API connection successful")
            print(f"  Response: {response.choices[0].message.content}")
            checks_passed += 1
        except Exception as e:
            print(f"{check_mark(False)} OpenAI API connection failed")
            print(f"  Error: {e}")
        print()

    # Summary
    print("=" * 60)
    print(f"Setup Status: {checks_passed}/{total_checks} checks passed")
    print("=" * 60)

    if checks_passed == total_checks:
        print("✓ All checks passed! You're ready to use the Agent Project.")
        print("\nNext steps:")
        print("  python main.py         # Run the main application")
        print("  python -m pytest       # Run tests (if available)")
        return 0
    else:
        print("⚠️  Some checks failed. Please fix the issues above.")
        print("\nSetup guide: docs/getting-started.md")
        print("Troubleshooting: docs/troubleshooting.md")
        return 1


if __name__ == "__main__":
    sys.exit(main())
