
# кожний генератор є ітератором але не кожний ітератор генератором


# func generator
def get_names():
    yield "Oleg"
    yield "Frank"
    yield "John"

get_names_generator = get_names() # generator obj


first_name = next(get_names_generator)
second_name = next(get_names_generator)
third_name = next(get_names_generator)

# print(first_name)
# print(second_name)
# print(third_name)

# fourth_name = next(get_names_generator) # StopIteration (exceed)


# for name in get_names_generator: # iter()
#     print(name)


def get_names_2():
    for name in ["Mykhailo", "Denis", "Oleg"]:
        yield name


generator_names_2 = get_names_2()
generator_names_2_2 = get_names_2()
generator_names_2_3 = get_names_2()

first_name = next(generator_names_2)
second_name = next(generator_names_2)
third_name = next(generator_names_2)

# print(first_name, second_name, third_name)
# print(id(generator_names_2), id(generator_names_2_2), id(generator_names_2_3))

def get_test_id() -> str:
    id_ = 1
    while id_ < 101:
        yield f"TEST_ID: {id_}"
        id_ += 1
    else:
        print(f"Generator is finished")


payment_generator_id = get_test_id()
statements_generator_id = get_test_id()

first_payment_id = next(payment_generator_id)
first_statements_id = next(statements_generator_id)

second_payment_id = next(payment_generator_id)
second_statements_id = next(statements_generator_id)


# print(first_payment_id)
# print(first_statements_id)
# print(second_payment_id)
# print(second_statements_id)

# for payment in payment_generator_id:
#     print(payment)

# [], {}, {k:v}, ()


# generator comprehension
generator_range_100 = (i for i in range(100))


first_element = next(generator_range_100)
second_element = next(generator_range_100)
third_element = next(generator_range_100)

print(first_element)
print(second_element)
print(third_element)

# for element in generator_range_100:
#     print(element)

print(type(generator_range_100))
print(generator_range_100)