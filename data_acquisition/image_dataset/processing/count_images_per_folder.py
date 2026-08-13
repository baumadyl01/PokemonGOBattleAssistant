import os
from pathlib import Path

# Path to the dataset
script_dir = Path(__file__).resolve().parent
dataset_dir = script_dir.parent / "last_dataset"

# Optional: only count certain image formats
valid_extensions = [".jpg", ".jpeg", ".png", ".bmp", ".gif"]

# Sort order: True = descending (largest first), False = ascending
sort_descending = True

def count_files_in_subfolders(directory, extensions=None):
    folder_counts = {}

    for root, dirs, files in os.walk(directory):
        # Only count directly in the current folder (not recursive)
        if root == directory:
            for subfolder in dirs:
                subfolder_path = os.path.join(root, subfolder)
                file_count = 0

                for file in os.listdir(subfolder_path):
                    if os.path.isfile(os.path.join(subfolder_path, file)):
                        if extensions:
                            if os.path.splitext(file)[1].lower() in extensions:
                                file_count += 1
                        else:
                            file_count += 1

                folder_counts[subfolder] = file_count

    return folder_counts

if __name__ == "__main__":
    counts = count_files_in_subfolders(dataset_dir, extensions=valid_extensions)

    # Sort by number of files
    sorted_counts = sorted(counts.items(), key=lambda x: x[1], reverse=sort_descending)

    print("\nNumber of files per subfolder (sorted):")
    for folder, count in sorted_counts:
        print(f"{folder}: {count} files")

    total_files = sum(counts.values())
    print(f"\nTotal number of files: {total_files}")