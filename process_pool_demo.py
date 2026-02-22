from concurrent.futures import ProcessPoolExecutor

def square_number(n):
    return n * n

if __name__ == "__main__":
    numbers = [1, 2, 3, 4, 5]

    with ProcessPoolExecutor() as executor:
        results = executor.map(square_number, numbers)

    for n, r in zip(numbers, results):
        print(f"{n}^2 = {r}")