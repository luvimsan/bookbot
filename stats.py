from typing import TypedDict

class CharacterCount(TypedDict):
    char: str
    num: int

def get_num_words(book_text: str) -> int:
    text_list = book_text.split()
    return len(text_list)

def get_num_chars(book_text: str) -> dict[str, int]:
    chars_count = {}
    book_text = book_text.lower()
    for char in book_text:
        if char in chars_count:
            chars_count[char] += 1
        else:
            chars_count[char] = 1
    return chars_count

def sort_on(CharacterCount):
    return CharacterCount["num"]

def sorted_dict(chars_count: dict[str, int]) -> list[CharacterCount]:
    character_typed_dict = []
    for char in chars_count:
        character_typed_dict.append({
                        "char": char,
                        "num": chars_count[char],
                        })

    character_typed_dict.sort(reverse=True, key=sort_on)

    return character_typed_dict
