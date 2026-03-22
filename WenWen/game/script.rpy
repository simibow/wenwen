# The script of the game goes in this file

# allowing changes on the background positioning !DO NOT CHANGE
init python:
    config.gl_resize = True

# Declare characters used by this game. The color argument colorizes the
# name of the character

define wenwen = Character("WenWen", color="#7DB9D2")
define cousin = Character("Li Ming", color="#CCAFDB")

# custom positioning of the character at the vertical center !DO NOT CHANGE
transform vcenter_left:
    xalign 0.0
    yalign 0.5

transform vcenter_right:
    xalign 1.0
    yalign 0.5

transform vcenter_center:
    xalign 0.5
    yalign 0.5

# Locked stories tracker
default persistent.douyin_trends_unlocked = False

# Unlock a new story screen
# Here the user inputs a code to unlock a new story
screen code_unlock():

    tag menu
    modal True
    default code_input = ""

    frame:
        xalign 0.5
        yalign 0.5
        padding (30, 30)

        vbox:
            spacing 15

            text "Enter Unlock Code" size 40

            input value ScreenVariableInputValue("code_input") length 20

            textbutton "Unlock":
                action Function(check_code, code_input)

            textbutton "Back":
                action Return()

            key "K_RETURN" action Function(check_code, code_input)

# Unlock stories
# Check if the code matches with the one set in the system
init python:

    def check_code(code):

        code = code.strip().lower()

        if code == "wenwen2":
            persistent.douyin_trends_unlocked = True
            renpy.notify("Story 3 Unlocked!")
            # Redirect to Story 3      
            renpy.hide_screen("code_unlock")
            renpy.jump("level_douyin_trends")
        else:
            renpy.notify("Invalid code")

# Story selection menu
label start:

scene bg shanghai
with fade

while True:

    menu:
        "Choose a story:"

        "Story 1 - Chocolate Gift":
            jump level_chocolate

        "Story 2 - The bill battle":
            jump level_bill_battle

        "Story 3 - Douyin Trends" if persistent.douyin_trends_unlocked:
            jump level_douyin_trends

        "Story 3 - Douyin Trends 🔒" if not persistent.douyin_trends_unlocked:
            call screen code_unlock

# Chocolate Gift Level - Start 
# Story beginning
label level_chocolate:

scene bg room:
    fit "cover"
with fade
show wenwen normal at truecenter
"WenWen is a Chinese student who grew up abroad and speaks Chinese but has never lived in China. He’s visiting Shanghai for the first time to meet relatives and friends. "

play music "audio/urban_sounds.mp3" fadein 1.0
scene bg shanghai:
    fit "cover"
with fade
show wenwen happy at truecenter
"WenWen visits his cousin Li Ming at his home in Shanghai." 
hide wenwen

scene bg chocolate:
    fit "cover"
with fade
play sound "audio/chocolate_wrapper.mp3"
"He brings a nice box of chocolates."
show wenwen delighted at truecenter
wenwen "Hey, cousin! I brought something for you."
stop sound

scene bg shanghai:
    fit "cover"
show cousin normal at vcenter_right
show wenwen delighted at vcenter_left

"As Wen Wen holds out the gift, something strange happens."

hide wenwen
show cousin irritated at truecenter
cousin "No no, you don't need to give me anything! You shouldn't have!"

"He waves his hands, almost pushing the box back toward Wen Wen."

hide cousin
show wenwen confused at vcenter_left
"But Wen Wen knows Li Ming likes chocolate. He's seen the empty wrappers on his cousin's WeChat moments."

show cousin irritated at vcenter_right
show wenwen confused at vcenter_left
cousin "*continues refusing* Really, I can't take this. It's too much!"

hide cousin
show wenwen sad at vcenter_left
"Now Wen Wen stands there, unsure. What should he do?"
# Story beginning - End 

# Player Choice Menu
menu:
    "How should Wen Wen respond?"

    "A. “Oh okay, if you don’t want it I’ll take it back.”":
        jump outcome_a

    "B. “Please take it, it’s really nothing.” (offer again)":
        jump outcome_b

    "C. Place the gift on the table and insist.":
        jump outcome_c

