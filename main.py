from stats import sort_char_count, word_count, char_count
import sys
# print(sys.argv)
if len(sys.argv) < 2:
    print("Usage: python3 main.py <path_to_book>")
    sys.exit(1)
elif sys.argv[1]:
    file_path = sys.argv[1]

def get_book_text(file_path):
    with open(file_path) as file:
        text = file.read()
        return text


def main(file_path):
    text = get_book_text(file_path)
    print("============ BOOKBOT =============")
    print("Analyzing book found at books/frankenstein.txt...")
    print("----------- Word Count ----------")
    print(word_count(text))
    print("--------- Character Count -------")
    char_count_dict = char_count(text)
    # print(char_count_dict)
    for  item in sort_char_count(char_count_dict):
        print(f"{item['char']}: {item['count']}")
    print("============= END ===============")

main(file_path)