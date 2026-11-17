#
# Title: Internet Utility Functions
# Author: Tom Rowan, ST20285213
#

#
# This module contains utility functions for checking internet connectivity, including a function to safely check for internet access.
#

# External imports
import requests
from requests import exceptions

# Internal imports
from .display import print_output

print_output("[INFO]","Importing: Internet Functions", delim='', colour='blue')



 # Custom Browser User Agent for this project
standard_header = {
        "User-Agent": "DAT6001-Pipeline/1.0 (Cardiff Met Dissertation Project)"
}



_default_urls_to_check = ['http://connectivitycheck.gstatic.com/generate_204',
                  'https://www.github.com',
                  'https://datascience.daemonchild.com']


# Function to Safely Check for Internet Connectivity
def check_internet (url_list = None, ssl_verify = True, debug = False) -> bool:
    """
    Safely checks for internet connectivity by attempting to connect to a list of URLs.
    Returns True if at least one URL is reachable, False otherwise.
    """

    # Set 'online' to False initially, and update it if any URL is reachable
    online = False

    # Use the provided URL list or the default list if none is provided
    url_list = url_list if url_list is not None else _default_urls_to_check

    failed_urls = []  # List to keep track of failed URLs

    # Iterate through the list of URLs and attempt to connect to each one
    for _url in url_list:
        try:
            # Attempt to connect to the URL with a timeout of 3 seconds
            # SSL verification can be disabled by setting 'ssl_verify' to False
            response = requests.get(_url, timeout=3, verify=ssl_verify)
            if str(response.status_code).startswith("2"):  # Check if the status code is 2xx
                online = True
                if debug:
                    output_string = f'Check Internet succeeded for {_url}'
                    if not ssl_verify:
                        output_string += ' (SSL verification disabled)' 
                    print_output ('[SUCCESS]',output_string, colour='green', delim='')
                break
            else:
                failed_urls.append(_url)
                if debug:
                    output_string = f'Check Internet failed for {_url} with status code {response.status_code}'
                    print_output ('[FAIL]',output_string, colour='yellow', delim='')
        except requests.RequestException as e:
            if debug:
                output_string = f'Check Internet failed for {_url} with exception: {str(e)}'
                print_output ('[FAIL]',output_string, colour='red', delim='')
                failed_urls.append(_url)

    if debug and failed_urls:
        print_output ('[INFO]',f'Failed URLs: {failed_urls}', colour='yellow', delim='')
    return online