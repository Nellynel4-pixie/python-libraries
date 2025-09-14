# ubuntu_image_fetcher.py
import os
import requests
from urllib.parse import urlparse

def fetch_image(url, save_dir="Fetched_Images"):
    """
    Fetch a single image from the URL and save it to save_dir.
    Returns True if successful, False otherwise.
    """
    try:
        # Fetch the image with HTTP error handling
        response = requests.get(url, timeout=10)
        response.raise_for_status()  # Raise error for bad HTTP responses

        # Optional: Check content-type to ensure it's an image
        content_type = response.headers.get("Content-Type", "")
        if "image" not in content_type:
            print(f"✗ Skipping URL (not an image): {url}")
            return False

        # Extract filename from URL or generate one
        parsed_url = urlparse(url)
        filename = os.path.basename(parsed_url.path)
        if not filename:
            filename = "downloaded_image.jpg"

        # Prevent overwriting duplicates
        filepath = os.path.join(save_dir, filename)
        count = 1
        while os.path.exists(filepath):
            name, ext = os.path.splitext(filename)
            filepath = os.path.join(save_dir, f"{name}_{count}{ext}")
            count += 1

        # Save image in binary mode
        with open(filepath, 'wb') as f:
            f.write(response.content)

        print(f"✓ Successfully fetched: {os.path.basename(filepath)}")
        print(f"✓ Image saved to {filepath}")
        return True

    except requests.exceptions.RequestException as e:
        print(f"✗ Connection error: {e}")
        return False
    except Exception as e:
        print(f"✗ An unexpected error occurred: {e}")
        return False

def main():
    print("Welcome to the Ubuntu Image Fetcher")
    print("A tool for mindfully collecting images from the web\n")

    # Create directory if it doesn't exist
    save_dir = "Fetched_Images"
    os.makedirs(save_dir, exist_ok=True)

    # Prompt user for multiple URLs (comma-separated)
    urls_input = input("Please enter one or more image URLs (comma-separated): ").strip()
    urls = [url.strip() for url in urls_input.split(",") if url.strip()]

    if not urls:
        print("No URLs entered. Exiting.")
        return

    for url in urls:
        fetch_image(url, save_dir)

    print("\nConnection strengthened. Community enriched.")
    print("Remember: 'A person is a person through other persons.' - Ubuntu philosophy")

if __name__ == "__main__":
    main()
