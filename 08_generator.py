def squares(numbers):
    # yield pauses the function and produces one value.
    # The next value is calculated only when requested.
    for number in numbers:
        yield number * number


for value in squares(range(5)):
    print(value)
