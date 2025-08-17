def longest_substring_without_repeat(st):
    i = j = 0
    sett = list()
    max_substring = ""
    while i < len(st) and j < len(st):
        while st[j] in sett:
            sett.remove(st[i])
            i+=1
        sett.append(st[j])
        if len(max_substring) <= len(sett):
            max_substring = ''.join(sett)
        j+=1
    return max_substring
    

strin = "abcdefghijklmnopqiirstuvwxyizi"
print(longest_substring_without_repeat(strin))
