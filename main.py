t9 = {
    "a": "2", "b": "2", "c": "2",
    "d": "3", "e": "3", "f": "3",
    "g": "4", "h": "4", "i": "4",
    "j": "5", "k": "5", "l": "5",
    "m": "6", "n": "6", "o": "6",
    "p": "7", "q": "7", "r": "7", "s": "7",
    "t": "8", "u": "8", "v": "8",
    "w": "9", "x": "9", "y": "9", "z": "9"
}

words = {}

def normalize(text):
    result = ""
    for c in text.lower():
        if c.isalpha() or c == " ":
            result += c
    return result

def to_t9(word):
    code = ""
    for c in word:
        code += t9.get(c, "")
    return code

def learn(text):
    for word in normalize(text).split():
        if word not in words:
            words[word] = [to_t9(word), 0]
        words[word][1] += 1

def suggest(input_value, limit=5):
    result = []
    is_number = input_value.isdigit()

    for word, (code, count) in words.items():
        if is_number:
            if code.startswith(input_value):
                result.append((word, count))
        else:
            if word.startswith(input_value.lower()):
                result.append((word, count))

    result.sort(key=lambda x: -x[1])
    return [w for w, _ in result[:limit]]

while True:
    mode = input("1 - ввод текста, 2 - ввод для подсказки, q - выход: ")

    if mode == "q":
        break

    if mode == "1":
        text = input("Введите текст: ")
        learn(text)

    if mode == "2":
        value = input("Введите слово или цифры: ")
        print(suggest(value))