# Outcome A - Wrong Interpretation
label outcome_a:

show wenwen confused at vcenter_left
wenwen "Oh... okay, if you don't want it I'll take it back."

"He starts to pull the gift away."

show cousin sad at vcenter_right
cousin "Oh... okay..."

"A long, awkward silence fills the room."

hide cousin
hide wenwen

stop music
scene bg black:
    fit "cover"
with fade

"In many Chinese contexts, refusing a gift at first is a polite ritual — not a real refusal. By accepting the 'no' literally, Wen Wen has accidentally embarrassed them both."

jump end
# Outcome A - End

# Outcome B - Better Interpretation
label outcome_b:

show wenwen happy at vcenter_left
wenwen "Please take it, it's really nothing. I bought them especially for you."

show cousin normal at vcenter_right
cousin "No, really, you shouldn't have spent your money..."

show wenwen delighted at vcenter_left
wenwen "I wanted to. Please, it would make me happy."

cousin "...Well..."

show cousin happy at vcenter_right
"A small smile cracks through Li Ming's politeness."

cousin "Okay okay, thank you! That's very kind of you."

show cousin delighted at vcenter_right
show wenwen delighted at vcenter_left
"He finally accepts the gift, and the tension dissolves into warmth."
stop music

scene bg black:
    fit "cover"
with fade

"Gift exchanges in Chinese culture often follow a ritual of refusal and insistence. By offering a second time, Wen Wen showed he understood — even without knowing the rules."

jump end
# Outcome B - End

# Outcome C - Best Cultural Understanding
label outcome_c:

show wenwen normal at vcenter_left
"Without saying a word, Wen Wen gently places the chocolates on the table."

show cousin confused at vcenter_right
cousin "Eh? Wen Wen —"

hide cousin
show wenwen happy at vcenter_left
wenwen "Cousin. I traveled all the way from abroad to meet you. Please let me give you this small gift. It would mean a lot to me."

"He meets Li Ming's eyes warmly but firmly."

show cousin happy at vcenter_right
"Li Ming hesitates — then his face breaks into a genuine laugh."

show cousin delighted at vcenter_right
cousin "Hahaha! You really understand Chinese culture, don't you?"

show cousin happy at vcenter_right
show wenwen delighted at vcenter_left
"He picks up the chocolates, finally accepting."

hide wenwen 
show cousin delighted at truecenter
cousin "Thank you, cousin. Really. This means a lot."
stop music

scene bg black:
    fit "cover"
with fade

"By insisting with warmth and sincerity — without backing down — Wen Wen completed the unspoken ritual. The exchange wasn't about the gift at all."

"It was about showing humility, connection, and the dance of mutual care."

jump end
# Outcome C - End

# End Scene - Reflection 
label end:
scene bg shanghai:
    fit "cover"
with fade

play music "audio/urban_sounds.mp3" fadein 1.0 loop
"Later that evening, Wen Wen sits alone on the balcony of his hotel room."

show wenwen normal at truecenter
"He thinks about the gift. About Li Ming's refusal. About the awkward moment that could have gone so wrong."

show wenwen confused at truecenter
wenwen "Why did he refuse at first?"

"Three possible answers drift through his mind."

# player choice menu 
menu:
    "What do you think? Why did Li Ming refuse the gift?"

    "A. Because Chinese people dislike gifts.":
        jump wrong_answer_a

    "B. Because Li Ming recently became allergic to chocolate and didn't want to say.":
        jump wrong_answer_b

    "C. Because by rejecting the first offer, you show humility and politeness.":
        jump correct_answer_c

# Wrong Answer A
label wrong_answer_a:

show wenwen confused at truecenter
wenwen "Maybe... they just don't like gifts?"

"The thought lingers, but something feels off."

"Li Ming's face afterward — when he finally accepted — wasn't the face of someone who disliked gifts. It was relief. Warmth."

"No. That's not right."
jump reflection
# Wrong Answer A - End

