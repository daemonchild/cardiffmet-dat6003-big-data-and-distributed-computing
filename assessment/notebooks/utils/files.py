
import os
from .display import print_output

print_output("[INFO]","Importing: File functions", delim='', colour='blue')

def check_for_csv_files(csv_path=None, **kwargs):
    """
    Check if there are any CSV files in the dataset folder.
    """
    # Allow the user to specify a different pattern for the CSV files, defaulting to "*.csv"
    pattern = kwargs.get("pattern", "*.csv")
    if csv_path is None:
        raise ValueError("csv_path cannot be None")

    # Search for any .csv files in the folder
    csv_files = [f for f in csv_path.glob(pattern) if os.path.isfile(f)]

    if not csv_files:
        print_output("[INFO]", f"No CSV files found in '{csv_path}'.", delim='', colour="red")
        return None
    else:
        print_output("[INFO]", f"Found {len(csv_files)} CSV file(s) in '{csv_path}'.", delim='', colour="green")
        return len(csv_files)