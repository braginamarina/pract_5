result = ""

while True:
    word = input("введите слово: ")
    if word == "stop":
        break
    result += word + " "

print(result)