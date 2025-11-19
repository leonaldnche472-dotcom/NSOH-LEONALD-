#naming places i would love to visit
from operator import truediv

places=['Ethihad','Brazil','Canada','America','Japan']
print(places)

#naming places in alphabetical order
print(sorted(places))

#priinting the places again in non-alphabetical order
print(places)

#printing list in reverse alphabetical order without changing the list using sort
print(sorted(places, reverse=True))

#showing the list remains unchanged
print(places)

#using reverse to change the order of the list
places.reverse()
print(places)

#using reverse again to reverse the list to it original order
places.reverse()
print(places)

#using sort to change to arrange the list tin alphabetical order
places.sort()
print(places)

#using sort to change the list so it is sorted in reverse alphabetical order
places.sort(reverse=True)
print(places)