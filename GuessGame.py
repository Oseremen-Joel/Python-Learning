import classes, time, strings as text, random as rnd
Guessstats = classes.GuessStats
Modes = classes.Modes
playercont : dict = Guessstats.CreatePlayerTable("Players")
askplayers = ""
count = 0
while True:
    askplayers = text.dialouge("What is your username? (Enter a full stop to start the game) ",1000,True)
    if Guessstats.GetPlayer(playercont,askplayers):
        text.dialouge("That name is taken already",1000,False)
        continue
    if askplayers != ".":
        count += 1
        Guessstats.AddPlayers(playercont,count,askplayers,0,0)
    else:
        if Guessstats.GetNPlayers(playercont) == 0:
            text.dialouge("There aren't any players!",30,False)
        else:
            break

askplayers = text.dialouge("What should the highest number be?",1000,True)

realcont = Guessstats(dictionary=playercont,highestnum=-1,bestplayer="",numsfound=[])

while True:
    realcont.StartGame(dictionary=realcont.dictionary,
                   limit=askplayers,
                   highestnum=realcont.highestnum,
                   bestplayer=realcont.bestplayer,
                   numsfound=realcont.numsfound)
    time.sleep(2)

