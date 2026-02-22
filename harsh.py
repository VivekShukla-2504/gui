# Define the ASCII art for the heart and message
heart = [
    "  ▄█▀▀▀▀▀█▄  ",
    " █▀        ▀█ ",
    "█▀            █",
    "█              █",
    "█              █",
    "█              █",
    "█              █",
    "█▄            ▄█",
    " ▀█▄▄▄▄▄█▀ "
]

message = "Happy Birthday Harsh Bhai!"

# Print the heart and message in red color
for line in heart:
    print("\033[1;31m{}\033[0m".format(line))
print("\033[1;31m{}\033[0m".format(message))
