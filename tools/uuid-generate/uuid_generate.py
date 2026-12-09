import argparse
import uuid

p = argparse.ArgumentParser(description="Generate random version-4 UUIDs, one per line.")
p.add_argument("--count", type=int, default=1)
a = p.parse_args()
if not 1 <= a.count <= 10000:
    p.error("count must be between 1 and 10000")
for _ in range(a.count):
    print(uuid.uuid4())
