
def get_num_words(book_contents):
    words = book_contents.split()
    word_count = len(words)
    count_dict = {}
    list_ch = []
    for word in words:
        for character in word:
            ch = character.lower()
            if ch in count_dict :
                count_dict[ch] += 1
            else :
                count_dict[ch] = 1
    for key in count_dict:
        ch_dict = {}
        ch_dict["char"] = key
        ch_dict["num"] = count_dict[key]
        list_ch.append(ch_dict)

    def sort_on(item):
        return item["num"]
    
    list_ch.sort(reverse=True, key=sort_on)
    return word_count, count_dict, list_ch
