def test(lst):
    result = {}
    for item in lst:
        result[item[0]] = item[1:]
    return result
students = [[1, 'Alice', 'V'], [2, 'Bob', 'V'], [3, 'Charlie', 'VI'], [4, 'David', 'VI'], [5, 'Eve', 'VII']]

print("\noriginal list of lists:")
print(students)
print("\nconverted lists to a dictionary:")
print(test(students))