def num_of_words(str):
    words = str.split()
    return len(words)

def num_of_chars(str):
    result={}
    for char in str.lower():
        if char not in result:
            result[char] = 1
        else:
            result[char] += 1

    return result

def sort_dict(dict):
    result=[]
    for key in dict:
        result.append({"char":key,"num":dict[key]})
    # sorted_result = sorted(result,key=lambda x: x['num'],reverse=True)
    result.sort(key=lambda x: x['num'],reverse=True)

    return result

