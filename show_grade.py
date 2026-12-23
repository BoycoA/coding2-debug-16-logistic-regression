"""Display your Homework 4 mark: uv run python show_grade.py."""

from hashlib import sha256

SALT = "208b3a0b8bfbbf4be3f74da8107d7252"
GRADE_HASH = "631a4f9edc916e9fc180f69d9bbee686f9f4ee641df05f70cf6059571005cea1"

# Match the stored hash against possible whole- and half-point marks.
for half_points in range(201):
    mark = f"{half_points / 2:g}"
    candidate = sha256(f"{SALT}:{mark}".encode("utf-8")).hexdigest()
    if candidate == GRADE_HASH:
        print(f"Homework 4: {mark}/100")
        break
else:
    raise RuntimeError("The mark could not be verified. Please contact the instructor.")
