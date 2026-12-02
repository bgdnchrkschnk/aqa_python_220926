def pre_postcondition(func):
    def wrapper(*args, **kwargs):
        print("Precondition - decorator")
        result = func(*args, **kwargs)
        return result
    return wrapper

def double(func):
    def wrapper(*args, **kwargs):
        print("Double precondition - decorator")
        result = func(*args, **kwargs)
        return result * 2
    return wrapper


@pre_postcondition
def hello() -> None:
    print("Hello World")

@pre_postcondition
def hello_name(name) -> None:
    print("Hello " + name)

@pre_postcondition
def hello_name_2(name, say="Hello") -> str:
    return say + name

# hello()
# hello_name("Oleg")


# name = hello_name_2("Oleg")

@double
@pre_postcondition
def square(side_a, side_b):
    return side_a * side_b


print(square(2, 3))