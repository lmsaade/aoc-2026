from collections import Counter
import math

with open("real.txt", "r") as file:
    #numbers = [int(x) for x in file.read().split()]
    numbers = []
    for i in file:
        number = int(i)
        numbers.append(number)

top_3_numbers = []
for num, count in Counter(numbers).most_common(3):
    top_3_numbers.append(num)

beeg_number = math.prod(top_3_numbers)
print(beeg_number)

bottom_3_numbers = []
for num, count in Counter(numbers).most_common()[-3:]:
    bottom_3_numbers.append(num)

leetle_number = math.prod(bottom_3_numbers)
print(leetle_number)
