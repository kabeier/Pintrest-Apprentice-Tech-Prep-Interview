"""
Tests for Part 2: format_tags with the optional limit argument.

Run with:
    pytest test_limit.py

Or run all tests with:
    pytest
"""

from solution import format_tags


def test_limit_three_hides_two_tags():
    assert (
        format_tags(["animal", "dog", "cat", "bird", "fish"], limit=3)
        == "animal, dog, cat and 2 others"
    )


def test_limit_four_hides_one_tag():
    assert (
        format_tags(["animal", "dog", "cat", "bird", "fish"], limit=4)
        == "animal, dog, cat, bird and 1 other"
    )


def test_limit_one_hides_remaining_tags():
    assert (
        format_tags(["animal", "dog", "cat", "bird", "fish"], limit=1)
        == "animal and 4 others"
    )


def test_limit_zero_returns_only_hidden_count():
    assert (
        format_tags(["animal", "dog", "cat", "bird", "fish"], limit=0)
        == "5 others"
    )


def test_limit_equal_to_length_formats_normally():
    assert (
        format_tags(["animal", "dog", "cat"], limit=3)
        == "animal, dog and cat"
    )


def test_limit_greater_than_length_formats_normally():
    assert (
        format_tags(["animal", "dog", "cat"], limit=10)
        == "animal, dog and cat"
    )


def test_limit_with_empty_list_returns_empty_string():
    assert format_tags([], limit=3) == ""


def test_limit_zero_with_empty_list_returns_empty_string():
    assert format_tags([], limit=0) == ""


def test_limit_does_not_modify_original_list():
    tags = ["animal", "dog", "cat", "bird", "fish"]
    format_tags(tags, limit=3)
    assert tags == ["animal", "dog", "cat", "bird", "fish"]
