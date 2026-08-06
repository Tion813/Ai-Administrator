import os


def scan_large_files(start_path="C:\\", min_size_mb=100):
    """
    Scan for files larger than min_size_mb.
    Returns a list of (path, size_in_mb).
    """

    large_files = []

    for root, dirs, files in os.walk(start_path):
        for file in files:
            filepath = os.path.join(root, file)

            try:
                size = os.path.getsize(filepath) / (1024 * 1024)

                if size >= min_size_mb:
                    large_files.append((filepath, size))

            except Exception:
                # Skip files we can't access
                pass

    large_files.sort(key=lambda x: x[1], reverse=True)

    return large_files