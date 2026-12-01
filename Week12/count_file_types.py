"""Count files by extension in one folder. Subfolders are not scanned."""
import argparse
from collections import Counter
import os
import sys


def count_files(folder):
    """Return extension counts and the number of files that could not be checked."""
    counts = Counter()
    errors = 0
    # A context manager closes the folder scan even if an error occurs.
    with os.scandir(folder) as entries:
        for entry in entries:
            try:
                # Skip folders and symbolic links.
                if entry.is_file(follow_symlinks=False):
                    extension = os.path.splitext(entry.name)[1].lower()
                    counts[extension or '(no extension)'] += 1
            except OSError as error:
                errors += 1
                print(f'ERROR: Cannot check {entry.name}: {error}', file=sys.stderr)
    return counts, errors


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('folder', help='Folder to check')
    args = parser.parse_args()
    try:
        counts, errors = count_files(args.folder)
    except OSError as error:
        # Handle missing folders, invalid paths, and access problems.
        print(f'ERROR: Cannot read folder: {error}', file=sys.stderr)
        return 1

    print('FILE TYPE COUNTS')
    for extension, number in sorted(counts.items()):
        print(f'{extension}: {number}')
    if not counts:
        print('No files found.')
    print(f'Total files: {sum(counts.values())}')
    print(f'Errors: {errors}')
    return 1 if errors else 0


if __name__ == '__main__':
    sys.exit(main())
