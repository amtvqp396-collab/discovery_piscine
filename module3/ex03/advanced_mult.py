
#!/usr/bin/env python3
count = 0

while count <= 10:
    print(f"table {count} :", end=" ")

    table = 0

    while table <= 10:
        print(count * table, end=" ")
        table += 1

    print()
    count += 1
