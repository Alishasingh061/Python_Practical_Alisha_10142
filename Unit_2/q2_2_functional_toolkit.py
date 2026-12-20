# Name: Alisha
# Roll Number: 10142
# Unit: 2
# Question Number: 2.2 - Functional Data Pipeline & Recursive Toolkit

op_count = 0  # global: total operations executed


def track():
    global op_count
    op_count += 1


# ---------- (a) Recursion ----------
def fibonacci(n):
    track()
    return n if n < 2 else fibonacci(n - 1) + fibonacci(n - 2)


def factorial(n):
    track()
    return 1 if n <= 1 else n * factorial(n - 1)


def recursive_sum(lst):
    track()
    return 0 if not lst else lst[0] + recursive_sum(lst[1:])


def binary_search(lst, target, low, high):
    track()
    if low > high:
        return -1
    mid = (low + high) // 2
    if lst[mid] == target:
        return mid
    if lst[mid] < target:
        return binary_search(lst, target, mid + 1, high)
    return binary_search(lst, target, low, mid - 1)


def read_list(prompt):
    return [float(x) for x in input(prompt).split()]


def recursion_demo():
    n = int(input("n for Fibonacci / factorial (0-20): "))
    print("Fibonacci sequence:", [fibonacci(i) for i in range(n)])
    print(f"{n}! =", factorial(n))
    nums = read_list("Enter numbers (space separated): ")
    print("Recursive sum:", recursive_sum(nums))
    srt = sorted(nums)
    target = float(input("Search target: "))
    idx = binary_search(srt, target, 0, len(srt) - 1)
    print("Sorted list:", srt)
    print("Found at index" if idx != -1 else "Not found", idx if idx != -1 else "")


# ---------- (b) Arguments and scope ----------
def greet(name, greeting="Hello", punctuation="!"):
    track()
    return f"{greeting}, {name}{punctuation}"


def scope_demo():
    global op_count
    local_counter = 0  # local scope
    for _ in range(3):
        local_counter += 1
        track()
    print(greet("Alisha"))                                  # default args
    print(greet("Alisha", "Welcome"))                       # positional
    print(greet(punctuation="...", name="Alisha", greeting="Hi"))  # keyword args
    print("Local counter inside function :", local_counter)
    print("Global op_count so far         :", op_count)


# ---------- (c) Lambda / filter / map pipeline ----------
def pipeline_demo():
    data = read_list("Enter numbers (can include negatives): ")
    cleaned = list(filter(lambda x: x >= 0, data))
    evens = list(filter(lambda x: x % 2 == 0, cleaned))
    discounted = list(map(lambda x: round(x * 0.9, 2), cleaned))
    squared = list(map(lambda x: x ** 2, evens))
    for _ in data:
        track()
    print("Original         :", data)
    print("Negatives removed:", cleaned)
    print("Even numbers     :", evens)
    print("10% discounted   :", discounted)
    print("Evens squared    :", squared)


def main():
    while True:
        print("\n===== FUNCTIONAL TOOLKIT =====")
        print("1. Recursive functions")
        print("2. Arguments & scope")
        print("3. Lambda / filter / map pipeline")
        print("4. Exit")
        choice = input("Choice: ").strip()
        try:
            if choice == "1":
                recursion_demo()
            elif choice == "2":
                scope_demo()
            elif choice == "3":
                pipeline_demo()
            elif choice == "4":
                print("Total operations executed:", op_count)
                break
            else:
                print("Invalid choice.")
        except ValueError:
            print("Invalid input, please enter numbers only.")


main()
