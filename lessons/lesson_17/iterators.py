# <iterable>
# list , tuple, str, range

list_of_names = ["Alex", "Frank", "John", "Johnson"]


# for name in list_of_names: # iter(list_of_names)
#     print(name)


iterator_of_names = iter(list_of_names) # __next__, __iter__

first_name = next(iterator_of_names)
secord_name = next(iterator_of_names)
third_name = next(iterator_of_names)
fourth_name = next(iterator_of_names)


print(first_name)
print(secord_name)
print(third_name)
print(fourth_name)



try:
    fifth_name = next(iterator_of_names)
except StopIteration:
    print(f"iterator finished")



class MyIterator:
    def __init__(self, max_num):
        self.max_num = max_num
        self.current = 0

    def __iter__(self):
        return self

    def __next__(self):
        if self.current < self.max_num:
            self.current += 1
            return self.current
        else:
            raise StopIteration

# Використання власного ітератора
my_iterator = MyIterator(5)
for num in my_iterator:
    print(num)
