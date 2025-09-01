# The script of the game goes in this file.
# define bg_music = "audio/sunny-day.mp3" 
# Optionally define looping for the audio
$ config.bg_music_loop = True

define config.screen_width = 1920
define config.screen_height = 1080

image bg park = im.Scale("bg park.jpg", 1920, 1080)
image bg paper = im.Scale("bg paper.jpg", 1920, 1080)

# Declare characters used by this game. The color argument colorizes the name.
define t = Character("Theo", color="#3498db")
define h = Character("Heather", color="#e74c3c")
define mc = Character("You", color="#2ecc71")
define cl = Character("Club Lead", color="#f1c40f")

# Initialize the points variables
default theo_points = 0
default heather_points = 0

# The game starts here.
label start:

    play sound "audio/sunny-day.mp3" loop volume 0.1

    scene bg park with dissolve

    "It’s a hot summer day. You are meeting with the rest of the poetry club for your weekly workshop." 
    "You don’t even care about poetry, why are you wasting your Saturday afternoon for this again?"

    show theo smile at left with dissolve
    t "Hey, I was just {b}{u}th{/b}{/u}inking of calling you!"
    t "Oh, are you {b}{u}th{/b}{/u}irsty? My {b}{u}th{/b}{/u}ermos has some cool water."

    "Sigh. There stands reason number one."

    mc "Our regular bus was canceled and…"

    "You begin to relay the grueling ordeal that the commute was, just when another presence makes themselves known."

    show heather smile at right with dissolve
    h "Hi hi! Sorry I’m late! Fa{b}{u}th{/b}{/u}er insisted we walked."
    show heather smirk at right with dissolve
    h "{i}“{b}{u}Th{/b}{/u}e wea{b}{u}th{/b}{/u}er is so lovely today, you should get out of {b}{u}th{/b}{/u}e house more—”{/i}"
    
    "Enter reason number two. You wouldn't be here if you didn't get to see them both." 
    "You feel no shame in admitting this, but you feel like you probably should."
    show heather sleepy at right with dissolve
    h "Oh...."
    h "Didn’t notice you wi{b}{u}th{/b}{/u}out your lea{b}{u}th{/b}{/u}er jacket {b}{u}th{/b}{/u}ere, {b}{u}Th{/b}{/u}eo."

    show theo smirk at left with dissolve
    t "{b}{u}Th{/b}{/u}anks for noticing, Hea{b}{u}th{/b}{/u}er."

    show heather annoyed at right with dissolve
    h "{b}{u}Th{/b}{/u}at’s not how you say my name, and you know it…"

    show theo annoyed at left with dissolve
    t "You started it!"

    "Yes. Despite all of your eye-rolling about romcom love triangles, you found yourself in a particularly strange rival situation."

    show heather angry at right with dissolve
    h "Why do I bo{b}{u}th{/b}{/u}er wi{b}{u}th{/b}{/u} someone who pronounces “au{b}{u}th{/b}{/u}or” wrong? Hea{b}{u}th{/b}{/u}en…"
    
    show theo angry at left with dissolve
    t "Says a fai{b}{u}th{/b}{/u}less anglophile. Just say au{b}{u}th{/b}{/u}or, we’re in Nor{b}{u}th{/b}{/u} America."

    "Growing up on Wattpad, you thought you had seen it all." 
    "But you didn’t expect to be caught between two extremely cute potential dates..."
    "...who disagreed on which was the superior “th” sound."

    mc "Guys, come on, cut it! We seem to be starting."
    menu:
        "There's no point in fighting about {b}{u}th{/u}{/b}is.":
            $ heather_points += 1
            jump theofumble

        "Fighting will not change the tru{b}{u}th{/u}{/b}.":
            $ theo_points += 1
            jump prepoem

label theofumble:
    show theo smirk at left with dissolve
    t "I’m good. Your friend, {b}{u}th{/b}{/u}ough, needs to get back to ear{b}{u}th{/b}{/u}."
    show theo surprised at left with dissolve
    show heather surprised at right with dissolve
    t "..."
    show heather smile at right with dissolve
    h "{b}{u}Th{/b}{/u}ough? Did I just hear you right?"

    show theo surprised at left with dissolve
    t "…."

    show heather happy at right with dissolve
    h "{b}{u}Th{/b}{/u}ough! {b}{u}th{/b}{/u}ey said wi{b}{u}th{/b}{/u} {b}{u}th{/b}{/u}eir full chest!"

    show theo flustered at left with dissolve
    t "{b}{u}Th{/b}{/u}at’s enough!!!!!!!!"

    show heather happy at right with dissolve
    h "YOU DID IT AGAIN HAHAHA"

    mc "Guys!!! Shhh."

label prepoem:

    "I thought it was a bit that would wear out when they first started."
    "Theo had a slip of tongue and pronounced Heather’s name wrong and Heather gave them a lot of shit for it, so much that Theo vowed to never utter that “th” sound again."

    "Of course, they let off when they’re not around each other. But it’s been a month and they’re still as committed. And I don’t think my presence makes it any better…"

    hide theo with dissolve
    hide heather with dissolve
    cl "Hello everyone! Let’s do an improv poetry session today."
    cl "You! Why don’t you go first? Feel free to note down some words for inspiration before you start!"

    mc "What? Me? I need a second…."

    show theo smile at left with dissolve
    t "Take a deep brea{b}{u}th{/b}{/u}!"

    show heather smile at right with dissolve
    h "Just like {b}{u}th{/b}{/u}at! Brea{b}{u}th{/b}{/u}e in, brea{b}{u}th{/b}{/u}e out. You got {b}{u}th{/b}{/u}is!"

"Okay, here goes..."

scene bg paper with dissolve

label poem_choice1:
    menu:
        "thorough":
            $ theo_points += 1
            jump poem_choice2

        "though":
            $ heather_points += 1
            jump poem_choice2

        "through":
            $ theo_points += 1
            jump poem_choice2

label poem_choice2:
    menu:
        "clothes":
            $ heather_points += 1
            jump poem_choice3

        "cloth":
            $ theo_points += 1
            jump poem_choice3

label poem_choice3:
    menu:
        "either":
            $ heather_points += 1
            jump poem_choice4

        "ether":
            $ theo_points += 1
            jump poem_choice4

        "wither":
            $ heather_points += 1
            jump poem_choice4

        "ethereal":
            $ theo_points += 1
            jump poem_choice4

label poem_choice4:
    menu:
        "loathe":
            $ heather_points += 1
            jump poem_choice5

        "oath":
            $ theo_points += 1
            jump poem_choice5

        "clothe":
            $ heather_points += 1
            jump poem_choice5

label poem_choice5:
    menu:
        "breath":
            $ theo_points += 1
            jump result

        "breathe":
            $ heather_points += 1
            jump result
            
label result:
    scene bg park with dissolve
    if theo_points > heather_points:
        jump theo_win
    else:
        jump heather_win

label theo_win:
    show heather normal at right with dissolve
    h "Not your smoothest work, honestly."
    show theo happy at left with dissolve
    t "Rubbish. I found it breathtaking! You’ve got a knack for it, seriously!"
    jump continue

label heather_win:
    show heather happy at right with dissolve
    h "That was so moving! You have the most soothing voice I know."
    show theo normal at left with dissolve
    t "I personally thought it could use some more edge."
    jump continue

label continue:
    hide theo with dissolve
    hide heather with dissolve
    cl "Great job! Who's next?"

    "You feel relieved as the attention shifts away from you, but the tension between Theo and Heather is palpable."

    "You sigh inwardly, knowing this love triangle isn’t going to resolve itself anytime soon."

    "To be continued..."

return
