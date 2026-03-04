#!/usr/bin/env python3
import argparse
import json
import os
import subprocess
import sys
import urllib.parse
import urllib.request

import qrcode

HISTORY_FILE = os.path.expanduser("~/.urlshortener_history.json")

def load_history():
    if os.path.exists(HISTORY_FILE):
        with open(HISTORY_FILE, "r") as f:
            return json.load(f)
    return []

def save_history(history):
    with open(HISTORY_FILE, "w") as f:
        json.dump(history, f, indent=2)

def copy_to_clipboard(text):
    subprocess.run(["pbcopy"], input=text.encode(), check=True)

def shorten_url_isgd(url):
    api_url = f"https://is.gd/create.php?format=simple&url={urllib.parse.quote(url)}"
    try:
        req = urllib.request.Request(api_url, headers={"User-Agent": "Mozilla/5.0"})
        with urllib.request.urlopen(req, timeout=10) as response:
            result = response.read().decode("utf-8")
            if result.startswith("Error:"):
                return None, result
            return result, None
    except Exception as e:
        return None, str(e)

def shorten_url_tinyurl(url):
    api_url = f"https://tinyurl.com/api-create.php?url={urllib.parse.quote(url)}"
    try:
        with urllib.request.urlopen(api_url, timeout=10) as response:
            result = response.read().decode("utf-8")
            return result, None
    except Exception as e:
        return None, str(e)

def shorten_url(url):
    short_url, error = shorten_url_isgd(url)
    return short_url, error

def list_history():
    history = load_history()
    if not history:
        print("No history found.")
        return
    print(f"{'#':<4} {'Short URL':<22} {'Long URL':<40}")
    print("-" * 70)
    for i, item in enumerate(history, 1):
        long_url = item["long"][:37] + "..." if len(item["long"]) > 40 else item["long"]
        print(f"{i:<4} {item['short']:<22} {long_url}")

def clear_history():
    if os.path.exists(HISTORY_FILE):
        os.remove(HISTORY_FILE)
        print("History cleared.")
    else:
        print("No history to clear.")

def generate_qr(url, filename=None, terminal=False):
    qr = qrcode.QRCode(box_size=1, border=1)
    qr.add_data(url)
    qr.make(fit=True)
    
    if terminal:
        matrix = qr.get_matrix()
        for row in matrix:
            line = "".join("  " if cell else "██" for cell in row)
            print(line)
        return
    
    img = qr.make_image(fill_color="black", back_color="white")
    if filename:
        img.save(filename)
        print(f"QR code saved to: {filename}")
    else:
        img.show()

def main():
    parser = argparse.ArgumentParser(description="URL Shortener CLI Tool")
    parser.add_argument("url", nargs="?", help="URL to shorten")
    parser.add_argument("-c", "--copy", action="store_true", help="Copy result to clipboard")
    parser.add_argument("-l", "--list", action="store_true", help="Show history")
    parser.add_argument("--clear", action="store_true", help="Clear history")
    parser.add_argument("-q", "--qr", action="store_true", help="Generate QR code")
    parser.add_argument("--qr-file", help="Save QR code to file")
    args = parser.parse_args()

    if args.list:
        list_history()
        return

    if args.clear:
        clear_history()
        return

    if not args.url:
        parser.print_help()
        return

    url = args.url.strip()
    if not url.startswith(("http://", "https://")):
        url = "https://" + url

    print(f"Shortening: {url}")
    short_url, error = shorten_url(url)

    if error:
        print(f"Error: {error}")
        sys.exit(1)

    print(f"Short URL: {short_url}")

    if args.copy:
        copy_to_clipboard(short_url)
        print("(Copied to clipboard)")

    if args.qr or args.qr_file:
        generate_qr(short_url, args.qr_file, terminal=args.qr and not args.qr_file)

    history = load_history()
    history.insert(0, {"long": url, "short": short_url})
    save_history(history[:50])

if __name__ == "__main__":
    main()
