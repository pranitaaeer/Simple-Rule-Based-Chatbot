import random
import re
from datetime import datetime

# predefine response

responses = {

    "greeting": [
        "Hello! How can I help you?",
        "Hi there! Nice to meet you!",
        "Hey! How are you doing?"
    ],

    "goodbye": [
        "Goodbye! Have a great day!",
        "See you soon!",
        "Bye! Take care!"
    ],

    "name": [
        "I'm a simple rule-based chatbot.",
        "You can call me ChatBot!"
    ],

    "feeling": [
        "I'm doing great! Thanks for asking.",
        "I'm just a bot, but I'm always ready to help!"
    ],

    "thanks": [
        "You're welcome!",
        "Happy to help!",
        "Anytime!"
    ],

    "help": [
        "I can respond to greetings, questions about my name, feelings, time, date and more."
    ]
}

# patterns
patterns = {

    "greeting": [
        r"\bhello\b",
        r"\bhi\b",
        r"\bhey\b",
        r"\bRadhe Radhe\b",
        r"\bhy\b",
        r"\bgood morning\b",
        r"\bgood evening\b"
        r"\bgud mrng\b"

    ],

    "goodbye": [
        r"\bbye\b",
        r"\bgoodbye\b",
        r"\bsee you\b",
        r"\bgud nyt\b",
        r"\bexit\b",
        r"\bquit\b"
    ],

    "name": [
        r"\byour name\b",
        r"\bwho are you\b",
        r"\bwhat are you\b"
        r"\bwhat is your name\b"

    ],

    "feeling": [
        r"\bhow are you\b",
        r"\bhow do you feel\b"
    ],

    "thanks": [
        r"\bthank you\b",
        r"\bthanks\b"
        r"\bdhanywaad\b"
        r"\btnx\b"

    ],

    "help": [
        r"\bhelp\b",
        r"\bwhat can you do\b"
        r"\bplz help me\b"
        r"\bi need your help\b"

    ],

    "time": [
        r"\btime\b",
        r"\bcurrent time\b"

    ],

    "date": [
        r"\bdate\b",
        r"\btoday's date\b",
        r"\bwhat day\b"
    ]
}

def clean_text(text):
    text=text.lower()

    # remove extra spaces
    text=text.strip()

    # re.sub(pattern,replacement,text on which op perform)
    text=re.sub(r"[^\w\s']","",text)  # [^\w\s']->exclude letters,num,underscore,space,tab,newline,apostrophe(')

    return text

def identify_intent(u_input):
    # check each intent and its keyword pattern
    for intent,keywords in patterns.items():
        # check match patterns
        for keyword in keywords:
            if re.search(keyword,u_input):
                return intent

    return "unknow"

def generate_res(intent) :
    if intent in responses:
        return random.choice(responses[intent])
    elif intent=="time":
        # ("%I:%M %P")->I: 12- hour format %M:Minutes %P: AM / PM
        curr_time=datetime.now().strtime("%I:%M %P")   
        return f"The current time is {curr_time}." 
    elif intent=="date":
        curr_date=datetime.now().strtime("%D-%M-%Y")    
        return f"Today's time is {curr_date}"
    else : return "Sorry, I didn't understand that. can you rephrase?"

# chatbot conversation

def start_chatbot():
    print("*"*45)
    print("      WELCOME TO SIMPLE CHATBOT")
    print("*"*45)

    print("Bot: Hello! I'm your chatbot")
    print("Bot: Type 'help' to see what i can do")
    print("Bot: type 'bye' to end the conversation ")

    while True:
        u_input=input("\n You: ")

        #clean the input
        cleaned_input=clean_text(u_input)
        if not cleaned_input:
            print("Bot: Please Enter something")
            continue
        intent=identify_intent(cleaned_input)

        bot_ans=generate_res(intent)    
        print("Bot: ",bot_ans)

        if intent=="goodbye":
            break 
        

# Run chatbot

if __name__ == "__main__":
    start_chatbot()