# Wrong Answer B
label wrong_answer_b:

show wenwen confused at truecenter
wenwen "Wait... did he develop a sudden chocolate allergy and just not tell me?"

show wenwen happy at truecenter
"He almost laughs at himself."

show wenwen normal at truecenter
"No. He saw Li Ming's eyes when the chocolates were mentioned. There was no fear. No hesitation about the gift itself."

"Just hesitation about... accepting."
jump reflection
# Wrong Answer B - End

# Correct Answer C
label correct_answer_c:

show wenwen happy at truecenter
wenwen "Ah..."

"A slow smile spreads across his face."

wenwen "By rejecting the first offer, you show humility and politeness."

show wenwen delighted at truecenter
"It wasn't about the gift. It was never about the gift."

"The refusal was an invitation — a dance where you show you care more about the person than the present."

"And by insisting, you show that your care runs even deeper."
stop music
jump final_lesson
# Correct Answer C - End

# Reflection before final lesson (for wrong answers)
label reflection:

show wenwen confused at truecenter
"He turns it over in his mind again and again until finally, the truth emerges."

show wenwen normal at truecenter
"By rejecting the first offer, you show humility and politeness. The gift is secondary. The relationship is primary."

"That's what he missed. That's what he now understands."
stop music
jump final_lesson
# Reflection - End

# Final Lesson for All Paths
label final_lesson:

scene bg lesson:
    fit "cover"
with fade

"In many Chinese cultural contexts, refusing a gift at first is not rejection — it is ritual."

"It says: 'I care more about you than about what you bring.'"

"It says: 'I am humble, not greedy.'"

"And when you insist — warmly, sincerely — you say back: 'I care about you enough to understand.'"

show wenwen delighted at truecenter
with dissolve

wenwen "It's not about the chocolate."

wenwen "It never was."

scene bg black:
    fit "cover"
with fade

"Some gifts are given twice: once in the hand, and once in the understanding."
# Final lesson - End 

jump start
# Chocolate Gift Level - End



# The bill battle story - Start
label level_bill_battle:

scene bg restaurant:
    fit "cover"
with fade

play music "audio/restaurant_ambience.mp3" fadein 1.0
show wenwen normal at vcenter_left
show cousin normal at vcenter_right

"Steam rises from bowls of noodles as WenWen and his cousin Li Ming finish lunch in a busy Shanghai noodle shop."

hide cousin 
show wenwen normal at truecenter
"WenWen wipes his mouth with a napkin."

show wenwen delighted at truecenter
wenwen "That was really good."

show wenwen normal at vcenter_left
show cousin delighted at vcenter_right
cousin "Of course. This place has the best noodles in the neighborhood."

hide cousin
hide wenwen
play music "audio/restaurant_bell.mp3" fadeout 1.0
"A waiter places the bill on the table."
stop music

show cousin normal at truecenter

"Before WenWen can even look at it, Li Ming instantly grabs it."

show cousin happy at truecenter
cousin "I'll pay."

hide cousin
show wenwen confused at truecenter
"WenWen freezes. Back home, everyone usually splits the bill."

"What should WenWen do?"

# DECISION POINT 1
menu:
    "How should WenWen respond?"

    "A. Let Li Ming pay without protest.":
        jump bill_choice_a

    "B. Reach for the bill and insist on paying.":
        jump bill_choice_b

    "C. Suggest splitting the bill.":
        jump bill_choice_c


# CHOICE A
label bill_choice_a:

hide wenwen

"Li Ming pays at the counter. He smiles politely and says nothing."

scene bg restaurantfront
with fade

show wenwen normal at vcenter_left
show cousin normal at vcenter_right

"They walk outside. Li Ming seems friendly but slightly distant."

hide wenwen
show cousin irritated at truecenter

cousin "Next time we eat, maybe you can choose the restaurant."

hide cousin
show wenwen confused at truecenter

"WenWen senses something slightly distant in Li Ming's tone."

wenwen "(Did I do something wrong? He offered to pay...)"

