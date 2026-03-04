# URL Shortener CLI

A command-line tool to shorten URLs and generate QR codes. Built with Python, it provides a fast and efficient way to create shortened URLs directly from your terminal.

## Features

- **URL Shortening** - Shorten URLs using the is.gd API
- **QR Code Generation** - Generate QR codes for shortened URLs (display in terminal or save to file)
- **Clipboard Support** - Automatically copy shortened URLs to clipboard
- **History Management** - View and manage your URL shortening history
- **Auto-protocol Detection** - Automatically adds `https://` if no protocol is specified

## Requirements

- Python 3.6 or higher
- macOS (for clipboard functionality using `pbcopy`)

## Installation

### Quick Install (macOS/Linux/Windows)

```bash
pipx install git+https://github.com/hemanthsingh003/url-shortener.git
```

### Requirements

- Python 3.6 or higher
- [pipx](https://pipx.pypa.io/) (install via: `python -m pip install pipx`)

### Uninstall

```bash
pipx uninstall url-shortener-cli
```

## Usage

### Shorten a URL

```bash
url https://example.com/very/long/url
```

The tool automatically adds `https://` if no protocol is specified:
```bash
url example.com
```

### Shorten and Copy to Clipboard

```bash
url https://example.com -c
```

### Generate QR Code

Display QR code in terminal:
```bash
url https://example.com -q
```

Save QR code to a file:
```bash
url https://example.com --qr-file qrcode.png
```

### Combine Options

Shorten, copy to clipboard, and generate QR code:
```bash
url https://example.com -c -q
```

### View History

Display the last 50 shortened URLs:
```bash
url --list
```

### Clear History

Remove all history records:
```bash
url --clear
```

## Command-Line Options

| Option | Description |
|--------|-------------|
| `url` | URL to shorten (optional) |
| `-c, --copy` | Copy result to clipboard |
| `-l, --list` | Show shortening history |
| `--clear` | Clear all history |
| `-q, --qr` | Generate and display QR code in terminal |
| `--qr-file FILE` | Save QR code to specified file |

## Configuration

### History File

URL history is stored in `~/.urlshortener_history.json`. The tool keeps the last 50 shortened URLs.

### API Used

- **Primary**: [is.gd](https://is.gd/) - Fast and reliable URL shortening service

## Development

### Install Development Dependencies

```bash
pip install ruff black mypy
```

### Linting and Formatting

Run linter:
```bash
ruff check .
```

Format code:
```bash
black .
```

Type checking:
```bash
mypy .
```

Run all checks:
```bash
ruff check . && black --check . && mypy .
```

## Project Structure

```
url-shortener/
├── pyproject.toml          # Project metadata and dependencies
├── README.md               # This file
├── shorten/               # Main package
│   ├── __init__.py        # CLI logic and core functionality
│   └── __main__.py        # Module entry point
```

## License

MIT License

## Author

Hemanth
