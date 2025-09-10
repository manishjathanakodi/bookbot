import sys
from stats import get_num_words


def get_book_text(file_path):
         with open(file_path) as f:
            file_contents = f.read()
            return file_contents
    

    
def main():
    if len(sys.argv) < 2:
        print("Usage: python3 main.py <path_to_book>")
        sys.exit(1)
    num_words, count, list_ch = get_num_words(get_book_text(sys.argv[1]))
    # print(f'{num_words} words found in the document')
    # print(count)
    print("============ BOOKBOT ============")
    print(f'Analyzing book found at {sys.argv[1]}')
    print("----------- Word Count ----------")
    print(f'Found {num_words} total words')
    print("----------- Character Count ----------")
    for character in list_ch:
        print(f'{character["char"]}: {character["num"]}')

main()
