# The script of the game goes in this file.

# Declare characters used by this game. The color argument colorizes the
# name of the character.

define wenwen = Character("WenWen", color="#7DB9D2")
define cousin = Character("Li Ming", color="#CCAFDB")


# The game starts here.

label start:

scene bg room
with fade
show wenwen normal
"WenWen is a Chinese student who grew up abroad and speaks Chinese but has never lived in China. He’s visiting Shanghai for the first time to meet relatives and friends. "

scene bg shanghai
with fade
show wenwen happy
"WenWen visits his cousin Li Ming at his home in Shanghai." 
hide wenwen

scene bg chocolate
with fade
"He brings a nice box of chocolates."
show wenwen delighted
wenwen "Hey, cousin! I brought something for you."

scene bg shanghai
with fade
show cousin normal at right
show wenwen delighted at left

"As Wen Wen holds out the gift, something strange happens."

hide wenwen
show cousin angry
cousin "No no, you don't need to give me anything! You shouldn't have!"

"He waves his hands, almost pushing the box back toward Wen Wen."

hide cousin
show wenwen confused
"But Wen Wen knows Li Ming likes chocolate. He's seen the empty wrappers on his cousin's WeChat moments."

show cousin angry at right
show wenwen confused at left
cousin "*continues refusing* Really, I can't take this. It's too much!"

hide cousin
show wenwen sad
"Now Wen Wen stands there, unsure. What should he do?"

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

show wenwen confused
wenwen "Oh... okay, if you don't want it I'll take it back."

"He starts to pull the gift away."

show cousin sad at right
cousin "Oh... okay..."

"A long, awkward silence fills the room."

hide cousin
hide wenwen

scene bg black
with fade

"In many Chinese contexts, refusing a gift at first is a polite ritual — not a real refusal. By accepting the 'no' literally, Wen Wen has accidentally embarrassed them both."

jump end
# Outcome A - End

# Outcome B - Better Interpretation
label outcome_b:

show wenwen happy at left
wenwen "Please take it, it's really nothing. I bought them especially for you."

show cousin normal at right
cousin "No, really, you shouldn't have spent your money..."

show wenwen delighted at left
wenwen "I wanted to. Please, it would make me happy."

cousin "...Well..."

show cousin happy at right
"A small smile cracks through Li Ming's politeness."

cousin "Okay okay, thank you! That's very kind of you."

show cousin delighted at right
show wenwen delighted at left
"He finally accepts the gift, and the tension dissolves into warmth."

scene bg black
with fade

"Gift exchanges in Chinese culture often follow a ritual of refusal and insistence. By offering a second time, Wen Wen showed he understood — even without knowing the rules."

jump end
# Outcome B - End

# Outcome C - Best Cultural Understanding
label outcome_c:

show wenwen normal
"Without saying a word, Wen Wen gently places the chocolates on the table."

show cousin confused at right
cousin "Eh? Wen Wen —"

hide cousin
show wenwen happy at left
wenwen "Cousin. I traveled all the way from abroad to meet you. Please let me give you this small gift. It would mean a lot to me."

"He meets Li Ming's eyes warmly but firmly."

show cousin happy at right
"Li Ming hesitates — then his face breaks into a genuine laugh."

show cousin delighted at right
cousin "Hahaha! You really understand Chinese culture, don't you?"

show cousin happy at right
show wenwen delighted at left
"He picks up the chocolates, finally accepting."

hide wenwen 
show cousin delighted
cousin "Thank you, cousin. Really. This means a lot."

scene bg black
with fade

"By insisting with warmth and sincerity — without backing down — Wen Wen completed the unspoken ritual. The exchange wasn't about the gift at all."

"It was about showing humility, connection, and the dance of mutual care."

jump end
# Outcome C - End

# End of Scene
label end:

return
