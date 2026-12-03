define custom_font = "fonts/Lato-Regular.ttf"

transform half_size: 
    zoom 0.5 #adjust as required

transform quarter_size:
    zoom 0.25

transform sash_display:
    quarter_size
    xalign 0.85
    yalign 0.96

init python:
    style.say_dialogue.font = custom_font
    style.say_label.font = custom_font
    renpy.music.register_channel("bg_noise")

    def typewriter(event, interact=True, fileName="A3.ogg", **kwargs):
        if not interact:
            return

        if event == "show" or renpy.get_screen("choice"):
            renpy.music.play(fileName, channel="sound", loop=True)
        elif event == "slow_done" or event == "end":
            renpy.music.stop(channel="sound")
    # GUI usually goes on 'screens'
    config.layers = ['background', 'master', 'foreground', 'characters', 'transient', 'screens', 'sash_layer', 'overlay']

# sash namebox_xpos=1200
define sash = Character("Sash", callback=typewriter, who_ypos=-20, color="9E1E1E")
define tai = Character("Tai", callback=typewriter, cb_fileName="B2.ogg", who_ypos=-20, color="2E4A32")
define unknownTai = Character("???", callback=typewriter, cb_fileName="B2.ogg", who_ypos=-20, color="2E4A32")
define fan = Character("Fan", callback=typewriter, cb_fileName="B5.ogg", who_ypos=-20, color="383838")
define narrator = Character("", callback=typewriter, cb_fileName="B4.ogg", who_ypos=-20)

image phone = "sash_phone_cg.png"
image sash selfie = "sash selfie_cg.png"
image tai_recording = "tai phone_cg.png"
image tai_recording_look = "tai phone_looking_at_it_cg.png"
image tai_blocking_door = "tai blocking_door_cg.png"
image half_black = "#00000088"
image full_black = "#000000"
image vignette:
    "vignette.png"
    zoom 1.7

image sash doorknob = "sash door_cg.png"

