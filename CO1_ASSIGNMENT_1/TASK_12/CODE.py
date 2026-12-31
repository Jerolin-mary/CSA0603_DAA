def create_table(records):
    return {reg_no: name for reg_no, name in records}

def search_student(table, reg_no):
    return table.get(reg_no, "Not Found")

def daily_update(table, new_records):
    for reg_no, name in new_records:
        table[reg_no] = name

students = [(101, "John"), (102, "Mary")]

table = create_table(students)

print(search_student(table, 101))

daily_update(table, [(103, "David")])

print(search_student(table, 103))
