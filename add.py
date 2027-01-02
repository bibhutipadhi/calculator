def add(a, b):
    if not isinstance(a, (int, float)) or not isinstance(b, (int, float)):
        raise TypeError("Both inputs must be numbers")

    return a + b


# Example usage
if __name__ == "__main__":
    print(add(10, 20))


print("code executed successfully")
