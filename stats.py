from typing import TypedDict

def count_words(content):
    words = content.split()
    return len(words)

def count_characters(content):
    chars_dict = {}
    for char in content:
        char_lower = char.lower()
        if char_lower in chars_dict:
            chars_dict[char_lower] += 1
        else:
            chars_dict[char_lower] = 1
    return chars_dict

class CharacterCount(TypedDict):
    char: str
    num: int

def sort_chars_dict(chars_dict):
    chars_list = []
    def sort_on(CharacterCount):
        return CharacterCount["num"]
    for key in chars_dict:
        if key.isalpha():
            chars_list.append({"char": key, "num": chars_dict[key]})
    chars_list.sort(reverse=True, key=sort_on)
    return chars_list


def print_report(words_count, chars_list, path):
    print("============ BOOKBOT ============")
    print(f"Analyzing book found at {path}...")
    print("----------- Word Count ----------")
    print(f"Found {words_count} total words")
    print("--------- Character Count -------")
    for item in chars_list:
        char = item["char"]
        count = item["num"]
        print(f"{char}: {count}")
    print("============= END ===============")
