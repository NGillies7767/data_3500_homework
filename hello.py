
word = ["you!", "me!", "everyone!", "world!"]
index = 0

while True:
    try:
        print("Hello " + word[index])
        index += 1
    except IndexError:
        raise NotImplementedError("This script only knows a few words")
