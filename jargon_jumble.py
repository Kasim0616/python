import random
words =["Kasim","Nihal","Basheer","Raguman"]

randomword = random.choice(words)
print(randomword)

splitted =list(randomword)
random.shuffle(splitted)
joined = "".join(splitted)
print(joined) 