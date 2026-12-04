# Battleship stratedgy program

# Subprograms
def map_size():
  size = int(input('Map size: '))
  for _ in range(size**2):
    map.append(0)
    probability.append(0)
  return size

def check_row(ship_length):
  for j in range(size):
    for i in range(size-ship_length+1):
      count = 0
      for l in range(ship_length):
        if map[i+l+j*size] == 0:
          count += 1
      if count == ship_length:
        for m in range(ship_length):
          probability[i+m+j*size] += 1

def check_column(ship_length):
  for n in range(size):
    for o in range(size-ship_length+1):
      count = 0
      for p in range(ship_length):
        if map[o*size+p*size+n] == 0:
          count += 1
      if count == ship_length:
        for q in range(ship_length):
          probability[o*size+q*size+n] += 1

def probability_map(ship_lengths):
  for r in ship_lengths:
    check_column(r)
    check_row(r)

def airsrtike():
  area = input('Coords: ')
  if area == '-1':
    return True
  else:
    column = ord(area[0].lower())-97
    map[column+(int(area[1])-1)*size] = 1

# Main program
map = []
probability = []
size = map_size()
ship_lengths = [int(s) for s in input('Types: ').split()]
while 0 in map:
  probability_map(ship_lengths)
  for k in range(0, size**2, size):
    for h in range(size):
      print(f"{probability[h+k]:02d}", end='  ')
    print('\n')
  t = airsrtike()
  if t:
    break
  probability = []
  for _ in range(size**2):
    probability.append(0)