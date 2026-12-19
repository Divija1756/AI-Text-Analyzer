from main import analyze_text

# "hello world" has 2 words, 11 characters, and an average word length of 5.
result = analyze_text("hello world")
assert result["word_count"] == 2
assert result["character_count"] == 11
assert result["average_word_length"] == 5

# "Python" has 1 word, 6 characters, and an average word length of 6.
result = analyze_text("Python")
assert result["word_count"] == 1
assert result["character_count"] == 6
assert result["average_word_length"] == 6

# An empty string has 0 words, 0 characters, and an average word length of 0.
result = analyze_text("")
assert result["word_count"] == 0
assert result["character_count"] == 0
assert result["average_word_length"] == 0

# Spaces only have no words, so the average word length is 0.
result = analyze_text("   ")
assert result["word_count"] == 0
assert result["character_count"] == 3
assert result["average_word_length"] == 0

# "a bb" has 2 words and an average word length of 1.5.
result = analyze_text("a bb")
assert result["word_count"] == 2
assert result["character_count"] == 4
assert result["average_word_length"] == 1.5

# Tabs and newlines separate words and still count as characters.
result = analyze_text("hello\tworld\n")
assert result["word_count"] == 2
assert result["character_count"] == 12
assert result["average_word_length"] == 5

print("All tests passed.")
