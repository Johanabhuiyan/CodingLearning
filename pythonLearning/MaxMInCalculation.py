
numbers = [15, 42, 7, 98, 23]


def find_min_max(numbers):
    # Handle empty lists safely
    if not numbers:
        return None, None

    maximum = numbers[0]
    minimum = numbers[0]

    for num in numbers:
        if num > maximum:
            maximum = num
        elif num < minimum:
            minimum = num

    return minimum, maximum

# find_min_max(numbers)
Jminimum, Jmaximum = find_min_max(numbers)

print(f"Johana cacche tar first code likhte, Churuni Min: {Jminimum}, Max: {Jmaximum}")




maximum = max (numbers)
minimum = min (numbers)

numbers = {15, 42, 7, 98, 23}

highest = max(numbers)
lowest = min(numbers)

print(f"Max: {highest}")  # Output: Max: 98
print(f"Min: {lowest}")   

# Output: Min: 7
mynumbers = [15, 42, 7, 98, 23]
def find_min_max (mynumbers):
    if not mynumbers:
        return None, None
    
    maximum = mynumbers[0]
    minimum = mynumbers[0]

    for num in mynumbers:
        if num > maximum:
            maximum = num
        elif num < minimum:
            minimum = num

    return minimum, maximum
minimum, maximum = find_min_max(mynumbers)
print(f"Minimum: {minimum}, Maximum: {maximum}") 

thesenumbers = [15, 42, 7, 98, 23] 
def find_mean(numbers):
    if not numbers:
        return None
    return sum(numbers) / len(numbers)
mean = find_mean(thesenumbers)
print(f"Mean: {mean}")  # Output: Mean: 35.0