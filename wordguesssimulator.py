import random
import time
import pandas as pd
import datetime as dt
start = time.time()
open("pepsi.txt" , "w").close()
words = ["I", "like" , "learning"]
word = random.choice(words)
words.remove(word)
print("Guess the word")
n = 0
while True:
    letter = input("Guess the letter: ")
    if letter == word[n]:
        with open("pepsi.txt" , "a") as file:
            file.write(letter)
        n = n+1
    else:
        print("sorry! try again")
    if n == len(word):
        break
with open("pepsi.txt" , "r+") as file1:
    reading = file1.read()
    file1.write(" ")
    print("You guessed the word i.e :" , reading)
#################################################################################################################
word1 = random.choice(words)
words.remove(word1)
print("Guess the word")
n = 0
while True:
    letter1 = input("Guess the letter: ")
    if letter1 == word1[n]:
        with open("pepsi.txt" , "a") as file:
            file.write(letter1)
            n = n+1
    else:
        print("sorry! try again")
    if n == len(word1):
        break
with open("pepsi.txt" , "r+") as file1:
    reading1 = file1.read()
    file1.write(" ")
    print("You guessed the word i.e :" , reading1)
##################################################################################################################
word2 = random.choice(words)
print("Guess the word")
n = 0
while True:
    letter2 = input("Guess the letter: ")
    if letter2 == word2[n]:
        with open("pepsi.txt" , "a") as file:
            file.write(letter2)
            n = n+1
    else:
        print("sorry! try again")
    if n == len(word2):
        break
with open("pepsi.txt" , "r+") as file1:
    reading2 = file1.read()
    file1.write(" ")
    print("You guessed the word i.e :" , reading2)
##################################################################################################################
with open("pepsi.txt" , "r+") as filecheck:
    sentence = filecheck.read()
print(sentence , "Make them in right order")
rso = input("Input the sentence :")
if rso == "I like learning" :
    print("Hooray! You guessed the sentence")
else :
    print("sorry! try again later")
###################################################################################################################
name = input("ENTER YOUR NAME : ")
date = dt.date.today()
end = time.time()
total_time = end - start
###################################################################################################################
Player_data = pd.DataFrame({
    'Name': [name],
    'Date': [date],
    'Time': [total_time]} , index = ["1"])
print(Player_data)

