# A simple compiler for pascal language 
# we need only to have two tables : one for the keyword 
# and the other for the logic operators because they are a subsets from the
# superset created with the regex () indentifier.
# the other cases like if the word is an operator or a separator we test it 
# by the state we are in so it only needs an if else statement

# macros
keywords = ["program",
            "var",
            "int",
            "double",
            "bool",
            "function"
            "if",
            "then",
            "else",
            "while",
            "do",
            "begin",
            "end",
            "return",
            "true",
            "false"]

word_opb = ["and",
            "or",
            "xor",
            "div",
            "mod"]

word_opu = ["not"]

boolean_cte = ["true",
               "flase"]
# gloabas
tokens = []

# definitions
def send(token_type, word):
    tokens.append((token_type, word)) # a tupple (token_type, word)
                                      # token_types:
                                      # ident, opu, opd, keyword, cte, separator 

def error(message):
    # later todo : find a way to manipulate errors using this one function
    print("lexical error:", message)
    raise SystemExit

def state_identifier(ch, word_chars, f):
    word_chars.append(ch)
    ch = f.read(1)

    if ch.isalnum() or ch == "_":
         return state_identifier(ch, word_chars, f)

    if ch == "" or ch.isspace():
        word = "".join(word_chars)

        if word in keywords:
            send("keyword", word)
        elif word in word_opb:
            send("opd", word)
        elif word in word_opu:
            send("opu", word)
        elif word in boolean_cte:
            send("cte", word)

        else:
            send("indentifier", word)

    else:
        word = "".join(word_chars)
        error(f"illegal character '{ch}' after '{word}'")

def state_(ch, word_chars, f):
    word_chars.append(ch)
    ch = f.read(1)
    
    if ch == "" or ch.isspace():
        word = "".join(word_chars)
        send("opb", word)

    elif ch.isalpha():  
        word = "".join(word_chars)
        send("opu", word)
        return state_identifier(ch, [], f)

    elif ch.isdigit():
        word = "".join(word_chars)
        send("opu", word)
        # return state_digit(ch, [], f)

    elif ch == "(":
        word = "".join(word_chars)
        send("opu", word)
        # return state_separator(ch, [], f)

    else:
        word = "".join(word_chars)
        error(f"illegal character '{ch}' after '{word}'")


# main    
with open("program.txt", encoding="utf-8") as f:
    while True:
        ch = f.read(1)

        if ch == "":
            break
        # elif ch.isspace():
        #     continue

        elif ch.isalpha() or ch == "_":
            state_identifier(ch, [], f)

        # elif condition 
        #     state_X


print(tokens) 
