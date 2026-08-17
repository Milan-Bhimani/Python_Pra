employees = [
    {"id": 101, "name": "A"},
    {"id": 102, "name": "B"},
    {"id": 103, "name": "C"},
]

target_id = int(input())

# The generator produces matches lazily.
# next() takes the first match and stops.
# If there is no match, None is returned.
found = next(
    (
        employee
        for employee in employees
        if employee["id"] == target_id
    ),
    None,
)

print(found)
