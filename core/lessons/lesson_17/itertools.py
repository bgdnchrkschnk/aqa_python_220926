import itertools

list_of_numbers = list(range(1,11))
list_of_names = ["Bohdan", "Denis", "Eugene"]


permutations_numbers = list(itertools.permutations(list_of_numbers))
combinations_numbers = list(itertools.combinations(list_of_numbers, 2))
cycle_numbers = itertools.cycle(list_of_numbers)

# for number in cycle_numbers:
#     print(number)

chain_numbers_names = itertools.chain(list_of_numbers, cycle_numbers)

# for item in chain_numbers_names:
#     print(item)

browser = ["Chrome", "Firefox", "Opera", "Chrome", "Ie"]
os = ["Windows", "Linux", "Darwin"]
version = [1, 2, 3]


all_combinations = list(itertools.product(browser, os, version))
print(all_combinations)
