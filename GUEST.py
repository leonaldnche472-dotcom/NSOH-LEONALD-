#naming the guest invited and sending them the invitation message
guests =['Noel','Abigail','Daniel','Klein']
for guest in guests:
    print("hi there",guest,"please come over i am inviting you for dinner")

#naming the guest who could not make it
print(guests[0],"had something urgent and could not make it")

#naming peaces replacing peace with someone else
guests[0]='Leonald'
print(guests)

#informing the guest i found a bigger table
for guest in guests:
    print("Hey",guest,"luckily i have found a bigger table")

#adding one new guest to the begging of the list
guests.insert(0,'Blessing')
print(guests)

#adding one new guest to the middle of the list
guests.insert(2,'Faith')
print(guests)

#adding one new guest at the end of the list
guests.append('Treacy')
print(guests)

#printing message for everyone in the new list
for guest in guests:
    print("Hey",guest,"please come over for dinner")