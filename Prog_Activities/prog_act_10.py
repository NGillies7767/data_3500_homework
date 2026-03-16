"""
Programming Activity 1

Write a Python program that creates a list of all even numbers from 2 to 100 using list comprehension.
"""
even_num = [i for i in range(2, 101, 2)]
print(even_num)


"""
Programming Activity 2

Write a Python program that takes a list of strings as input, where some strings might have leading or trailing spaces.
Use list comprehension to remove these spaces from each string in the list.
"""
ex_string = ["    this   ", "is     ", " absurd \n   "]
fix_str = [s.strip() for s in ex_string]
print(fix_str)


"""
Programming Activity 3

Write a Python program which asks the user their name.  
Store their name in a string variable. Use the Upper() function to make 
all of the letters in their name upper case. Then, print to the console: 
welcome, NAME ALLCAPS!.
 - using input get the user name
 - change the string to be all upper case
 - print to the console: "welcome, NAME ALLCAPS!" (adding an exclamation
"""
username = input("Input your name: ")
print(f"welcome, {username.upper()}!")


"""
Programming Activity 4

Create a variable that stores the sentence below, and print the sentence to 
the console, before making any changes. Change the first letter in the 
sentence to be capitalized. Change the first instance of Whoa to be whoa 
(all lower case), and the second instance of Whoa to be WHOA(all upper case).  
Append a exclamation point to the end of the sentence. 
Then re-print the sentence to the console.

sentence = "dude, I just biked down that mountain and at first I was like 
Whoa, and then I was like Whoa"
 - using the string variable sentence, change the first letter to upper 
   case using capitalize()
 - create a list called "words" that stores all the words in the sentence 
   in a list using the split() function.
 - change the first "Whoa" to "whoa", and the second "Whoa" to "WHOA".
 - append an exclamation point.
 - print the new sentence.
"""
sentence = "dude, I just biked down that mountain and at first I was like Whoa, and then I was like Whoa"
print(sentence)
words = sentence.split(" ")

# capitalize first word (without removing other capitalization)
words[0] = words[0].capitalize()

# add exclamation mark
words[len(words)-1] = words[len(words)-1] + "!"

# replace "Whoa" based on it's position
whoa1_ind = words.index("Whoa,")
whoa2_ind = words.index("Whoa!")
words[whoa1_ind] = words[whoa1_ind].lower()
words[whoa2_ind] = words[whoa2_ind].upper()
new_sentence = " ".join(words)
print(new_sentence)
