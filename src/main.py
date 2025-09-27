# Author: Gryphon McDaniel
# Date: 1/3/25
       
print("Welcome to Gryphon's fishing mini-game!")
print("This program allows an input of location and fishing roll (after modifiers)")
print("")

ascci_fish = """ 
|\   \\\\__     o
| \_/    o \    o 
> _   (( <_  oo  
| / \__+___/      
|/     |/ 
"""
import os
import random
import math
import pandas as pd
#import tkinter as tk

class Fish():
    
    def __init__(self, fish, region, DC):
        self.fish = fish
        self.region = region
        self.DC = DC
        self.point_cost = int(DC * 2)
    
    def getFish(self):
        return self.fish
    
    def getRegion(self):
        return self.region
    
    def getDC(self):
        return self.DC
    
    def getPointCost(self):
        return int(self.point_cost)
    
        

allFish = [Fish("Tuna", "ocean", 16)]

# Read the CSV file into a DataFrame
df = pd.read_csv(r'C:\Users\gryph\Fish-Game\src\data\catchable_fish.csv')

# Iterate over each row in the DataFrame
for _, row in df.iterrows():
    fish = Fish(row['fish'], row['region'], row['DC'])
    allFish.append(fish)

regions = []

for _, row in df.iterrows():
    region = row['region']
    regions.append(region)

def checkRegion(inputRegion):
    if inputRegion in regions:
        return True
    else:
        return False


def getCatchableFish(roll, playerRegion):
    print("getting fish")
    catchableFish = []
    
    i = 0
    while(i < len(allFish)):
        if (roll >= allFish[i].getDC() and playerRegion == allFish[i].region):
            catchableFish.append(allFish[i])
        i += 1
    
    i = 0
    # while(i < len(catchableFish)):
    #     print(catchableFish[i].fish)
    #     i += 1
        
    return catchableFish

def catchFish(roll, timeSpent, catchableFish):
    
    fish_budget = roll * math.ceil(timeSpent* 0.5)
    fish_list = []
    
    if (len(catchableFish) == 0):
        os.system('cls' if os.name == 'nt' else 'clear')
        print("You caught nothing.")
        main()
    
    
    #Generates random fish and adds it to the selection of caught fish
    enough_points = True
    while(enough_points):
        randomInList = random.randint(0, len(catchableFish) - 1)
        caughtFish = catchableFish[randomInList]
        fish_budget = fish_budget - caughtFish.getPointCost()
        fish_list.append(caughtFish)
        
        #Exits the loop if the point total of the budget has gotten lower than the lowest cost fish
        lowest_point_cost = 6
        if((fish_budget - (lowest_point_cost)) < 0):
            enough_points = False
       
    #Counts the fish in the fish_list and makes a dictionary out them
    my_dict =  {i.getFish():fish_list.count(i) for i in fish_list}
    
    print("")
    print(ascci_fish)
    print("")
    print("You caught: ")
    print(my_dict)


def main():
    #Region
    region = input("Where are the players fucking around? ")    
    bool = checkRegion(region)
    if (bool == False):
        os.system('cls' if os.name == 'nt' else 'clear')
        print("Not a region. Start over")
        main()
        
    #Time Spent
    time_spent = int(input("How long are they fishing (rounded to the hour)? "))
    
    #Roll
    roll = int(input("What did they roll? "))
    
    catchableFish = getCatchableFish(roll, region)
    print(catchableFish)
    catchFish(roll, time_spent, catchableFish)
    
    #Play again?
    reset = input("Play again (Y or N)?  ")
    if (reset.lower() == "y" or reset.lower() == "yes"):
        os.system('cls' if os.name == 'nt' else 'clear')
        main()
    else:
        exit()

main()

#TODO: Create a fishing equipment system (nets, spears, traps, etc.)
    #nets give more fish, but make the DC higher ---> Multiplier on score for high DC
    #spears give less fish, but reduce the DC????
    #traps increase DC, but catch the same number of fish