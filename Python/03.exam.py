def decode(s):
    def helper(index):
        result = ''
        num = 0
        while index < len(s):
            char = s[index]
            if char.isdigit():
                num = num * 10 + int(char)
            elif char == "[":
                index,decode_str = helper(index +1)
                result += decode_str * num
                num = 0
            elif char == "]":
                return index,result
            else:
                result += char
            index +=1
        return index, result
    return helper(0)[1]

print(decode("3[ab2[c]]"))