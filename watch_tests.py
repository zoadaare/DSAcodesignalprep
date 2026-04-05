#!/usr/bin/env python3
"""
Script to run pytest in watch mode.
This will automatically re-run tests whenever you save changes to .py files.
"""

import subprocess
import sys
import os

def main():
    # Change to the script's directory
    script_dir = os.path.dirname(os.path.abspath(__file__))
    os.chdir(script_dir)

    print("Starting pytest-watch... Tests will run automatically on file changes.")
    print("Press Ctrl+C to stop watching.")
    print("-" * 60)

    try:
        # Run pytest-watch using ptw command
        subprocess.run(["ptw", "--runner", "pytest -v"])
    except KeyboardInterrupt:
        print("\nStopped watching for changes.")
    except Exception as e:
        print(f"Error: {e}")

if __name__ == "__main__":
    main()
