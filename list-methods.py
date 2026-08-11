heroes = ['Iron Man', 'Thor', 'Hulk', 'Superman', 'Spider-Man']
h2 = ['Dr. Strange', 'Cpt.America', 'Black Panther', 'Ant Man']

heroes.insert(0, h2[0])
print(heroes)  # Output: ['Dr. Strange', 'Iron Man', 'Thor', 'Hulk', 'Superman', 'Spider-Man']
heroes.remove('Superman')
heroes.append('Ant Man')
print(heroes)
heroes.sort()
print(heroes)
heroes.reverse()
print(heroes)
newheroes = heroes
newheroes[0] = 'Wonder Woman'
print(heroes) 
copyheroes = [] + heroes
print(copyheroes)
copyheroes[0] = 'Hanuman'
print(heroes)
print(copyheroes)
