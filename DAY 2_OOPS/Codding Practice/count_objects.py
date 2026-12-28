# Q8.
# Create a Counter class that tracks how many objects have been created using a class variable.

class Counter:
    count = 0  # Class variable to track the number of objects

    def __init__(self):
        Counter.count += 1  # Increment the count whenever a new object is created

    @classmethod
    def get_count(cls):
        return cls.count  # Return the current count of objects

# Create multiple Counter objects
counter1 = Counter()
counter2 = Counter()
counter3 = Counter()

print(f"Number of Counter objects created: {Counter.get_count()}")