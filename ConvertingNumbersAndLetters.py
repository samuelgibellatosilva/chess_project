

def TranslateLetterToNumber(letter):
    return ord(letter.upper()) - ord("A") + 1

def TranslateNumberToLetter(number):
    return chr(number + 64)
