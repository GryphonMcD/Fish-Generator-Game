# def getRegionalFish(region):
#     regionalFish = []
#     i = 0
#     while(i < len(allFish)):
#         fishRegion = allFish[i].region
#         if (region.lower() == fishRegion):
#             regionalFish.append(allFish[i])
#         i += 1   
#     return regionalFish

# def checkDifficulty(roll, regionalFish):
#     i = 0
#     bool = False
#     while(bool == False):
#         if (roll >= regionalFish[i].difficulty):
#             bool = True
#         else:
#             i += 1
#     return bool
        
# def getCatchableFish(roll, regionalFish):
#     print("getting fish")
    
    
    
#     catchableFish = []
#     i = 0
#     while(i < len(regionalFish)):
#         possibleFish = regionalFish[i].name
#         if (roll >= regionalFish[i].difficulty):
#             catchableFish.append(regionalFish[i])          
#         i += 1
#     return catchableFish
# def createEntities(health):
#     entities.append(newEntity(health))

# class newEntity:
#     def __init__(self, health):
#         self.health = health

# entities=["dragon"]
# user_entity=input()

# if(user_entity in entities):
#     print("Yipppppppy")
# else:
#     createEntities(input("gimme healthj: "))


