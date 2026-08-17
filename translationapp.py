file_name = input("Enter filename: ")
keyword = input("Enter keyword: ")
count = 0

k_lower = keyword.lower()

try:
    with open(file_name) as f:
        for number, line in enumerate(f, start=1):
            if k_lower in line.lower():
                print(f"{number}: {line.strip()}")
                count += 1
        print(count)
except FileNotFoundError:
    print("not found")

