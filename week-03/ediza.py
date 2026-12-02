print("EDIZA: Hello! I'm EDIZA. Tell me what's on your mind.")

general_responses = ["Please tell me more.", "How does that make you feel?", "What makes you say that?"]
response_index = 0

marks = [".", ",", "!", "?", ":", "@", "#", "$", "%", "&"]

keyword_responses = {
    "mother": "Tell me more about your family.",
    "father": "Tell me more about your family.",
    "edinburgh": "What is it like living in Edinburgh?",
    "university": "What do you think about your studies?"
}

changing_pronouns = {
    "i": "you",
    "am": "are",
    "my": "your",
    "me": "you"
}

while True:
    message = input("You: ")
    for i in message:
        for j in marks:
            if i == j:
                message = message.replace(i, ' ')
    message = message.strip().lower()
    if message == "bye":
        print("EDIZA: Goodbye!")
        break 
    elif message == "hello, how is it going?":
        print("EDIZA: Well! How about you?")
    elif message == "":
        print("EDIZA: Even a chatbot needs something to go on.")
    else:
        words = []
        word = ""
        for character in message + " ":
            if character == " ":
                if word != "":
                    words.append(word)
                    word = ""
            else:
                word = word + character

        if words[0] == "i":
            reply = "" 
            for i in words:
                if i in changing_pronouns:
                    reply = reply + ' ' + changing_pronouns[i]
                else:
                    reply = reply + ' ' + i
            print(f"EDIZA: Why do you say{reply}?")
        
        else:
            reply = ""
            for i in words:
                for j in keyword_responses:
                    if j == i:
                        reply =  keyword_responses[j]
                        break
                if reply != "":
                    break
            if reply != "":
                print("EDIZA:", reply)
            else:
                reply = general_responses[response_index % len(general_responses)]
                print("EDIZA:", reply)
                response_index = response_index + 1
