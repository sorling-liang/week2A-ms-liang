# AT THE END OF LESSON, COPY YOUR CODE FROM MINECRAFT HERE.
# THIS IS SO THAT YOU HAVE A RECORD OF YOUR CODE FROM MINECRAFT CODE BUILDER
################# Function Section #############################


def on_chat():
    agent.teleport_to_player()
player.on_chat("tp", on_chat)

def on_chat2():
    agent.turn(LEFT)
player.on_chat("tl", on_chat2)

# do a turn right command: RIGHT
def on_chat3():
    agent.turn(RIGHT)
player.on_chat("tr", on_chat3)

def on_chat4(steps):
    agent.move(FORWARD, steps)
player.on_chat("fwd", on_chat4)

def on_chat5(counter):
    agent.move(UP, counter)
player.on_chat("up", on_chat5)

def on_chat6(counter):
    agent.move(DOWN, counter)
player.on_chat("down", on_chat6)

def on_chat7(steps):
    agent.move(BACK, steps)
player.on_chat("back", on_chat7)

################## On Chat Commands Section #####################
