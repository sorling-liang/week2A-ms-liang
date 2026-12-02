# AT THE END OF LESSON, COPY YOUR CODE FROM MINECRAFT HERE.
# THIS IS SO THAT YOU HAVE A RECORD OF YOUR CODE FROM MINECRAFT CODE BUILDER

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


def agentMoveLeft(steps):
    agent.move(LEFT, steps)
player.on_chat("moveleft", agentMoveLeft)



def solvePlayground():
    agent.move(FORWARD, 4)
    agent.turn(LEFT)
    agent.move(FORWARD, 4)   
player.on_chat("playground", solvePlayground)

#### day 2 starts here
def on_chat8(height):
    for i in range(height):
        agent.destroy(UP)
        agent.destroy(FORWARD)
        agent.collect_all()
        agent.move(UP, 1) # BACK not BACKWARD
    
    agent.move(DOWN, height)
    agent.collect_all()

player.on_chat("chop", on_chat8)

def on_chat9():
    for i in range(33):
        agent.place(FORWARD)
        agent.move(RIGHT, 1)

player.on_chat("build", on_chat9)


def on_chat10():
    for abc in range(5):
        for i in range(5):
            agent.place(FORWARD)
            agent.move(UP, 1)
        
        agent.move(RIGHT, 1)
        agent.move(DOWN, 5)
player.on_chat("walls", on_chat10)

def on_chat11():
    gameplay.set_game_mode(SURVIVAL, mobs.target(ALL_PLAYERS))
    gameplay.set_game_mode(CREATIVE, mobs.target(LOCAL_PLAYER))
    gameplay.time_set(DayTime.MIDNIGHT)
    for i in range(8):
        mobs.spawn(SPIDER, pos(1, 5, 0))
        mobs.spawn(SKELETON, pos(0, 5, 1))
        mobs.spawn(ZOMBIE, pos(1, 5, 1))
player.on_chat("wave1", on_chat11)

def on_chat12():
    while agent.detect(AgentDetection.BLOCK, DOWN):
        agent.destroy(DOWN)
        agent.move(DOWN, 1)
player.on_chat("dig", on_chat12)