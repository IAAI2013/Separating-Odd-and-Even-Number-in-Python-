# Get user input for range
start = int(input("Enter the start of the range: "))
end = int(input("Enter the end of the range (inclusive): "))

# Generate list of squares
squares = [x**2 for x in range(start, end + 1)]

# Separate odd and even squares
even_squares = [sq for sq in squares if sq % 2 == 0]
odd_squares = [sq for sq in squares if sq % 2 != 0]

print("All squares:", squares)
print("Even squares:", even_squares)
print("Odd squares:", odd_squares)