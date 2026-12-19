def analyze_text(text):
    """Count words and characters, and find the average word length."""
    # Split on whitespace so each word is counted once.
    words = text.split()
    word_count = len(words)

    # len() counts every character, including spaces and punctuation.
    character_count = len(text)

    # Average word length uses only letters inside words, not spaces.
    # Empty text or text that is only spaces has no words, so the average is 0.
    if word_count == 0:
        average_word_length = 0
    else:
        characters_in_words = sum(len(word) for word in words)
        average_word_length = characters_in_words / word_count

    return {
        "word_count": word_count,
        "character_count": character_count,
        "average_word_length": average_word_length,
    }
