import os
import requests

llms_url = "https://developers.cloudflare.com/zaraz/llms.txt"
output_dir = "zaraz_docs"
os.makedirs(output_dir, exist_ok=True)


def download_file(url):
    """Download a markdown file into a folder structure that mirrors its URL path."""
    resp = requests.get(url)
    if resp.status_code == 200:
        # Strip domain and keep path
        path = url.replace("https://developers.cloudflare.com/zaraz/", "")
        parts = path.split("/")

        # Ensure folder structure exists
        folder_path = os.path.join(output_dir, *parts[:-1])  # all but last
        os.makedirs(folder_path, exist_ok=True)

        filename = parts[-1]  # usually index.md or similar
        filepath = os.path.join(folder_path, filename)

        with open(filepath, "wb") as f:
            f.write(resp.content)
        print(f"Saved {filepath}")
    else:
        print(f"Failed to download {url}")


def main():
    resp = requests.get(llms_url)
    lines = resp.text.splitlines()

    for line in lines:
        line = line.strip()
        if line.startswith("- ["):
            start = line.find("(")
            end = line.find(")")
            if start != -1 and end != -1:
                url = line[start+1:end]
                if url.endswith(".md"):
                    download_file(url)


if __name__ == "__main__":
    main()
