"""Palindrome & Anagram Checker (Micro Project #14)
Uses two pointers for palindromes and a 26-slot frequency array for anagrams.
"""

history = []


def clean(text):
    """Keep only ASCII letters, in lowercase."""
    return "".join(ch.lower() for ch in text if ch.isascii() and ch.isalpha())


def is_palindrome(text):
    """Two pointers: one from the left, one from the right."""
    s = clean(text)
    left, right = 0, len(s) - 1
    while left < right:
        if s[left] != s[right]:
            return False
        left += 1
        right -= 1
    return True


def frequency_array(text):
    """Count each letter a-z in a list of 26 integers."""
    freq = [0] * 26
    for ch in clean(text):
        freq[ord(ch) - ord("a")] += 1
    return freq


def is_anagram(a, b):
    """Two strings are anagrams if their frequency arrays match."""
    return frequency_array(a) == frequency_array(b)


def read_text(prompt):
    """Return stripped input, or None if it is empty."""
    text = input(prompt).strip()
    if not text:
        print("Error: input is empty.")
        return None
    return text


def check_palindrome():
    text = read_text("Enter a word or phrase: ")
    if text is None:
        return
    if not clean(text):
        print("Error: no letters to check.")
        return
    result = is_palindrome(text)
    print("Palindrome" if result else "Not a palindrome")
    history.append(f"Palindrome '{text}': {result}")


def check_anagram():
    first = read_text("Enter first word: ")
    if first is None:
        return
    second = read_text("Enter second word: ")
    if second is None:
        return
    if not clean(first) or not clean(second):
        print("Error: each input needs at least one letter.")
        return
    result = is_anagram(first, second)
    print("Anagrams" if result else "Not anagrams")
    history.append(f"Anagram '{first}' & '{second}': {result}")


def show_frequency():
    text = read_text("Enter a word or phrase: ")
    if text is None:
        return
    freq = frequency_array(text)
    if sum(freq) == 0:
        print("Error: no letters to count.")
        return
    for i, count in enumerate(freq):
        if count:
            print(f"  {chr(ord('a') + i)}: {count}")


def show_history():
    if not history:
        print("History is empty.")
        return
    for entry in history:
        print("  " + entry)


def run_tests():
    palindrome_cases = [
        ("racecar", True),
        ("A man, a plan, a canal: Panama", True),
        ("hello", False),
        ("a", True),
        ("ab", False),
        ("Was it a car or a cat I saw", True),
    ]
    anagram_cases = [
        ("listen", "silent", True),
        ("Dormitory", "Dirty room", True),
        ("hello", "world", False),
        ("aab", "abb", False),
        ("a", "a", True),
    ]
    passed = 0
    total = len(palindrome_cases) + len(anagram_cases)
    for text, expected in palindrome_cases:
        if is_palindrome(text) == expected:
            passed += 1
        else:
            print(f"FAIL palindrome: '{text}' expected {expected}")
    for a, b, expected in anagram_cases:
        if is_anagram(a, b) == expected:
            passed += 1
        else:
            print(f"FAIL anagram: '{a}' / '{b}' expected {expected}")
    print(f"Tests passed: {passed}/{total}")


def main():
    menu = """
=== Palindrome & Anagram Checker ===
1. Check palindrome
2. Check anagram
3. Show letter frequency
4. Show history
5. Run test cases
0. Exit
"""
    actions = {
        "1": check_palindrome,
        "2": check_anagram,
        "3": show_frequency,
        "4": show_history,
        "5": run_tests,
    }
    while True:
        print(menu)
        choice = input("Choose an option: ").strip()
        if choice == "0":
            print("Goodbye!")
            break
        action = actions.get(choice)
        if action is None:
            print("Invalid choice. Please try again.")
        else:
            action()


if __name__ == "__main__":
    main()