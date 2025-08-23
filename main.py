import sys
from stats import get_num_words, count_characters, adjust_dic

def get_book_text(path_to_file):
    content = ""

    with open(path_to_file) as f:
        # do something with f (the file) here
        content = f.read()

    return content

def main():
    if len(sys.argv) != 2:
        print("Usage: python3 main.py <path_to_book>")
        sys.exit(1)
    content = get_book_text(sys.argv[1])
    words_count = get_num_words(content)

    print("============ BOOKBOT ============")
    print("Analyzing book found at books/frankenstein.txt...")
    print("----------- Word Count ----------")
    print(f"Found {words_count} total words")
    print("--------- Character Count -------")
    dic = count_characters(content)
    list = adjust_dic(dic)
    for case in list:
        if (case['name'].isalpha()):
            print(f"{case['name']}: {case['num']}")
    print("============= END ===============")
main()