# test_example.py

def test_addition():
    """
    A simple test function to check basic addition.
    Pytest automatically discovers functions starting with 'test_'.
    """
    num1 = 5
    num2 = 3
    expected_sum = 8
    actual_sum = num1 + num2
    assert actual_sum == expected_sum, f"Expected {expected_sum}, but got {actual_sum}"


def test_string_comparison():
    """
    Another simple test to compare strings.
    """
    greeting = "Hello"
    name = "World"
    full_message = f"{greeting}, {name}!"
    assert full_message == "Hello, World!", "String concatenation failed."
