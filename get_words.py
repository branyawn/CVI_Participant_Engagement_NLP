#some dependencies
import csv


#import a text file
def get_text(path_to_file) -> str:
    with open(path_to_file) as f:
        return f.read() 

#count words in text file
def words_in_text(text: str) -> int:
    words = text.split()
    num_words = len(words)
    return num_words

#make output pretty
#def print_report(csv_path, text_words, sort_char):
#    print("============ BOOKBOT ============")
#    print(f"Analyzing book found at {book_path}")
#    print("----------- Word Count ----------")
#    print(f"Found {text_words} total words")
#    print("--------- Character Count -------")
#    for char in sort_char:
#        if char[0].isalpha():
#            print(f"{char[0]}: {char[1]}")
#    print("============= END ===============")

#main call function outlined with error handling use case of script
def main():
    text = get_text(csv_path)
    text_words = words_in_text(book)
#    book_char = char_count(book)
#    sort_char = chars_dict_to_sorted_list(book_char)
#    print_report(book_path, book_words, sort_char)

main()