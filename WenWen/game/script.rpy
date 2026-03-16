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


# Chocolate Gift Level - Start 
# Story beginning
label start:

scene bg room:
    fit "cover"
with fade
show wenwen normal at truecenter
"WenWen is a Chinese student who grew up abroad and speaks Chinese but has never lived in China. He’s visiting Shanghai for the first time to meet relatives and friends. "

scene bg shanghai:
    fit "cover"
with fade
show wenwen happy at truecenter
"WenWen visits his cousin Li Ming at his home in Shanghai." 
hide wenwen

scene bg chocolate:
    fit "cover"
with fade
"He brings a nice box of chocolates."
show wenwen delighted at truecenter
wenwen "Hey, cousin! I brought something for you."

scene bg shanghai:
    fit "cover"
show cousin normal at vcenter_right
show wenwen delighted at vcenter_left

"As Wen Wen holds out the gift, something strange happens."

hide wenwen
show cousin angry at truecenter
cousin "No no, you don't need to give me anything! You shouldn't have!"

"He waves his hands, almost pushing the box back toward Wen Wen."

hide cousin
show wenwen confused at vcenter_left
"But Wen Wen knows Li Ming likes chocolate. He's seen the empty wrappers on his cousin's WeChat moments."

show cousin angry at vcenter_right
show wenwen confused at vcenter_left
cousin "*continues refusing* Really, I can't take this. It's too much!"

hide cousin
show wenwen sad at at vcenter_left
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

jump final_lesson
# Correct Answer C - End

# Reflection before final lesson (for wrong answers)
label reflection:

show wenwen confused at truecenter
"He turns it over in his mind again and again until finally, the truth emerges."

show wenwen normal at truecenter
"By rejecting the first offer, you show humility and politeness. The gift is secondary. The relationship is primary."

"That's what he missed. That's what he now understands."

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

return
# Chocolate Gift Level - End
