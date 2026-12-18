import sys
from datetime import datetime

# Check whether the user provided a name
if len(sys.argv) < 2:
    print("Usage: python3 hello.py <name>")
    sys.exit(1)

# Get the name from the command-line argument
name = sys.argv[1]

# Get the current timezone-aware local date and time
current_time = datetime.now().astimezone()

# Format the date, time, and timezone
formatted_time = current_time.strftime("%Y-%m-%d %H:%M:%S %Z")

# Display the greeting
print(f"Hello {name}, right now the time is {formatted_time}")
