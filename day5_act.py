# Zheer Shimeirani 
# day5_act.py

# list w/ group member names and GitHub usernames:
groupMembers = [
    ['Zheer' , 'z-shim'],
    ['Jamal' , 'jmaltech'],
    ['Adam' , 'adamr-code'],
    ['Perwer' , 'perwer-s']
]

print("Group Members for Final Project w/ GitHub usernames:") # print statement
for member in groupMembers: # for loop to read/print names in list
    print(f'Name: {member[0]} | GitHub: {member[1]}') # [0] to read name, [1] to read username