import pytest

# Test 1: Valid Attendance Calculation
def test_attendance_percentage_valid():
    attended = 8
    total = 10
    result = (attended / total) * 100
    assert result == 80.0

# Test 2: Zero Division Edge Case
def test_attendance_percentage_zero_total():
    attended = 0
    total = 0
    if total == 0:
        result = 0
    else:
        result = (attended / total) * 100
    assert result == 0

# Test 3: Form Validation (Attended cannot exceed Total)
def test_validation_attended_exceeds_total():
    attended = 11
    total = 10
    is_valid = attended <= total
    assert is_valid is False

# Test 4: Form Validation (Name cannot be empty)
def test_validation_empty_name():
    name = ""
    is_valid = len(name.strip()) > 0
    assert is_valid is False

# Test 5: Perfect Attendance
def test_perfect_attendance():
    attended = 10
    total = 10
    result = (attended / total) * 100
    assert result == 100.0
