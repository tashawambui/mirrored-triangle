# Ask the user for the number of rows
rows = int(input("Enter the number of rows for the mirrored triangle: "))

# Loop through each row
for i in range(1, rows + 1):
    # Print spaces first to shift the stars to the right
    for space in range(rows - i):
        print(" ", end="")
    # Then print stars
    for star in range(i):
        print("*", end="")
    # Move to the next line
    print()