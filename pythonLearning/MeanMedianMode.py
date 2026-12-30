from collections import Counter
from statistics import mean, median

numbers = [15, 42, 7, 98, 23,98]

frequencies = Counter(numbers)
highest_frequency = max(frequencies.values())
modes = [
    number
    for number, frequency in frequencies.items()
    if frequency == highest_frequency and highest_frequency > 1
]

print(f"Mean: {mean(numbers)}")
print(f"Median: {median(numbers)}")
print(f"Mode: {', '.join(map(str, modes)) if modes else 'No mode'}")
