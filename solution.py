"""
Pinterest-style Mock Interview Problem: Format Tags

You are given a list of tag strings and need to return a human-readable string.

Part 1: No limit
----------------
Write a function named format_tags that accepts a list of strings.

Examples:
    format_tags([])
    -> ""

    format_tags(["animal"])
    -> "animal"

    format_tags(["animal", "dog"])
    -> "animal and dog"

    format_tags(["animal", "dog", "cat"])
    -> "animal, dog and cat"

    format_tags(["animal", "dog", "cat", "bird", "fish"])
    -> "animal, dog, cat, bird and fish"

Rules:
    - If there are no tags, return an empty string.
    - If there is one tag, return just that tag.
    - If there are two tags, join them with " and ".
    - If there are three or more tags, use commas between all but the last tag,
      then use " and " before the final tag.

Part 2: With a limit
--------------------
Update format_tags so it can also accept an optional limit argument.

Examples:
    format_tags(["animal", "dog", "cat", "bird", "fish"], limit=3)
    -> "animal, dog, cat and 2 others"

    format_tags(["animal", "dog", "cat", "bird", "fish"], limit=4)
    -> "animal, dog, cat, bird and 1 other"

    format_tags(["animal", "dog", "cat"], limit=5)
    -> "animal, dog and cat"

    format_tags(["animal", "dog", "cat"], limit=1)
    -> "animal and 2 others"

Additional rules for limit:
    - limit is optional. If no limit is provided, format all tags normally.
    - If limit is greater than or equal to the number of tags, format all tags normally.
    - If limit is smaller than the number of tags, show only the first limit tags,
      then add "and X other(s)" where X is the number of hidden tags.
    - Use "other" when X is 1.
    - Use "others" when X is greater than 1.
    - For this exercise, if limit is 0, return "X others" where X is the total number of tags.
    - You may assume tags is always a list of strings.
    - You may assume limit is either None or a non-negative integer.

Suggested approach:
    1. First solve the no-limit version.
    2. Then think about how limit changes the list of visible tags.
    3. Be careful not to lose the count of hidden tags.
"""


def format_tags(tags, limit=None):
    """
    Return a human-readable string from a list of tags.

    Args:
        tags: list[str]
        limit: Optional[int]

    Returns:
        str
    """
    # TODO: Write your solution here.
    pass
