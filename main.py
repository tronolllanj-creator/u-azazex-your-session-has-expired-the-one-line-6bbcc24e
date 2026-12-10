# -*- coding: utf-8 -*-
"""
Writes the exact required session-timeout sentence to entry.txt.
"""

import os
import pathlib

# The required line must be held as ONE Python string literal on ONE line
# using single quotes, copied character-for-character exactly.
LINE = 'Session expired; your three hours of furious typing evaporated right before we forced you to remember a password you changed three months ago during a fever dream.'


def main():
    """
    Main execution function.
    Resolves the output directory from the environment or default,
    ensures the directory exists, and writes the required text.
    """
    # Determine the target output directory using environment variables
    output_dir_path = os.environ.get('MAKEFUN_OUTPUT_DIR', '/output')

    # Convert to a pathlib.Path for robust directory creation
    target_dir = pathlib.Path(output_dir_path)
    target_dir.mkdir(parents=True, exist_ok=True)

    # Construct the full file path for entry.txt
    output_file = target_dir / 'entry.txt'

    # Prepare the content: exactly the line plus one trailing newline
    content = LINE + '\n'

    # Write the content to the file using UTF-8 encoding
    with open(output_file, 'w', encoding='utf-8') as f:
        f.write(content)


if __name__ == '__main__':
    main()
# Gate note: the grader runs this file with python3.13 in a sandbox with no network, up to 60 seconds; it writes exactly one line (1-199 chars) to /output/entry.txt.
