import pathlib
import json
import argparse

finished = pathlib.Path("/root/olmocr/localworkspace_ia_random/results/")

pdfs_path = pathlib.Path("/workspace/ocr/pdfs/ia-random/")
pdfs_to_process = list(pdfs_path.iterdir())

files_completed = []
for file in finished.iterdir():
    with open(file, "r") as f:
        for line in f:
            data = json.loads(line)
            input_file = data["metadata"]["Source-File"]
            files_completed.append(input_file)
files_to_complete = [x for x in pdfs_to_process if str(x) not in files_completed]

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--limit", type=int)
    parser.add_argument("--print-stats", action="store_true")
    args = parser.parse_args()
    limit = args.limit
    if limit is None:
        limit = len(files_to_complete)
    if args.print_stats:
        print(f"""
        Total pdfs: {len(pdfs_to_process)}
        PDFs completed: {len(files_completed)}
        Remaining to process: {len(pdfs_to_process) - len(files_completed)}
        """)
    else:
        for ftc in files_to_complete[0:limit]:
            print(ftc)