# GAME START
label start:
    scene greenroom with Fade(0.1, 0.3, 0.6)
    show half_black
    show phone at center with dissolve
    show sash irritated onlayer sash_layer at sash_display

    play audio "Notification Ding.mp3" volume 0.5

    sash "Ugh. Another one of these?"
    sash "Screw this."
    sash "{i}Ugh.{w=0.05} I don't want to go.{/i}"
    show sash mad onlayer sash_layer at sash_display
    sash "Think of the money,{w=0.1} think of the money."
    hide sash mad onlayer sash_layer

    scene meet and greet with fade
    play bg_noise "Convention Crowd.mp3" volume 0.5 loop
    show table onlayer foreground with dissolve
    show npc 1 at half_size, center with dissolve:
        ypos 1.1
    show sash too_smilely onlayer sash_layer at sash_display with dissolve
    fan "I'm a huge fan!"
    sash "Thanks!"
    show npc 2 at half_size, center
    fan "I love your work!"
    sash "Aww,{w=0.2} that's so sweet of you to say!"
    show npc 3 at half_size, center
    fan "You're my favourite streamer!"
    sash "Oh!{w=0.1} Thank you!"
    hide npc 3
    
    show tai neutral onlayer master at center, half_size with dissolve:
        ypos 1.1

    show sash sussed_out onlayer sash_layer at sash_display
    unknownTai "Hey,{w=0.2} remember me?"
    $ renpy.music.set_volume(0.3,channel="bg_noise")
    play audio "heartbeat.ogg" volume 0.75

    show sash too_smilely onlayer sash_layer at sash_display
    sash "Oh my gosh, of course!{w=0.5} Hey! How are you?"
    show tai neutral_closed_mouth
    unknownTai "Good. Good.{w=0.5} Would've thought you forgot about me."
    show sash confused_smile onlayer sash_layer at sash_display
    sash "No,{w=0.2} I could never forget someone from...{w=1.0} um..."
    unknownTai "Shiltz High?{w=0.5} The gaming club?{w=0.5} {cps=20}...Tai?{/cps}"
    sash "Yes! Yeah, never.{w=0.3} Good to see you!"
    show tai sus
    tai "Anyway,{w=0.2} I work here now,{w=0.1} obviously.{w=0.3} Wanted to catch up after all this.{w=0.5} Maybe game a little."

    play audio "heartbeat.ogg" volume 0.75

    show sash confused_smile onlayer sash_layer at sash_display
    sash "Oh,{w=0.2} um...{w=0.5} I don't know...{w=0.5} I have a lot to do after this..."
    show tai neutral
    tai "Come on,{w=0.2} it's been forever."
    show tai neutral_closed_mouth
    tai "{cps=30}You {i}owe{/i} me.{/cps}"

    play audio "heartbeat.ogg" volume 0.75
    $ renpy.music.set_volume(0,channel="bg_noise")

    show sash sussed_out onlayer sash_layer at sash_display
    sash "Okay,{w=0.2} okay,{w=0.2} sure.{w=0.5} Fine."
    show tai neutral
    $ renpy.music.set_volume(0.5,channel="bg_noise")
    show tai watch_looking_at_it
    tai "Meet me outside at five?"
    show tai watch
    show sash too_smilely onlayer sash_layer at sash_display
    sash "Sure!"
    show tai watch_talking
    tai "Good.{w=0.3} Cya!"
    hide tai watch_talking with dissolve
    show sash frown onlayer sash_layer at sash_display
    sash "{cps=20}...{/cps}"

    stop bg_noise fadeout 2.0
    hide sash frown onlayer sash_layer
    hide table onlayer foreground

    scene hallway with fade
    show sash frown onlayer sash_layer at sash_display
    play audio "footsteps.ogg" volume 0.2 fadeout 3.0
    sash "{cps=30}...{/cps}"

    narrator "*tap,{w=0.1} tap*"
    play audio "heartbeat.ogg" volume 0.75
    show sash extra onlayer sash_layer at sash_display
    sash "{cps=70}Tai?!{/cps}" with vpunch
    unknownTai "Hey!{w=0.5} You're Sash,{w=0.2} right?"
    show sash confused_smile onlayer sash_layer at sash_display
    sash "Oh, uh, yeah.{w=0.5} Yes, I am."
    fan "Can I get a picture?"

    hide sash confused_smile onlayer sash_layer
    show half_black
    show sash selfie with dissolve
    sash "Sure thing! Three, two, one..."
    play audio "Camera Click.mp3"
    fan "Thanks!{w=0.3} You rock!"
    sash "No problem. Make sure to catch my next stream!"
    fan "Will do! See you, Sash!"
    hide half_black
    show sash frown onlayer sash_layer at sash_display
    hide sash selfie with dissolve

    sash "{cps=30}...{/cps}"

    hide sash onlayer sash_layer

    play audio "Door Open.mp3"

    scene greenroom with fade
    show tai couch_cg at center
    show sash confused_smile onlayer sash_layer at sash_display

    sash "So,{w=0.2} um,{w=0.2} how have you been?"
    show tai couch_talking_cg
    tai "Okay.{w=0.5} Nothing compared to {i}you{/i},{w=0.2} though.{w=0.5} Seems like you got a pretty nice life."
    show tai couch_cg
    show sash confused_smile onlayer sash_layer at sash_display
    sash "Yeah...{w=0.5} Um,{w=0.2} can you believe all of this?"
    sash "To think it all started with a high school gaming club is crazy."
    show tai couch_talking_cg
    tai "{cps=20}{i}Our{/i}{/cps} high school gaming club."
    tai "I taught you SnailBlasterz...{w=0.5} That was your whole thing when you started streaming."
    show sash frown onlayer sash_layer at sash_display
    sash "That was a long time ago.{w=0.5} I think my career is beyond SnailBlasterz now."
    show tai couch_angry_cg
    tai "Come on,{w=0.2} you couldn't have done it without me."
    
    show sash mad_talking onlayer sash_layer at sash_display
    sash "It's not that difficult of a game,{w=0.2} I think I figured it out myself."
    show sash mad onlayer sash_layer at sash_display
    tai "{i}And{/i} I taught you how to stream,{w=0.2} didn't I?"
    show tai couch_angry_talking_cg
    play bg_noise ["<silence 0.5>", "heartbeat.ogg"] volume 0.5 loop
    tai "Admit it!{w=0.5} You couldn't have done this without me!"
    show sash sussed_out onlayer sash_layer at sash_display
    sash "What are you talking about?"
    tai "{cps=40}What am I talking about?{/cps}"
    tai "I'm talking about you using me to get famous and then leaving me behind!"
    show sash flabberghasted onlayer sash_layer at sash_display
    sash "What the hell?{w=0.5} That's not true at all!"
    show sash frown onlayer sash_layer at sash_display
    sash "Um,{w=0.2} I think you should leave."

    hide tai couch_angry_talking_cg
    show half_black
    show sash sussed_out onlayer sash_layer at sash_display
    show tai_recording with dissolve
    tai "I'll leave when you admit Tai Nagawa made you famous."

    show sash mad onlayer sash_layer at sash_display
    sash "You—"

    show sash extra onlayer sash_layer at sash_display
    sash "{cps=20}Wait...{/cps}{w=0.2} What is that?"
    show sash flabberghasted onlayer sash_layer at sash_display
    hide tai_recording
    show tai_recording_look
    sash "That sticker on your phone...{w=0.5} You're one of my trolls?"

    hide tai_recording_look
    show tai_recording
    # Branching path split
    menu:
        tai "I'd be surprised if I wasn't most of them.{w=0.5} Now,{w=0.2} {cps=15}{i}say it{/i}.{/cps}"
        "Don't give in":
            jump resist_one

        "Give in":
            jump ending

