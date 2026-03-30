#python initialization
init python:
    import requests

    def evaluate_response(player_text, situation, personality):

        url = "https://api.groq.com/openai/v1/chat/completions"

        headers = {
            "Authorization": "Bearer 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",
            "Content-Type": "application/json"
        }

        prompt = f"""
        You are a KIND and LENIENT therapy evaluator.

        A GOOD response:
        - shows empathy OR
        - attempts to comfort OR
        - is not harmful

        A BAD response:
        - is rude
        - dismisses feelings
        - is clearly unhelpful

        IMPORTANT:
        - Be forgiving
        - If the response is even slightly supportive, mark it GOOD

        Personality: {personality}
        Situation: {situation}

        Player response: "{player_text}"

        TASK:
        1. Decide GOOD or BAD
        2. Respond as the fairy in ONE short sentence

        FORMAT STRICTLY:
        GOOD: <reaction>
        OR
        BAD: <reaction>
        """

        data = {
            "model": "llama-3.3-70b-versatile",
            "messages": [
                {"role": "user", "content": prompt}
            ],
            "temperature": 0.7
        }

        try:
            response = requests.post(url, headers=headers, json=data)
            result = response.json()

            if "choices" not in result:
                return "BAD", "I don't feel understood..."

            reply = result["choices"][0]["message"]["content"].strip()

            print("AI RAW:", reply)

            if reply.startswith("GOOD"):
                return "GOOD", reply.replace("GOOD:", "").strip()
            else:
                return "BAD", reply.replace("BAD:", "").strip()

        except:
            return "BAD", "Something feels off..."

#characters
define winifred = Character('Winifred the Witch', color = "#53A822")
define batholomew = Character('Batholomew', color = "#9e4fda")
define rosalisa = Character('Rosalisa', color = "#d1da2f")
define vixwell = Character('Vixwell', color = "#31b1cb")

default happiness1 = 0
default happiness2 = 0
default happiness3 = 0

#game intro: part 0
label start:
    #background
    scene bg witch hut
    #dialogue
    "At the Witch hut"

    show winifred sad
    winifred "I need to buy a new cauldron but I'm too broke!"
    winifred "I need three magical crystals..."

    show winifred happy
    winifred "Oh! I have an idea"

    show winifred neutral
    winifred "The fairies always need help with their problems"
    winifred "They will give me a crystal each in return for helping them"
    winifred "I'll need help three fairies"
    winifred "Heheheh"

    "Are you ready to start therapy?"

    menu:
        "Yes":
            jump partone
        "No, I need a refresh":
            "Take your time..."
            jump start


#fairy one: part 1
label partone:
    #background
    scene bg therapy room
    #dialogue
    show winifred neutral at left
    show batholomew sad at right
    batholomew "A troll hit me with a stick! What a monster! How dare they?!"

    jump batholomew_loop


label batholomew_loop:

    $ response = renpy.input("What do you say to Batholomew?")

    #ai integration to be added here

    $ result, ai_reply = evaluate_response(
        response,
        "Fairy was hit by a troll and is angry",
        "angry, hurt, easily frustrated but wants to be understood"
    )

    if result == "GOOD":
        $ happiness1 += 1
    else:
        $ happiness1 -= 1

    batholomew "[ai_reply]"

    if happiness1 <= 0:
        show batholomew sad at right
    elif happiness1 == 1:
        show batholomew neutral at right
    elif happiness1 >= 2:
        show batholomew happy at right

    #check win/lose

    if happiness1 >= 2:
        "Batholomew is now happy and gives you a crystal!"
        jump parttwo

    if happiness1 <= -2:
        jump lose

    jump batholomew_loop


#fairy two: part 2
label parttwo:

    scene bg therapy room

    show winifred neutral at left
    show rosalisa sad at right
    rosalisa "All the other fairies exclude me..."

    jump rosalisa_loop


label rosalisa_loop:

    $ response = renpy.input("What do you say to Rosalisa?")

    $ result, ai_reply = evaluate_response(
        response,
        "Fairy feels like they're being excluded by the others",
        "sad, insecure, feels ignored, wants validation"
    )

    if result == "GOOD":
        $ happiness2 += 1
    else:
        $ happiness2 -= 1

    rosalisa "[ai_reply]"

    if happiness2 <= 0:
        show rosalisa sad at right
    elif happiness2 == 1:
        show rosalisa neutral at right
    elif happiness2 >= 2:
        show rosalisa happy at right

    #check win/lose

    if happiness2 >= 2:
        "Rosalisa gives you a crystal!"
        jump partthree

    if happiness2 <= -2:
        jump lose

    jump rosalisa_loop

#Vixwell: part 3
label partthree:

    scene bg therapy room

    show winifred neutral at left
    show vixwell sad at right
    vixwell "I feel lost in life... I don't know what kind of magic I'll pursue at magic school"

    jump vixwell_loop


label vixwell_loop:

    $ response = renpy.input("What do you say to Vixwell?")

    $ result, ai_reply = evaluate_response(
        response,
        "Fairy feels lost in life, doesn't know what they'll pursue at magic school",
        "lost, thoughtful, confused about life, responds to guidance"
    )

    if result == "GOOD":
        $ happiness3 += 1
    else:
        $ happiness3 -= 1

    vixwell "[ai_reply]"

    if happiness3 <= 0:
        show vixwell sad at right
    elif happiness3 == 1:
        show vixwell neutral at right
    elif happiness3 >= 2:
        show vixwell happy at right

    #check win/lose

    if happiness3 >= 2:
        jump win

    if happiness3 <= -2:
        jump lose

    jump vixwell_loop

#win screen
label win:
    scene bg black
    show winifred happy
    "You helped all the fairies and got all 3 crystals!"
    "You can now buy your cauldron!"
    return

#lose screen
label lose:
    scene bg black
    show winifred sad
    "You failed to help a fairy..."
    "The Witch remains broke forever."
    return