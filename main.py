# P1 Pure function and Try-Except
### Group Name: Ali Alibrahimi
##### Project Assignment to Practice Try-Except Exceptions #####
## Project Theme: Student Grade Tracker
## For this assignment, we designed and implemented a small collection of
## pure functions related to our team's project.


##### Function 1: A decision-making function using conditionals #####
## Takes input data and returns a transformed version.
def normalize_score(raw_score, max_score):
    """
    Convert a raw score into a normalized percentage (0-100).

    Uses conditional logic to clamp out-of-range values so the
    transformed result is always a valid percentage.

    Parameters:
        raw_score (float): The points the student earned.
        max_score (float): The total points possible on the assignment.

    Returns:
        float: The score as a percentage between 0.0 and 100.0.
    """
    if max_score <= 0:
        return 0.0
    percentage = (raw_score / max_score) * 100
    if percentage < 0:
        return 0.0
    elif percentage > 100:
        return 100.0
    else:
        return percentage


# Test cases for Function 1
assert normalize_score(85, 100) == 85.0
assert normalize_score(120, 100) == 100.0     # clamps above max


##### Function 2: Classification using if / elif / else #####
## Uses if, elif, and/or else to classify or evaluate something.
def classify_letter_grade(percentage):
    """
    Classify a numeric percentage into a letter grade.

    Parameters:
        percentage (float): A score between 0 and 100.

    Returns:
        str: The corresponding letter grade ('A', 'B', 'C', 'D', or 'F').
    """
    if percentage >= 90:
        return "A"
    elif percentage >= 80:
        return "B"
    elif percentage >= 70:
        return "C"
    elif percentage >= 60:
        return "D"
    else:
        return "F"


# Test cases for Function 2
assert classify_letter_grade(95) == "A"
assert classify_letter_grade(45) == "F"


##### Function 3: A function that uses try-except #####
## Safely handles invalid input and returns a meaningful result without crashing.
def safe_parse_score(value):
    """
    Safely convert a value to a float score.

    Returns None if the value cannot be converted, instead of
    raising an exception. This protects the program from crashing
    on malformed CSV rows or user input.

    Parameters:
        value: Any input that should be interpreted as a numeric score.

    Returns:
        float or None: The parsed score, or None if parsing failed.
    """
    try:
        return float(value)
    except (ValueError, TypeError):
        return None


# Test cases for Function 3
assert safe_parse_score("88.5") == 88.5
assert safe_parse_score("not a number") is None


##### Function 4: A function that works with a collection #####
## Processes a collection (list) and returns a result.
def average_score(scores):
    """
    Compute the average of a list of numeric scores.

    Skips any non-numeric entries so a single bad value doesn't
    invalidate the entire calculation.

    Parameters:
        scores (list): A list (or tuple) of numbers.

    Returns:
        float: The average of the valid numeric scores, or 0.0 if none exist.
    """
    valid = [s for s in scores if isinstance(s, (int, float)) and not isinstance(s, bool)]
    if not valid:
        return 0.0
    return sum(valid) / len(valid)


# Test cases for Function 4
assert average_score([80, 90, 100]) == 90.0
assert average_score([]) == 0.0                  # empty list -> 0.0


##### Function 5: A function of our own design #####
## Determines whether a student is passing based on their score history.
def is_passing(scores, threshold=60.0):
    """
    Determine whether a student's average score meets a passing threshold.

    Combines the previous helpers: it averages the collection of scores
    and returns True only if the result reaches the threshold.

    Parameters:
        scores (list): A list of numeric scores.
        threshold (float): The minimum average required to pass. Defaults to 60.0.

    Returns:
        bool: True if the average is at or above the threshold, False otherwise.
    """
    return average_score(scores) >= threshold


# Test cases for Function 5
assert is_passing([70, 80, 90]) is True
assert is_passing([40, 50, 55]) is False


# If we got here, every assertion passed.
if __name__ == "__main__":
    print("All test cases passed.")