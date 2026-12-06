
import pygame
# settings 
TILE = 64 
COLS = 16
ROWS = 12

GRASS = 0 
ROAD = 1 


COLOURS = {GRASS: (78, 125, 12), 
           ROAD: (138, 138, 138),
           } #dictionary - key is the tile type and value is the colour of that tile type


grid = []
for row in range(ROWS):
     row_tiles = []
     for col in range(COLS):
          row_tiles.append(GRASS) #fills the row with grass tiles
     grid.append(row_tiles) #adds the row to the grid


for col in range(0,14):
    grid[2][col] = ROAD #changes the tile type of the tile at (row, col) to ROAD
    grid[3][col] = ROAD  

for col in range(12,14):
    grid[4][col] = ROAD  
    grid[5][col] = ROAD
    grid[6][col] = ROAD

for col in range(2,14):
    grid[5][col] = ROAD
    grid[6][col] = ROAD

for col in range(2,4):
    grid[7][col] = ROAD  
    grid[8][col] = ROAD
    grid[9][col] = ROAD

for col in range(2,16):
    grid[8][col] = ROAD
    grid[9][col] = ROAD

#turning points of the enemy path, as (col, row), in order from start to end

corners = [(0, 2.5), (12.5, 2.5), (12.5, 5.5), (2.5, 5.5), (2.5, 8.5), (15, 8.5)] #the last corner is off the grid - this is where the enemies will leave the screen

def grid_to_pixel (col, row):
    '''
    Retuns the pixel position of the center of the tile at (col, row)
    
    Tile = 64 
    >>> grid_to_pixel(0,0) 
    (32, 32)
    >>> grid_to_pixel(1,0) 
    (96, 32)

    '''
    x = col * TILE + TILE // 2 
    y = row * TILE + TILE // 2
    return (x, y) #returns the pixel position of the center of the tile at (col, row)

waypoints = []
for corner in corners: 
    col, row = corner
    waypoints.append(grid_to_pixel(col, row)) #adds the pixel position of the center of the tile at (col, row) to the waypoints list

#decorations: (name of image, deco_col, deco_row) 
decorations = [("slc", 3, 0.5),("tree", 5.5, 0.5), ("tree", 7.5, 0.25),("piano", 3, 4), ("tree", 11, 0.5),("tree", 14.5, 2),("tree", 14.5, 5.5), ("dc", 13.5, 0.25), ("dp", 0.25, 5.5), ("pond", 0.5, 10.5),("tree", 1.5, 10.5),("tree", 0.5, 8.5),("tree", 11, 10.5),("tree", 12, 10.25), ("rch", 14, 10)] 

def draw_map(screen): 
     '''
     Draws the map onto screen, colouring each tile by its type in the grid
     '''
     for row in range(ROWS):
            for col in range(COLS):
                tile_type = grid[row][col] #gets the tile type from the grid
                colour = COLOURS[tile_type] #gets the colour for that tile type from the COLOURS dictionary
                pygame.draw.rect(screen, colour, (col * TILE, row * TILE, TILE, TILE)) #draws a rectangle on the screen at the position (col * TILE, row * TILE) with width and height of TILE, filled with the specified colour
     for name, deco_col, deco_row in decorations: 
        screen.blit(IMAGES[name], (deco_col * TILE, deco_row * TILE)) #draws the image on the screen at the position (col * TILE, row * TILE)    


pygame.init()
screen = pygame.display.set_mode((TILE * COLS, TILE * ROWS)) #our base - creates the window that our game will be displayed in
clock = pygame.time.Clock() #this helps us manage how fast the screen updates - keeps the game at a steady speed

tree_image = pygame.image.load("pine_tree.png").convert_alpha() #loads the tree image and converts it to a format that Pygame can use
tree_image = pygame.transform.scale(tree_image, (80, 80)) #scales the tree image 
pond_image = pygame.image.load("pond.png").convert_alpha() #loads the pond image and converts it to a format that Pygame can use
rch_image = pygame.image.load("RCH.png").convert_alpha() #loads the image and converts it to a format that Pygame can use
rch_image = pygame.transform.scale(rch_image, (96, 96))
slc_image = pygame.image.load("SLC.png").convert_alpha() #loads the image and converts it to a format that Pygame can use
slc_image = pygame.transform.scale(slc_image, (86, 86)) 
dp_image = pygame.image.load("DP.png").convert_alpha() #loads the image and converts it to a format that Pygame can use
dp_image = pygame.transform.scale(dp_image, (96, 96))
dc_image = pygame.image.load("DC.png").convert_alpha() #loads the image and converts it to a format that Pygame can use
dc_image = pygame.transform.scale(dc_image, (100, 100))
piano_image = pygame.image.load("piano.png").convert_alpha() #loads the image and converts it to a format that Pygame can use
piano_image = pygame.transform.scale(piano_image, (60, 60))

IMAGES = {"tree": tree_image, 
          "pond": pond_image,
          "rch": rch_image,
          "slc": slc_image,
          "dp": dp_image,
          "dc": dc_image,
          "piano": piano_image
          } #dictionary - key is the name of the image and value is the image itself

running = True 
while running: #running is a switch for the game - the while loop keeps repeating everything indented under it for as long as running == True
    for event in pygame.event.get(): # Pygame adds it to a list of events gives us that list 
        if event.type == pygame.QUIT: # and the for loop looks at each event one at a time
            running = False #if the event is QUIT - X button - it flips running to flase and the while loop stops

    draw_map(screen)
    pygame.display.flip()
    clock.tick(60) # limits the frame rate to 60 FPS - wihtout this the computer would run the loop as fast as it can and waste power




pygame.quit()






