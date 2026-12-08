def min_max(numbers):
    min = numbers[0]
    max = numbers[0]

    for i in numbers[1:]:
        if i < min:
            min = i
        if i > max:
            max = i 

    return (min, max)


lowest, highest = min_max([100, 250, 80, 300])
print(lowest, highest)     # 80 300