#Write a function to count the frequency of every character in a string.

def count_characters(s):
    frequency = {}
    for char in s:
        if char in frequency:
            frequency[char] += 1
        else:
            frequency[char] = 1
    return frequency

print(count_characters("hello"))  # {'h': 1, 'e': 1, 'l': 2, 'o': 1}