import sys
from stats import num_of_words, num_of_chars,sort_dict

def main():
    if len(sys.argv) <= 1:
        print("Usage: python3 main.py <path_to_book>")
        sys.exit(1)
    book_path= sys.argv[1]
    content = get_book_text(book_path)
    num_words = num_of_words(content)
    num_chars = num_of_chars(content)
    sorted_dict=sort_dict(num_chars)

    print("============ BOOKBOT ============")
    print(f"Analyzing book found at books/frankenstein.txt...")
    print("----------- Word Count ----------")
    print(f"Found {num_words} total words")
    print("--------- Character Count -------")
    for dict in sorted_dict:
        if dict['char'].isalpha():
            print(f"{dict['char']}: {dict['num']}")
    print("============= END ===============")


def get_book_text(filePath):
# Closes the file once it is one
    with open(filePath) as f:
# f is a file object
        file_contents = f.read()
        return file_contents



main()


# sys module allow to retrieve args
