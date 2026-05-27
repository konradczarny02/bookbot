from stats import count_words, count_characters, print_report, sort_chars_dict
import sys

def get_file_content(path):
    file_contents = None
    with open(path) as f:
        file_contents = f.read()
    return file_contents

def main():
    if len(sys.argv) < 2:
        print("Usage: python3 main.py <path_to_book>")
        sys.exit(1)

    file_path = sys.argv[1]
    file_content = get_file_content(file_path)
    words_count = count_words(file_content)
    chars_dict = count_characters(file_content)
    sorted_chars_list = sort_chars_dict(chars_dict)
    print_report(words_count, sorted_chars_list, "books/frankenstein.txt")
    
main()
