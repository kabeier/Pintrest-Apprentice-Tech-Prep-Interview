"""
Tests for Part 1: format_tags without using the limit argument.

Run with:
    pytest test_nolimit.py
"""

from solution import format_tags


def test_empty_list_returns_empty_string():
    assert format_tags([]) == ""


def test_one_tag_returns_tag():
    assert format_tags(["animal"]) == "animal"


def test_two_tags_uses_and_without_comma():
    assert format_tags(["animal", "dog"]) == "animal and dog"


def test_three_tags_uses_commas_and_and():
    assert format_tags(["animal", "dog", "cat"]) == "animal, dog and cat"


def test_many_tags_uses_commas_and_and():
    assert (
        format_tags(["animal", "dog", "cat", "bird", "fish"])
        == "animal, dog, cat, bird and fish"
    )


def test_preserves_original_order():
    assert format_tags(["zebra", "ant", "fish"]) == "zebra, ant and fish"


def test_does_not_modify_original_list():
    tags = ["animal", "dog", "cat"]
    format_tags(tags)
    assert tags == ["animal", "dog", "cat"]
