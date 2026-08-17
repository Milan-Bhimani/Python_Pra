class Employee:
    def __init__(self, employee_id, name, salary):
        # These are instance attributes.
        # Every Employee object gets its own values.
        self.employee_id = employee_id
        self.name = name
        self.salary = salary

    def eligible(self, threshold):
        # Return a value instead of printing.
        # This keeps business logic reusable.
        return self.salary > threshold


n = int(input())
employees = []

for _ in range(n):
    employee_id = int(input())
    name = input().strip()
    salary = float(input())

    employees.append(
        Employee(employee_id, name, salary)
    )

threshold = float(input())

# 1. filter
# 2. sort
# 3. descending salary
result = sorted(
    [e for e in employees if e.eligible(threshold)],
    key=lambda e: e.salary,
    reverse=True,
)

for employee in result:
    print(
        employee.employee_id,
        employee.name,
        employee.salary,
    )
