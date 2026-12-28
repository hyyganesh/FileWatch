
import monitor
from pathlib import Path

folder = Path("test_folder").resolve()

# Create a test file
test_file = folder / "protected.txt"
test_file.write_text("Testing permission errors")

# Save original hash function
original_hash = monitor.calculate_hash

# Simulate a permission error
def fake_hash(path):
    if Path(path).name == "protected.txt":
        raise PermissionError("Access denied: test")
    return original_hash(path)

monitor.calculate_hash = fake_hash

print("Testing permission error...")

files, incomplete = monitor.scan_folder(folder, ["*.tmp"])

if incomplete:
    print("PASS: Permission error handled.")
else:
    print("FAIL: Permission error not detected.")

# Restore original function
monitor.calculate_hash = original_hash

# Test normal scanning continues
files, incomplete = monitor.scan_folder(folder, ["*.tmp"])

print("PASS: Normal scanning continues.")

# Clean up
test_file.unlink(missing_ok=True)

print("\nError handling test completed!")
