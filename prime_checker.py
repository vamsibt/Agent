def is_prime(n):
    """Returns True if n is a prime number, False otherwise."""
    if n <= 1:
        return False
    if n <= 3:
        return True
    if n % 2 == 0 or n % 3 == 0:
        return False
    
    i = 5
    while i * i <= n:
        if n % i == 0 or n % (i + 2) == 0:
            return False
        i += 6
    return True

# Test cases
if __name__ == "__main__":
    test_numbers = [-5, 0, 1, 2, 3, 4, 17, 25, 29, 97, 100]
    results = {n: is_prime(n) for n in test_numbers}
    
    for n, prime in results.items():
        print(f"{n} is prime: {prime}")
