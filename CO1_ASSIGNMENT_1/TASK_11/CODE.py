def create_table(records):
    table = {}
    for reg_no, name in records:
        table[reg_no] = name
    return table

def search_student(table, reg_no):
    return table.get(reg_no, "Not Found")

students = [(101, "John"), (102, "Mary"), (103, "David")]

table = create_table(students)
print(search_student(table, 102))
