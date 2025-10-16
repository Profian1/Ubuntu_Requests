import requests
import os
from urllib.parse import urlparse
import hashlib

def main():
    print("Welcome to the Ubuntu Image Fetcher")
    print("A tool for mindfully collecting images from the web\n")

    # Ask user for one or multiple URLs
    urls = input("Please enter image URLs (separated by commas): ").split(",")

    os.makedirs("Fetched_Images", exist_ok=True)

    for url in urls:
        url = url.strip()
        if not url:
            continue

        try:
            # Fetch image
            response = requests.get(url, timeout=10)
            response.raise_for_status()

            # Check important HTTP headers before saving
            content_type = response.headers.get("Content-Type", "")
            if not content_type.startswith("image/"):
                print(f"✗ Skipped: {url} (Not an image, type={content_type})")
                continue

            # Extract filename or generate one
            parsed_url = urlparse(url)
            filename = os.path.basename(parsed_url.path)
            if not filename:
                # Generate unique filename based on URL hash
                filename = f"image_{hashlib.md5(url.encode()).hexdigest()[:8]}.jpg"

            filepath = os.path.join("Fetched_Images", filename)

            # Avoid duplicates
            if os.path.exists(filepath):
                print(f"⚠ Duplicate found: {filename} already exists, skipping.")
                continue

            # Save file in binary mode
            with open(filepath, "wb") as f:
                f.write(response.content)

            print(f"✓ Successfully fetched: {filename}")
            print(f"✓ Image saved to {filepath}")

        except requests.exceptions.RequestException as e:
            print(f"✗ Connection error for {url}: {e}")
        except Exception as e:
            print(f"✗ Unexpected error: {e}")

    print("\nConnection strengthened. Community enriched.")


if __name__ == "__main__":
    main()
