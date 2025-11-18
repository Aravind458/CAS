def reverse_words(sentence):
    # Split the sentence into a list of words
    words = sentence.split()
    # Reverse the list of words
    reversed_words = words[::-1]
    # Join them back into a string with spaces
    return " ".join(reversed_words)
# Example
text = "hello world python"
result = reverse_words(text)
print(result)  # Output: python world hello