label resist_one:
    show sash mad_talking onlayer sash_layer at sash_display
    sash "Tai,{w=0.1} what is this?{w=0.3} You can't be serious."
    show sash mad onlayer sash_layer at sash_display
    sash "We're supposed to grow up from high school, you know."
    tai "I did grow up.{w=0.3} You're the childish one here."
    tai "Poor little Sash,{w=0.2} throwing a tantrum when she doesn't get her way."
    show sash irritated onlayer sash_layer at sash_display
    sash "You're the one harassing me online with multiple alt accounts!"
    menu:
        tai "Say it."
        "Don't give in":
            jump resist_two
        "Give in":
            jump ending
    return

label resist_two:
    play bg_noise ["<silence 0.3>", "heartbeat.ogg"] volume 0.6 loop
    show sash mad_talking onlayer sash_layer at sash_display
    sash "What do you get out of this?{w=0.3} Some twisted sense of self-satisfaction?"
    sash "Does this make you happy or something?"
    tai "More than you could ever imagine."
    show sash flabberghasted onlayer sash_layer at sash_display
    sash "{cps=15}What...?{/cps}"
    tai "I just need you to say one thing for me."
    tai "That shouldn't be too hard for you,{w=0.2} right?"
    menu:
        "Don't give in":
            jump resist_three
        "Give in":
            jump ending

label resist_three:
    play bg_noise "heartbeat.ogg" volume 0.6 loop
    show sash frown onlayer sash_layer at sash_display
    sash "Are you obsessed with me or something?"
    tai "You wish."
    show sash mad onlayer sash_layer at sash_display
    sash "Whatever,{w=0.1} I'm not listening to this."

    hide tai_recording
    show sash doorknob with dissolve
    show sash sussed_out onlayer sash_layer at sash_display
    play audio "doorknob.ogg" volume 0.75
    sash "W-Wait,{w=0.2} the door's locked?!" with hpunch
    $ renpy.music.set_volume(1,channel="bg_noise")
    tai "{cps=20}Leaving so soon?{/cps}"
    show sash mad_talking onlayer sash_layer at sash_display
    sash "Tai,{w=0.1} don't be stupid.{w=0.3} Let me leave."
    sash "Let's both walk away,{w=0.2} and I'll pretend this never happened."

    play audio "door block.ogg"
    play bg_noise "heartbeat.ogg" volume 0.75 loop
    show tai_blocking_door with hpunch
    show vignette
    show sash extra onlayer sash_layer at sash_display

    tai "{i}Bullshit!{/i}{w=0.3}"
    tai "If I let you leave now,{w=0.2} we'll never meet again,{w=0.1} will we?!"

    show sash flabberghasted onlayer sash_layer at sash_display
    tai "{size=*2}SAY IT!{/size}"
    menu:
        "Give in.":
            jump ending
        "Give in.":
            jump ending
        "Give in.":
            jump ending

label ending:
    stop bg_noise
    scene greenroom
    show sash mad_talking onlayer sash_layer at sash_display
    hide tai_blocking_door
    show tai_recording
    sash "Fine!{w=0.5} Whatever!{w=0.5} Tai Nagawa made me famous."
    tai "Say I taught you how to play."
    show sash frown onlayer sash_layer at sash_display
    sash "Tai,{w=0.2} come on...{w=0.5} You know that's not entirely true."
    tai "It's {i}my{/i} turn now.{w=0.5} Say it."
    show sash mad_talking onlayer sash_layer at sash_display
    sash "Tai Nagawa taught me how to play.{w=0.5} He made me famous."

    hide vignette
    hide tai_recording with dissolve
    show sash mad onlayer sash_layer at sash_display
    show tai sus at center, half_size with dissolve:
        ypos 1.1

    tai "See?{w=0.5} That wasn't so hard now,{w=0.2} was it?"
    show tai neutral
    tai "It was good to see you again.{w=0.5} Later!"

    play audio "Door Slam.mp3" volume 0.3
    show bg blackscreen with dissolve
    hide tai neutral with dissolve
    show sash frown onlayer sash_layer at sash_display
    sash "{cps=20}...{/cps}"
    hide sash frown onlayer sash_layer with dissolve

    # THE TEXT IS BLACKKKKKKKKKKKKK
    centered "{cps=0}{color=#FFFFFF}Written by T.R. & M.M.\nDirected by Rizoku_\nProgramming by Rizoku_ & TheBest_Shinobi{/color}{/cps}" with Fade(0.5, 1.0, 0.5)
    centered "{cps=0}{color=#FFFFFF}Character Designs by TheBest_Shinobi\nIllustrations by capycinno and TheBest_Shinobi\nBackgrounds and Colouring by jumpyboke, TheBest_Shinobi, and capycinno{/color}{/cps}" with Fade(0.5, 1.0, 0.5)
    centered "{cps=0}{color=#FFFFFF}Sound Effects from Pro Sound Library{/color}{/cps}" with Fade(0.5, 3.0, 0.5)
    show bg blackscreen with dissolve
    return