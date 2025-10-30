#!/usr/bin/env python3
"""
Convert a list of quotes to CSV format for Thoughts app import.

CSV Format Specifications:
- Columns: text, author, kind
- Delimiter: Semicolon (;)
- Text qualifier: Double quotes (")
- Character encoding: UTF-8
- kind: "Quote" or "Thought"
"""

import csv
import json
import argparse
from pathlib import Path
from typing import List, Dict


def quotes_to_csv(quotes: List[Dict[str, str]], output_file: str, kind: str = "Quote"):
    """
    Convert a list of quotes to CSV format.

    Args:
        quotes: List of dictionaries with 'text' and 'author' keys
        output_file: Path to the output CSV file
        kind: Type of entry - "Quote" or "Thought" (default: "Quote")
    """
    if kind not in ["Quote", "Thought"]:
        raise ValueError("kind must be either 'Quote' or 'Thought'")

    with open(output_file, 'w', encoding='utf-8', newline='') as csvfile:
        writer = csv.DictWriter(
            csvfile,
            fieldnames=['text', 'author', 'kind'],
            delimiter=';',
            quotechar='"',
            quoting=csv.QUOTE_ALL
        )

        # Write header
        writer.writeheader()

        # Write quotes
        for quote in quotes:
            writer.writerow({
                'text': quote.get('text', ''),
                'author': quote.get('author', ''),
                'kind': kind
            })

    print(f"✓ Successfully created CSV file: {output_file}")
    print(f"  Total entries: {len(quotes)}")


def read_quotes_from_json(json_file: str) -> List[Dict[str, str]]:
    """
    Read quotes from a JSON file.

    Expected JSON format:
    [
        {"text": "Quote text here", "author": "Author Name"},
        {"text": "Another quote", "author": "Another Author"}
    ]
    """
    with open(json_file, 'r', encoding='utf-8') as f:
        quotes = json.load(f)

    if not isinstance(quotes, list):
        raise ValueError("JSON file must contain a list of quotes")

    return quotes


def main():
    parser = argparse.ArgumentParser(
        description='Convert quotes to CSV format for Thoughts app import',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  # Convert from JSON file
  python quotes_to_csv.py quotes.json -o output.csv

  # Specify kind as "Thought"
  python quotes_to_csv.py quotes.json -o output.csv -k Thought

JSON Input Format:
  [
    {"text": "Quote text here", "author": "Author Name"},
    {"text": "Another quote", "author": "Another Author"}
  ]
        """
    )

    parser.add_argument(
        'input_file',
        help='Input JSON file containing quotes'
    )
    parser.add_argument(
        '-o', '--output',
        required=True,
        help='Output CSV file path'
    )
    parser.add_argument(
        '-k', '--kind',
        choices=['Quote', 'Thought'],
        default='Quote',
        help='Type of entry: Quote or Thought (default: Quote)'
    )

    args = parser.parse_args()

    # Validate input file exists
    if not Path(args.input_file).exists():
        print(f"Error: Input file '{args.input_file}' not found")
        return 1

    try:
        # Read quotes from JSON
        quotes = read_quotes_from_json(args.input_file)

        # Convert to CSV
        quotes_to_csv(quotes, args.output, args.kind)

        return 0

    except Exception as e:
        print(f"Error: {e}")
        return 1


if __name__ == '__main__':
    exit(main())
