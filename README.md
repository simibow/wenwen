# WenWen: an interactive visual story game



## Context

Young people from multicultural backgrounds often find it difficult to connect with their cultural heritage. Many second-generation individuals grow up between two cultures and may feel disconnected from their family’s traditions.

At the same time, many beverage brands focus mainly on visual appeal or social media marketing, without offering meaningful or engaging experiences.

This project explores a different approach. WenWen explores how interaction, storytelling and cultural connection can be combined in a beverage brand.

The concept combines physical product design (the drink) and digital storytelling (interactive RenPy game). This is the Proof of concept for the storytelling game.

## Goal

The goal of this proof of concept is to:
- Create an interactive storytelling experience centered around Chinese cultural norms
- Use player choice and consequences to teach cultural understanding
- Connect the experience to the product (drink) through product codes
- Explore how storytelling can strengthen cultural identity and curiosity

## Project status
This project is a 3-week proof of concept.
- Core gameplay and systems are implemented
- Visuals are partially complete
- Character visuals are generated using Google Gemini due to time constraints

## Installation

- [ ] Download the [latest version](https://www.renpy.org/latest.html) of RenPy.
- [ ] Make a local copy of the repository by using the following command:

```
cd your_preferred_project_directory
git clone https://git.fhict.nl/I522259/wenwen.git
- [ ] Open RenPy launcher and locate the project folder
```

## Features
- [ ] Interactive story choices with multiple outcomes
- [ ] Multiple stories
- [ ] Cultural learning through narrative
- [ ] Unlockable story levels via product (drink) codes
- [ ] Reflection moments to reinforce cultural understanding

## User stories

- [ 1 ] As a user, I want to keep track of which stories I have unlocked so that I can track my progress and the cultural lessons I have learned. 
- [ 2 ] As a user, I want to keep track of which stories I have unlocked so that I can track my progress and the cultural lessons I have learned.
- [ 3 ] As a user, I want to make choices during Wen Wen’s story so that my decisions influence the outcome and I can explore different cultural outcomes. 
- [ 4 ] As a user, I want to unlock cultural explanations after story events so that I understand the cultural concept behind the interaction.
- [ 5 ] As a user, I want to see all the available Wen Wen stories so that I know which cultural topics I can explore next.
- [ 6 ] As a user, I want to unlock new stories with my Wen Wen drink code, so that I can learn new cultural lessons.
Add a status of each user story: completed/pending. How is it completed?

- [ 1 ] As a user, I want to keep track of which stories I have unlocked so that I can track my progress and the cultural lessons I have learned.
**Status:** Completed
**How:** Uses persistent variables to store unlocked levels. The story levels menu dynamically updates when stories are unlocked ("🔒 locked" icon disappears).

- [ 2 ] As a user, I want to keep track of which stories I have unlocked so that I can track my progress and the cultural lessons I have learned.
**Status:** Partially implemented
**How:** Reflection scenes exist but there is no persistent tracking of learned concepts yet.

- [ 3 ] As a user, I want to make choices during Wen Wen’s story so that my decisions influence the outcome and I can explore different cultural outcomes.
**Status:** Completed
**How:** Branching dialogue is implemented using Ren’Py menu system. There are multiple endings per story.

- [ 4 ] As a user, I want to unlock cultural explanations after story events so that I understand the cultural concept behind the interaction.
**Status:** Completed
**How:** Reflection scenes after each level. Final lesson explains cultural concept (e.g. 面子)

- [ 5 ] As a user, I want to see all the available Wen Wen stories so that I know which cultural topics I can explore next.
**Status:** Completed
**How:** There is a central story selection menu, which shows all available stories.

- [ 6 ] As a user, I want to unlock new stories with my Wen Wen drink code, so that I can learn new cultural lessons.
Status: Completed
**Status:** Completed
**How:** With an input field screen and a code validation system. Upon entering a valid code, a new level is unlocked and the story automatically starts.

## Future improvements
- Custom UI design (buttons, animations, level grid)
- Hand-crafted character visuals
- Cultural knowledge tracking system
- More story levels