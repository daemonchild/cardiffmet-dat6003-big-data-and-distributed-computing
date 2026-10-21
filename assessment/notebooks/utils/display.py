#
# Title: Display Utility Functions
# Author: Tom Rowan, ST20285213
#

#
# This module contains utility functions for displaying output in the console, including coloured output and string padding.
#

# External imports
from colorama import Fore, Style


def print_output (str1=None, str2=None, delim=':', colour='yellow', newline=True):
    """
    Function to print coloured output
    Example: print_output("INFO", "This is a message", delim=" -", colour="green")
    This will print "INFO - This is a message" with "INFO" in green color.
    """
    if str1 is None:
        str1 = ""
    if str2 is None:
        str2 = ""

    colour = colour.upper()  # Convert colour to uppercase for consistency

    # Set colour based on the provided colour name, defaulting to yellow if not found
    colour = (getattr(Fore, colour) if colour in dir(Fore) else Fore.YELLOW)

    # Print the formatted output with the specified colour and delimiter
    print (f'{colour}{str(str1)}{delim}{Style.RESET_ALL} {str(str2)}', end='\n' if newline else '')


def list_colours() -> list:
    """
    Lists all available colours in the colorama.Fore module.
    """
    return [attr for attr in dir(Fore) if not attr.startswith('_')]


def string_padding (a_string=None, length=0 ,side="right") -> str:
    """
    Adds string padding to a string (left or right side)
    """

    if a_string is None:
        a_string = ""

    if len(a_string) < length:
        # Pad the string with spaces
        if side == "left":
            # Pad on the left
            return " " * (length - len(a_string)) + a_string        
        else:
            return a_string + " " * (length - len(a_string))    
    else:
        # Truncate the string to the specified length
        return a_string[:length]



print_output("[INFO]","Importing: Display Functions", delim='', colour='blue') 


