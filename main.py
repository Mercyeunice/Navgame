print("Welcome to the game!")
name= input("What is your name? ")
age= input("How old are you? ")

health= 10


if age >= "18":
    print("You are old enough to play")
    want_to_play= input("Do you want to play ? ")
    if want_to_play =="yes" or "Yes" or "YES" or "Y" or "yES":
        print("Let's play", name,"!" )
        left_or_right= input("First Choice...Left or Right (left or right)? ")
        if left_or_right == "left":
            ans = input("Nice, you follow the path and reach a lake..Do you swim across or go around (across/around)? ")
            if ans == "across":
                print("You managed to get across , but were bit by a fish and lost 5 health" )
                print("Your health is ",health-5,"now")
                ans = input("You notice a house and a river. Which do you go to? (river/house)? ")
                if ans == "house":
                    print("You go to the house and are greeted by the Owner...He doesn't like. You lose 5 health.")
                    print("Your health is ", health - 10, "now")
                    if (health- 10) <= 0:
                        print("You now have 0 health and you lost the game.C yaa...")
                    else:
                        print("You survived.You win!.")
                if ans == "river":
                    print("You fell in the river and lost.C yaa...")
            elif ans == "around":
                print("You went around and reached the other side of the lake." )



            else:
                print("You fell down and lost...")
        else:
            print("You fell down and lost. Cyaaa....")



