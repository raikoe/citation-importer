# Quotes to CSV Converter

A simple Python script that converts a list of quotes to CSV format for import into the Thoughts app.

## Features

- Converts quotes from JSON format to CSV
- Follows Thoughts app CSV specifications:
  - Semicolon (`;`) delimiter
  - Double quotes (`"`) as text qualifier
  - UTF-8 character encoding
  - Supports both "Quote" and "Thought" kinds

## Installation

No additional dependencies required - uses only Python standard library.

Requirements:
- Python 3.6 or higher

## Usage

### Basic Usage

```bash
python quotes_to_csv.py input.json -o output.csv
```

### Specify Kind as "Thought"

```bash
python quotes_to_csv.py input.json -o output.csv -k Thought
```

### Command Line Options

- `input_file`: Input JSON file containing quotes (required)
- `-o, --output`: Output CSV file path (required)
- `-k, --kind`: Type of entry: "Quote" or "Thought" (default: "Quote")

## Input Format

The input should be a JSON file containing an array of quote objects. Each quote object must have `text` and `author` fields.

### Example JSON Input

```json
[
  {
    "text": "The only way to do great work is to love what you do.",
    "author": "Steve Jobs"
  },
  {
    "text": "Life is what happens when you're busy making other plans.",
    "author": "John Lennon"
  }
]
```

## Output Format

The script generates a CSV file with the following format:

- **Columns**: text, author, kind
- **Delimiter**: Semicolon (`;`)
- **Text Qualifier**: Double quotes (`"`)
- **Encoding**: UTF-8

### Example CSV Output

```
"text";"author";"kind"
"The only way to do great work is to love what you do.";"Steve Jobs";"Quote"
"Life is what happens when you're busy making other plans.";"John Lennon";"Quote"
```

## Example

Try the included sample file:

```bash
python quotes_to_csv.py sample_quotes.json -o my_quotes.csv
```

This will convert the sample quotes to a CSV file named `my_quotes.csv`.

## CSV Specifications

The CSV format follows the Thoughts app specifications:

| Specification | Value |
|--------------|-------|
| Delimiter | Semicolon (`;`) |
| Text Qualifier | Double quotes (`"`) |
| Character Encoding | UTF-8 |
| Columns | text, author, kind |
| Kind Values | "Quote" or "Thought" |

## Programmatic Usage

You can also use the script as a module in your own Python code:

```python
from quotes_to_csv import quotes_to_csv

quotes = [
    {"text": "Your quote here", "author": "Author Name"},
    {"text": "Another quote", "author": "Another Author"}
]

quotes_to_csv(quotes, "output.csv", kind="Quote")
```

## License

This project is open source and available for use.