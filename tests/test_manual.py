import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "src"))

from student_toolkit.server import calculate_percentage


def show(label, func):
    print("---", label, "---")
    
    try:
        result = func()
        print(result)
    except ValueError as e:
        print("ValueError:", e)
    except TypeError as e:
        print("TypeError:", e)
    print()


# Valid: 378 / 450
show("378 / 450", lambda: calculate_percentage(378, 450))

# Valid: 0 / 450
show("0 / 450", lambda: calculate_percentage(0, 450))

# Valid: 450 / 450
show("450 / 450", lambda: calculate_percentage(450, 450))

# Invalid: total_marks = 0
show("450 / 0", lambda: calculate_percentage(450, 0))

# Invalid: negative marks
show("-10 / 450", lambda: calculate_percentage(-10, 450))

# Invalid: obtained > total
show("500 / 450", lambda: calculate_percentage(500, 450))

# Invalid: wrong type (string)
show("'abc' / 450", lambda: calculate_percentage("abc", 450))

# Invalid: boolean (should be rejected)
show("True / 450", lambda: calculate_percentage(True, 450))

print("All manual tests completed.")
