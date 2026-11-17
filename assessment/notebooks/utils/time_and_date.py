#
# Title: Time Utility Functions
# Author: Tom Rowan, ST20285213
#

#
# This module contains utility functions for handling time-related operations, including getting the current UTC time and normalising timestamps.
#

# External imports
from time import timezone, time
from datetime import datetime, timezone

# Internal imports
from .display import print_output

print_output("[INFO]","Importing: Time and Date Functions", delim='', colour='blue')

def time_a_function(func, *args, **kwargs):
    """
    Times the execution of a function and returns the result along with the elapsed time.
    """
    start_time = time()
    result = func(*args, **kwargs)
    end_time = time()
    elapsed_time = end_time - start_time
    print_output("[TIMER]", f"Function {func.__name__} executed in {elapsed_time:.4f} seconds", delim='', colour="blue")
    return result, elapsed_time

def get_current_utc_time() -> str:
    """
    Returns the current UTC time as a string in the format: YYYY-MM-DDTHH:MMZ
    """
    return normalise_timestamp(datetime.now(timezone.utc))


def normalise_timestamp(ts_input=None) -> str:
        """
        Normalises a timestamp to a standardised UTC string format.
        Uses YYYY-MM-DDTHH:MMZ
        """
        if ts_input is None:
            dt = datetime.now(timezone.utc)
        elif isinstance(ts_input, datetime):
            dt = ts_input if ts_input.tzinfo else ts_input.replace(tzinfo=timezone.utc)
            dt = dt.astimezone(timezone.utc)
        elif isinstance(ts_input, str):
            try:
                # Replace trailing 'Z' with explicit offset for ISO parsing
                normalised_str = ts_input.replace("Z", "+00:00")
                dt = datetime.fromisoformat(normalised_str)

                # Ensure the datetime object is timezone-aware and in UTC
                if dt.tzinfo is None:
                    dt = dt.replace(tzinfo=timezone.utc)
                else:
                    dt = dt.astimezone(timezone.utc)
            except ValueError:
                dt = datetime.now(timezone.utc)
        else:
            dt = datetime.now(timezone.utc)

        # Truncates seconds and appends UTC 'Z' indicator
        return dt.strftime("%Y-%m-%dT%H:%MZ")


def iso_to_datetime(iso_str) -> datetime:
    """
    Converts an ISO 8601 string to a timezone-aware datetime object in UTC.
    Returns None if the input is invalid.
    """
    try:
        # Replace trailing 'Z' with explicit offset for ISO parsing
        normalised_str = iso_str.replace("Z", "+00:00")
        dt = datetime.fromisoformat(normalised_str)
        if dt.tzinfo is None:
            dt = dt.replace(tzinfo=timezone.utc)
        else:
            dt = dt.astimezone(timezone.utc)
        return dt
    
    except Exception as e:
        print_output("[Warning]", f"Failed to parse ISO string '{iso_str}': {e}", colour='yellow')
        return None