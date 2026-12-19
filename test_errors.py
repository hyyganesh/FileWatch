
from pathlib import Path
from filewatch import hash_file

folder = Path(__file__).resolve().parent / "test_folder"

# Test 1: Missing file
print("\nTEST 1: Missing file")

missing_file = folder / "missing.txt"
result = hash_file(missing_file)

if result is None:
    print("PASS: Missing file handled safely.")

# Test 2: Existing file
print("\nTEST 2: Existing file")

existing_file = folder / "file1.txt"
result = hash_file(existing_file)

if result:
    print("PASS: Existing file hashed successfully.")

print("\nError handling tests completed!")
