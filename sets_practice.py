from tickets import load_tickets
import string


def text_to_word_set(text):
    text = text.lower()
    text = text.translate(str.maketrans("", "", string.punctuation))
    words = text.split()
    return set(words)


# Test 1: Text normalization and duplicate removal
print(text_to_word_set("Refund?? REFUND!!! refund."))


# Test 2: Set intersection
billing_keywords = {"invoice", "payment", "refund"}

ticket_words = text_to_word_set("Refund?? REFUND!!! refund.")

print(billing_keywords & ticket_words)


# Test 3: Substring vs. whole-word matching
text = "My login keeps failing"

print("Substring 'log' in text? ", "log" in text.lower())

ticket_words = text_to_word_set(text)

print("Whole-word 'log' in word set? ", "log" in ticket_words)
print("Word set:", ticket_words)