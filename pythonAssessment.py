import re

def get_words(text):

    return re.findall(r"[a-z0-9]+(?:'[a-z]+)?", text.lower())


def count_specific_word(text, search_word):
    if search_word.strip() == "":
        return 0
    else:
        pattern = r"\b" + re.escape(search_word) + r"\b"
        matches = re.findall(pattern, text, re.IGNORECASE)
        return len(matches)


def identify_most_common_word(text):
    words = get_words(text)
    if len(words) == 0:
        return None

    counts = {}
    for word in words:
        counts[word] = counts.get(word, 0) + 1

    return max(counts, key=counts.get)


def calculate_average_word_length(text):
    words = get_words(text)
    if len(words) == 0:
        return 0

    total_letters = 0
    i = 0
    while i < len(words):
        total_letters += len(words[i])
        i += 1
    return total_letters / len(words)


def count_paragraphs(text):
    if text.strip() == "":
        return 1

    paragraphs = re.split(r"\n\s*\n", text.strip())
    return len(paragraphs)


def count_sentences(text):
    if text.strip() == "":
        return 1
    parts = re.split(r"[.!?]+", text)

    count = 0
    for part in parts:
        if part.strip() != "":
            count += 1
    return count

article = ''

print("Count of 'lane':", count_specific_word(article, "lane"))
print("Most common word:", identify_most_common_word(article))
print("Average word length:", round(calculate_average_word_length(article), 2))
print("Number of paragraphs:", count_paragraphs(article))
print("Number of sentences:", count_sentences(article))