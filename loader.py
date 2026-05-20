from pathlib import Path


def load_text_file():
    """
    Load text data from data/RayenData.txt
    """

    file_path = Path("data/RayenData.txt")

    if not file_path.exists():
        raise FileNotFoundError(f"File not found: {file_path}")

    with open(file_path, "r", encoding="utf-8") as file:
        text = file.read()

    return text


if __name__ == "__main__":
    data = load_text_file()

    print("File loaded successfully!")
    print("-" * 50)
    print(data[:1000])  # preview first 1000 characters