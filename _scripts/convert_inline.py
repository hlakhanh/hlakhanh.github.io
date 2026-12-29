import re
from pathlib import Path

import argparse
import sys

def convert_math(text):
    # Temporarily protect fenced code blocks
    code_blocks = []

    def protect_code(match):
        code_blocks.append(match.group(0))
        return f"@@CODE_BLOCK_{len(code_blocks) - 1}@@"

    text = re.sub(
        r"(```.*?```|~~~.*?~~~)",
        protect_code,
        text,
        flags=re.DOTALL
    )

    # Protect inline code
    inline_code = []

    def protect_inline(match):
        inline_code.append(match.group(0))
        return f"@@INLINE_CODE_{len(inline_code) - 1}@@"

    text = re.sub(r"`+[^`]*`+", protect_inline, text)

    # Convert single-dollar math only
    text = re.sub(
        r"(?<!\\)(?<!\$)\$(?!\$)(.+?)(?<!\$)\$(?!\$)",
        lambda m: r"\(" + m.group(1) + r"\)",
        text
    )

    # Restore inline code
    for i, code in enumerate(inline_code):
        text = text.replace(f"@@INLINE_CODE_{i}@@", code)

    # Restore fenced code blocks
    for i, code in enumerate(code_blocks):
        text = text.replace(f"@@CODE_BLOCK_{i}@@", code)

    return text

if __name__ == "__main__":
    parser = argparse.ArgumentParser(
        description="Convert single-dollar math ($...$) to inline LaTeX math (\\(...\\))."
    )

    parser.add_argument(
        "input",
        type=Path,
        help="Path to the input Markdown file"
    )

    parser.add_argument(
        "-o", "--output",
        type=Path,
        help="Path to the output file (defaults to stdout)"
    )

    args = parser.parse_args()

    try:
        text = args.input.read_text(encoding="utf-8")
        converted = convert_math(text)

        if args.output:
            args.output.write_text(converted, encoding="utf-8")
        else:
            sys.stdout.write(converted)

    except FileNotFoundError:
        parser.error(f"Input file not found: {args.input}")
    except PermissionError:
        parser.error("Permission denied while accessing a file.")