jump bill_reflection


# CHOICE B
label bill_choice_b:
play music "audio/restaurant_ambience.mp3" fadein 1.0

show wenwen normal at truecenter

wenwen "No no, I'll pay."

hide wenwen
show cousin normal at truecenter

"Li Ming immediately pulls the bill back."

cousin "Impossible! You're visiting!"

show wenwen happy at vcenter_left
show cousin happy at vcenter_right

"They both laugh as they tug the receipt back and forth."

# DECISION POINT 2
menu:
    "How should WenWen continue?"

    "A. Continue insisting that he will pay.":
        jump bill_choice_b1

    "B. Give up and let Li Ming pay.":
        jump bill_choice_b2

    "C. Suggest splitting the bill.":
        jump bill_choice_c


# CHOICE B1 (Best outcome)
label bill_choice_b1:

hide cousin
show wenwen happy at truecenter

wenwen "You paid yesterday. Today is my turn."

hide wenwen
show cousin happy at truecenter

cousin "You're learning!"

hide cousin
"They continue the playful argument."

"Eventually Li Ming wins and pays, but he looks pleased."

show cousin happy at truecenter
cousin "Next time, I'll let you win."

stop music fadeout 1.0
jump bill_reflection


# CHOICE B2
label bill_choice_b2:

hide cousin
show wenwen normal at truecenter

wenwen "Okay okay, you pay."

hide wenwen
show cousin normal at truecenter

"Li Ming shrugs and pays."

stop music fadeout 1.0

scene bg restaurantfront
with fade
hide cousin
"They leave the restaurant."

jump bill_reflection


# CHOICE C
label bill_choice_c:

play music "audio/restaurant_ambience.mp3" fadein 1.0
show wenwen normal at truecenter
hide cousin

wenwen "Why don't we split the bill?"

hide wenwen
show cousin confused at truecenter

"Li Ming pauses, puzzled."

cousin "Split? We're cousins."

"He laughs awkwardly."

cousin "This isn't business."
stop music fadeout 1.0

jump bill_reflection


# REFLECTION SCENE
label bill_reflection:

scene bg room:
    fit "cover"
with fade

show wenwen normal at truecenter

"Later that evening, WenWen thinks about the lunch."

show wenwen confused at truecenter

wenwen "Why did Li Ming insist on paying and expect resistance?"

menu:
    "What is the real reason?"

    "A. Because Chinese people dislike splitting bills.":
        jump bill_wrong_a

    "B. Because insisting on paying shows generosity and gives 'face'.":
        jump bill_correct

    "C. Because restaurants in China don't allow splitting bills.":
        jump bill_wrong_c


# WRONG ANSWER A
label bill_wrong_a:

show wenwen confused at truecenter

wenwen "Maybe people here just dislike splitting bills..."

"But that doesn't explain why Li Ming seemed to expect a little resistance."

jump bill_lesson


# WRONG ANSWER C
label bill_wrong_c:

show wenwen confused at truecenter

wenwen "Maybe restaurants here don't allow splitting the bill."

"But he remembers seeing other people arguing over the bill too."

jump bill_lesson


# CORRECT ANSWER
label bill_correct:

show wenwen happy at truecenter

wenwen "Ah... it's about face."

jump bill_lesson


# FINAL LESSON
label bill_lesson:

scene bg lesson:
    fit "cover"
with fade

"In many Chinese social situations, insisting on paying the bill is a way of showing generosity and maintaining 'face'."

"Friends and family may playfully argue over who pays."

"The ritual shows respect, generosity and care for the relationship."

show wenwen delighted at truecenter

wenwen "It's not really about the money."

wenwen "It's about showing respect."

scene bg black
with fade

"The bill isn't just payment."

"It's a social dance."

jump start
# The bill battle story - End

# The Douyin trends story - Start
label level_douyin_trends:

scene bg room:
    fit "cover"
with fade

show wenwen normal at truecenter

"WenWen is doomscrolling through Douyin, fascinated by trending videos in China."

jump start
# The Douyin trends story - End