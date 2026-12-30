
import subprocess
import sys

print("\nRunning automated unit tests...\n")

test_result = subprocess.run([
    sys.executable,
    "-m",
    "unittest",
    "discover",
    "-s",
    "tests",
    "-v"
])

if test_result.returncode != 0:
    print("\nUnit tests failed. Evaluation stopped.")
    sys.exit(1)

print("\nRunning resume evaluation...\n")

evaluation_result = subprocess.run([
    sys.executable,
    "src/evaluator.py"
])

if evaluation_result.returncode != 0:
    print("\nEvaluation failed.")
    sys.exit(1)

print("\nAll checks completed successfully.")
