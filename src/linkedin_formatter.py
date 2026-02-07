"""
LinkedIn Text Formatter

Converts plain text with markdown-style formatting into Unicode characters
for LinkedIn posts. Uses Unicode Mathematical Alphanumeric Symbols (U+1D400–U+1D7FF)
which visually appear as bold/italic but are different Unicode characters.
"""

import re

# Unicode Mathematical Bold (U+1D400-U+1D433)
BOLD_MAP = {}
# Uppercase A-Z: U+1D400 to U+1D419
for i, char in enumerate('ABCDEFGHIJKLMNOPQRSTUVWXYZ'):
    BOLD_MAP[char] = chr(0x1D400 + i)
# Lowercase a-z: U+1D41A to U+1D433
for i, char in enumerate('abcdefghijklmnopqrstuvwxyz'):
    BOLD_MAP[char] = chr(0x1D41A + i)
# Bold digits 0-9: U+1D7CE to U+1D7D7
for i, char in enumerate('0123456789'):
    BOLD_MAP[char] = chr(0x1D7CE + i)

# Unicode Mathematical Italic (U+1D434-U+1D467)
ITALIC_MAP = {}
# Uppercase A-Z: U+1D434 to U+1D44D
for i, char in enumerate('ABCDEFGHIJKLMNOPQRSTUVWXYZ'):
    ITALIC_MAP[char] = chr(0x1D434 + i)
# Lowercase a-z: U+1D44E to U+1D467 (note: 'h' has special case)
for i, char in enumerate('abcdefghijklmnopqrstuvwxyz'):
    if char == 'h':
        # Mathematical italic small h is at U+210E (Planck constant)
        ITALIC_MAP[char] = chr(0x210E)
    else:
        ITALIC_MAP[char] = chr(0x1D44E + i)

# Unicode Mathematical Bold Italic (U+1D468-U+1D49B)
BOLD_ITALIC_MAP = {}
# Uppercase A-Z: U+1D468 to U+1D481
for i, char in enumerate('ABCDEFGHIJKLMNOPQRSTUVWXYZ'):
    BOLD_ITALIC_MAP[char] = chr(0x1D468 + i)
# Lowercase a-z: U+1D482 to U+1D49B
for i, char in enumerate('abcdefghijklmnopqrstuvwxyz'):
    BOLD_ITALIC_MAP[char] = chr(0x1D482 + i)
# Bold italic uses bold digits
for i, char in enumerate('0123456789'):
    BOLD_ITALIC_MAP[char] = chr(0x1D7CE + i)


def text_to_bold(text: str) -> str:
    """
    Convert plain text to Unicode bold characters.

    Args:
        text: Plain text string to convert

    Returns:
        String with alphabetic and numeric characters converted to bold Unicode
    """
    return ''.join(BOLD_MAP.get(char, char) for char in text)

def text_to_italic(text: str) -> str:
    """
    Convert plain text to Unicode italic characters.

    Args:
        text: Plain text string to convert

    Returns:
        String with alphabetic characters converted to italic Unicode
    """
    return ''.join(ITALIC_MAP.get(char, char) for char in text)


def text_to_bold_italic(text: str) -> str:
    """
    Convert plain text to Unicode bold italic characters.

    Args:
        text: Plain text string to convert

    Returns:
        String with alphabetic and numeric characters converted to bold italic Unicode
    """
    return ''.join(BOLD_ITALIC_MAP.get(char, char) for char in text)


def format_linkedin_post(text: str) -> str:
    """
    Parse markdown-style formatting and convert to LinkedIn-compatible Unicode.

    Supports:
        - **text** or __text__ for bold
        - *text* or _text_ for italic
        - ***text*** for bold italic

    Args:
        text: Text with markdown-style formatting

    Returns:
        Text with markdown converted to Unicode styled characters
    """
    # Process bold italic first (***text*** or ___text___)
    text = re.sub(
        r'\*\*\*(.+?)\*\*\*',
        lambda m: text_to_bold_italic(m.group(1)),
        text
    )
    text = re.sub(
        r'___(.+?)___',
        lambda m: text_to_bold_italic(m.group(1)),
        text
    )

    # Process bold (**text** or __text__)
    text = re.sub(
        r'\*\*(.+?)\*\*',
        lambda m: text_to_bold(m.group(1)),
        text
    )
    text = re.sub(
        r'__(.+?)__',
        lambda m: text_to_bold(m.group(1)),
        text
    )

    text = re.sub(
        r'\*(.+?)\*',
        lambda m: text_to_italic(m.group(1)),
        text
    )
    text = re.sub(
        r'(?<!\w)_(.+?)_(?!\w)',
        lambda m: text_to_italic(m.group(1)),
        text
    )

    return text