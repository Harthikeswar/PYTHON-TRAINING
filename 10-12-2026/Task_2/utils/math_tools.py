def add(a, b):
    return a+b

def average(numbers):
    if not numbers:
        return 0
    return sum(numbers) / len(numbers)

if __name__ == "__main__":
    print("addition:", add(10,20))
    print("average:", average([10,20,30,40]))


# if __name__ == "__main__": - checks whether a pyhton file is executed directly or imported 
# as a module, ensures the cod einside block runs only when the file is executed directly

# helps in controling when should my python code execute