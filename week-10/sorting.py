

def insertion_sort_desc(numbers):
    items = numbers[:]
    for i in range(1, len(items)):
        j = i
        while j > 0 and items[j] > items[j-1]:
            items[j], items[j-1] = items[j-1], items[j]
            j -= 1
    return items


print(insertion_sort_desc([100, 250, 80, 300]))
