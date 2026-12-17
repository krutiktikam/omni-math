import pytest

from language_detect import detect_language


@pytest.mark.parametrize("prompt, expected", [
    # recorded in the smoke run: "lists" contains "ts" and was routed to JavaScript
    ("Write a python function that merges two sorted lists", "python"),
    ("Write a python function to count results in a list of points", "python"),
    ("Write a javascript function to reverse a string", "javascript"),
    ("Write a JS function that merges arrays", "javascript"),
    ("Write a TypeScript function that sorts numbers", "javascript"),
    ("Write a function that adds two numbers", "python"),
])
def test_detect_language(prompt, expected):
    assert detect_language(prompt) == expected