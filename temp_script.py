
import random
import string

def generate_random_strings(length, num_strings):
    return [''.join(random.choice(string.ascii_lowercase) for _ in range(length)) for _ in range(num_strings)]

def count_vowels(s):
    return sum(1 for c in s if c in 'aeiou')

def sort_by_vowel_count(strings):
    return sorted(strings, key=count_vowels)

random_strings = generate_random_strings(5, 20)
sorted_strings = sort_by_vowel_count(random_strings)

print(sorted_strings)
