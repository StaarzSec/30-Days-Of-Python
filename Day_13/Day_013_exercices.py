# 1 :
numbers = [-4, -3, -2, -1, 0, 2, 4, 6]
print([n for n in numbers if n <= 0])


# 2 :
list_of_lists = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
print([number for row in list_of_lists for number in row])


# 3 :
for row in [(n, 1, n, n**2, n**3, n**4, n**5) for n in range(11)]:
    print(row)


# 4 :
countries = [[('Finland', 'Helsinki')], [('Sweden', 'Stockholm')], [('Norway', 'Oslo')]]
print([[country.upper(), country[:3].upper(), city.upper()]
       for row in countries for country, city in row])


# 5 :
print([{'country': country.upper(), 'city': city.upper()}
       for row in countries for country, city in row])


# 6 :
names = [[('Asabeneh', 'Yetayeh')], [('David', 'Smith')], [('Donald', 'Trump')], [('Bill', 'Gates')]]
print([first + ' ' + last for row in names for first, last in row])


# 7 :
slope = lambda x1, y1, x2, y2: (y2 - y1) / (x2 - x1)
y_intercept = lambda x, y, m: y - m * x

m = slope(1, 3, 3, 7)
print('slope:', m)
print('y-intercept:', y_intercept(1, 3, m))
