
def sort_on(items):
    return items["num"]

def adjust_dic(dic):
    list = []
    adjusted_dic = {}

    for case in dic:
        list.append({"name": case, "num": dic[case]})
    list.sort(reverse=True, key=sort_on)
    return list

def count_characters(text):
    dic = {}

    for c in text:
        c_lowered = c.lower()
        if c_lowered not in dic:
            dic[c_lowered] = 1
        else:
            dic[c_lowered] += 1

    return dic

def get_num_words(text):
    words = text.split()
    return len(words)