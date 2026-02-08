#!/usr/bin/env python3
"""
Hello World - A simple CLI tool
"""

import argparse
import sys


def greet(name: str, language: str = "en") -> str:
    """Generate a greeting message"""
    greetings = {
        "en": f"Hello, {name}!",
        "zh": f"你好，{name}！",
        "es": f"¡Hola, {name}!",
        "fr": f"Bonjour, {name}!",
    }
    return greetings.get(language, greetings["en"])


def main():
    parser = argparse.ArgumentParser(
        description="A simple greeting CLI tool",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  python hello.py Alice
  python hello.py Bob --language zh
  python hello.py Charlie -l es
        """
    )
    
    parser.add_argument(
        "name",
        help="Your name"
    )
    
    parser.add_argument(
        "-l", "--language",
        choices=["en", "zh", "es", "fr"],
        default="en",
        help="Language for greeting (default: en)"
    )
    
    parser.add_argument(
        "-v", "--version",
        action="version",
        version="hello-world 1.0.0"
    )
    
    args = parser.parse_args()
    
    message = greet(args.name, args.language)
    print(message)
    
    return 0


if __name__ == "__main__":
    sys.exit(main())
