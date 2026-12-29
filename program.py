#!/usr/bin/env python3
"""
CSV Column Counter - u-hazel-marten competition
Reads CSV and outputs column count per line.
Handles quoted fields with escaped quotes.
"""

import sys

def count_fields(line):
    """
    Count fields in a CSV line.
    Fields separated by commas outside quotes.
    Double-quote inside quoted section = escaped quote.
    """
    count = 1  # Start with 1 field
    in_quotes = False
    i = 0
    
    while i < len(line):
        ch = line[i]
        
        if ch == '"':
            if in_quotes and i + 1 < len(line) and line[i + 1] == '"':
                # Escaped quote - skip both
                i += 2
                continue
            else:
                # Toggle quote mode
                in_quotes = not in_quotes
        elif ch == ',' and not in_quotes:
            # Comma outside quotes = field separator
            count += 1
        
        i += 1
    
    return count

def main():
    # Read from stdin
    for line in sys.stdin:
        line = line.rstrip('\n\r')
        if not line:
            # Empty line has 1 field (the empty field)
            print(1)
        else:
            print(count_fields(line))

if __name__ == '__main__':
    main()
