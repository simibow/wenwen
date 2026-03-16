# The script of the game goes in this file.

# Declare characters used by this game. The color argument colorizes the
# name of the character.

define wenwen = Character("WenWen", color="#7DB9D2")
define cousin = Character("Li Ming", color="#CCAFDB")


# The game starts here.

label start:

    # Show a background. This uses a placeholder by default, but you can
    # add a file (named either "bg room.png" or "bg room.jpg") to the
    # images directory to show it.

    scene bg room

    # This shows a character sprite. A placeholder is used, but you can
    # replace it by adding a file named "eileen happy.png" to the images
    # directory.

    show wenwen normal
"WenWen is a Chinese student who grew up abroad and speaks Chinese but has never lived in China. He’s visiting Shanghai for the first time to meet relatives and friends. "
scene bg shanghai
show wenwen happy
"WenWen visits his cousin Li Ming at his home in Shanghai." 
hide wenwen
scene bg chocolate
"He brings a nice box of chocolates."
show wenwen delighted
"Wen Wen" "Here cousin, I got these for you!"

scene bg shanghai
show wenwen delighted at left
show cousin normal at right
"When WenWen gives it to Li Ming, something strange happens."

"Li Ming" "No no, you don’t need to give me anything! You shouldn’t have!"

"But WenWen knows Li Ming likes chocolate."

"Li Ming" "*continues refusing*"

    # This ends the game.

return
