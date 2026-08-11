# Using index() method to find the first occurrence of "dog"
animals = ["cat", "dog", "rabbit", "hamster", "dog", "parrot"]
first_dog_index = animals.index("dog")
print(f"The first occurence of 'dog' is at index: {first_dog_index}")
# Output: The first occurence of 'dog' is at index: 1

# Using index() to find the second occurrence of "dog"
second_dog_index = animals.index("dog", first_dog_index + 1)
print(f"The second occurence of 'dog' is at index: {second_dog_index}")
# Output: The second occurence of 'dog' is at index: 4
