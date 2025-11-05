#!/usr/bin/env python3
import argparse
import sys
import time

def add(a, b):
    return a + b

def multiply(a, b):
    return a * b

def main():
    parser = argparse.ArgumentParser(
        description="Simple CLI App - Exemple DevOps (Build, Test, Docker, Jenkins)"
    )
    parser.add_argument("operation", choices=["add", "multiply"], help="Operation to perform")
    parser.add_argument("a", type=float, help="First number")
    parser.add_argument("b", type=float, help="Second number")

    args = parser.parse_args()

    print("🔧 Starting computation...")
    time.sleep(1)

    if args.operation == "add":
        result = add(args.a, args.b)
    elif args.operation == "multiply":
        result = multiply(args.a, args.b)
    else:
        print("❌ Invalid operation", file=sys.stderr)
        sys.exit(1)

    print(f"✅ Result: {result}")

if __name__ == "__main__":
    main()
