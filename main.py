from stats import CharacterCount, get_num_words, get_num_chars, sorted_dict
import sys

def get_book_text(bookpath: str) -> str:
    with open(bookpath) as f:
        return f.read()

def print_pretty_list(lists: list[CharacterCount]):
    for dicts in lists:
        char = dicts['char']
        num = dicts['num']
        if char.isalpha():
            print(f"{char}: {num}")

def main():
    if len(sys.argv) != 2:
        print(f"Usage: python3 {sys.argv[0]} <path_to_book>")
        exit(1)

    bookpath: str = sys.argv[1]
    book_content: str = get_book_text(bookpath)
    num_words: int = get_num_words(book_content)
    num_chars: dict[str, int] = get_num_chars(book_content)
    sorted_words: list[CharacterCount]= sorted_dict(num_chars)

    print("============ BOOKBOT ============")
    print(f"Analyzing book found at {bookpath}...")
    print("----------- Word Count ----------")
    print(f"Found {num_words} total words")
    print("--------- Character Count -------")
    print_pretty_list(sorted_words)
    print("============= END ===============")

if __name__ == "__main__":
    main()
