"""
This program takes a string as input and returns its plural following 
english grammar.
"""
green = '\033[92m'
reset = '\u001b[0m'


consonants = 'bcdfghlmnpqrstvzwkj'
vowels = 'aeiou'

rule1 = ("ch", "sh", "x", "z", "o", "s", "ss") # Add "-es" for words that end with these
special = {  # words whose plurals are a bit weird
    "calf": "calfes", # Words that end in 'f' but do not ass 's' at the end
    "elf": "elves",
    "half": "halves",
    "leaf": "leaves",
    "life": "lives",
    "loaf": "loaves",
    "knife": "knives",
    "scarf": "scarves",
    "self": "selves",
    "shelf": "shelves",
    "thief": "thieves",
    "wife": "wives",
    "wolf": "wolves",
    "child": "children", # Irregular Plurals
    "person": "people",
    "mouse": "mice",
    "goose": "geese",
    "ox": "oxen",
    "fish": "fish",
    "sheep": "sheep",
    "salmon": "salmon",
    "tooth": "teeth",
    "foot": "feet",
    "datum": "data", # Words that come from Latin and Greek use the plural form they have in their original language.
    "crisis": "crises",
    "basis": "bases",
    "larva": "larvae",
    "medium": "media",
    "thesis": "theses",
    "nucleus": "nuclei",
    "formula": "formuae",
    "curriculum": "curricula",
    "analysis": "analyses",
    "stimulus": "stimuli",
    "criterion": "criteria",
    "bacterium": "bacteria",
    "hypothesis": "hypotheses",
    "bacillus": "bacilli",
    "phenomenon": "phenomena"
}

def add(word, letter): #Function to add letters to words
    word = list(word)
    word.append(letter)
    word = ''.join(word)
    return green + word # Do not reset so the letter(s) added appear green, too

def replace(word, index, replace):
    word = list(word)
    word[index] = replace
    word = ''.join(word)
    return green + word

def standard(word):
    return add(word, "s")

def about():
    about = """Hello! I'm Muhammad, a 15 years old programmer from Italy. I've been coding since i was 11, starting with
scratch, and have since moved on to python, c, javascript and all sorts of other things. In my free time, i like 
editing Wikipedia (you can often find errors in there...) or, as you can tell, coding.
You can find me online at:
   - Hacker News: https://news.ycombinator.com/user?id=Muhammad523
   - Mastodon: https://fosstodon.org/@MuhammadFreeSoftware
   - Codeberg: https://codeberg.org/MukiFreeSoftware
   - GitHub: https://github.com/MukiPython/ (I'm not that active there)
"""
    print(about)

print("Enter a word to get its plural form, type 'exit' to exit, or 'about' for info on this project.")

while True:
    try:
        word = input(green + ">>> " + reset).lower() # Grammar is case-insensitive, as far as i know
        if word == 'exit':
            print(green + "See you next time!" + reset)
            break
        elif word == 'about':
            about()
        elif word in special:
            print(green + special[word] + reset)
            print("\n")
        elif word[len(word)-1] == 'o' and word[len(word)-2] in vowels:
            print(add(word, "s"))
            print("\n")
        elif word.endswith(rule1):
            print(add(word, "es"))
            print("\n")
        elif word[len(word)-1] == 'y' and word[len(word)-2] in consonants:
            word = replace(word, len(word)-1, 'i') # Replace the last letter(y) with 'i'
            print(add(word, "es"))
            print("\n")    
        else:
            print(standard(word))
            print("\n")
    except KeyboardInterrupt: # In case of control + c
        print() # print an empty line so the user doesnt see '^CSee you next time!'
        print(green + "See you next time!" + reset)
        break        
