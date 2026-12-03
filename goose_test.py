# By Krupa Dave
import pygame

# pygame setup
pygame.init()                                            # "turning on" the various pygame modules
font = pygame.font.SysFont(None, 36)                     # adds font variable to add user instructions later on
# essentially, this is saying, 
# "Find a font installed on my computer (SysFont) with the style (None), referring to the default font, and in size 36."

idle_goose_images = [pygame.image.load("idlegooseanimation1.png"), pygame.image.load("idlegooseanimation2.png")]  
# load idle goose images onto window; this happens before the loop so that the images do not load 60 times a second
# which would be very inefficient and slow down the game
idle_goose_images[0] = pygame.transform.scale(idle_goose_images[0], (100, 100))
idle_goose_images[1] = pygame.transform.scale(idle_goose_images[1], (100, 100))
# this line scales the images to a size of 100x100 pixels, instead of 16x16

attack_goose_images = [pygame.image.load("attackgooseanimation1.png"), pygame.image.load("attackgooseanimation2.png")]
# the images are loaded in a list so that each image within the animation can be referred to with indexing (as shown below)
attack_goose_images[0] = pygame.transform.scale(attack_goose_images[0], (100, 100))
attack_goose_images[1] = pygame.transform.scale(attack_goose_images[1], (100, 100))
# these lines do the same as above, but for the attack goose animation

poop_image = pygame.image.load("geesepoop.png")
poop_image = pygame.transform.scale(poop_image, (24, 24))
# these lines do the same as above, but for the poop image that will be moving to attack

screen = pygame.display.set_mode((1280, 720))           # creating a default window of size 1280x720 pixels
clock = pygame.time.Clock()                             # controls how fast the screen updates (the frame rate is below)


idle_frames = [idle_goose_images[0], idle_goose_images[1]]   
#this shows a list of the different images used in the idle animation
attack_frames = [attack_goose_images[0], attack_goose_images[1]]   
#this shows a list of the different images used in the attack animation

attacking = False                                       # this shows that the goose is not attacking at the start of the game
attack_start_time = 0                                   # this shows that the attack has not started yet

poops = []                                              # this is an empty list that will store the poop projectiles that are spawned when the goose attacks,
                                                        # so that multiple poops can be viewed simultaneously with different coordinates
poop_active = False                                     # this is giving the poop its own state of acitivity, so that it's projectile is independent of the goose's state
# (the goose can alternate between attack and idle mode while the poop is still in projectile)

enemy_x = 1000                                          # we need to define the coordinate variables first, knowing that the x-coordinates will change
enemy_y = 300                                           # as the enemy moves along its path
enemy = (enemy_x, enemy_y)                              # this line creates a set of coordinates for where the enemy square should start

attack_cooldown = 1250                                  # this variable is used below to check for whether the required cooldown time has passed

placement_mode = False                                  # this defines the orginal variable for tower placement, whether or not the user can add more geese to the map

towers = []                                             # this is an empty list that will store goose tower coordinates when the user places them
                                                        # each tower will have its own information stored (lists within lists) so that they can attack independently

running = True                                          # this shows that after the game is set up, it is running

while running:                                          # this is a loop that continues until the variable running is set to False
                                                        # it is the main code for the game
    # fill the screen with a color to wipe away anything from last frame
    screen.fill("green")                                # this is default setup for a new game

    current_time = pygame.time.get_ticks()              # the system is continuously recording the time since the game started, which is helpful 
                                                        # in how to initiate different stages of the game (attack, idle, enemy moving, etc...)

    enemy_active = len(towers) == 5                     # the enemy must only show up after all the towers have been placed
                                                        # this must be established early on in the code so that the towers are not attacking as soon as they are placed
    
    enemy_rect = pygame.Rect(enemy_x, enemy_y, 50, 50)  # this line is creating an invisible "tracking rectangle" around the enemy
    # this line must be within the game loop so that the tracking rectangle moves with the real enemy
    
    goose_icon = pygame.transform. scale(idle_goose_images[0], (50,50))
    screen.blit(goose_icon, (20, 20))
    # the lines above create a goose icon at the top of the window so that the user can click on it to add goose towers on the map
    # the function "blit" takes the memory of where the image is stored and puts it on the screen at the coordinates (20, 20)
    goose_icon_rect = pygame.Rect(20, 20, 50, 50)
    # this line draws a 50 x 50 rectangle from the coordinates (20,20)
    # this is used to detect clicks when the user wants to add a tower
    # note that "Rect" adds an "invisible rectangle" whereas "rect" adds a visible one
    
    target_x = enemy_x                              # these two lines constantly update the coordinates of the enemy as it is spawned 
    target_y = enemy_y                              # and updates the poop targets

    
    idle_frame = (current_time // 550) % 2
    # floor division by 550 will always return integer (odd or even) values
    # modulo by 2 returns remainder, either 0 or 1, which is used to select current idle animation frame
    # this animation runs as soon as a tower is placed, so it is not placed under any condition like the attack animation is

    for poop in poops:                                    # this code is a loop that will update the position of each poop that is spawned
        dx = target_x - poop[0]                           # these two lines are constantly recording the vertical and horizontal distance from the enemy in the loop
        dy = target_y - poop[1]                           # note that the target varables have not changed since the position of the enemy when 
                                                          # the enemy first spawned
        speed = 7                                         # we can choose a speed for the poop and allow that to determine how much in the x and y drection we
                                                          # want the poop to travel
        distance = (dx**2 + dy**2)**(0.5)                 # computing the closest distance between the poop and the target position
                                                          # so that it moves in a single straight line
        if distance < 5:
            poops.remove(poop)
            # the two lines of code are added above because the poop would start glitching when distance came too close to 0
            # this would mean that in the next frame, it would be on the other side of the target, creating a negative distance
            # because the code is trying to fix this by continuously going back to the previous frame and rerunning the code, it simply oscillates around the target
            # the code above simply removes the poop when the distance becomes too small for the poop to continue at that velocity and hit the enemy
        velocity_x = speed * (dx / distance)              # defining velocity in this case means computing how much of the desired speed is "devoted" to each direction
        velocity_y = speed * (dy / distance)              # or how much the poop has to move in the x and y direction per frame to reach the target position
        poop[0] += velocity_x                             # without needing to change direction in the middle of the process
        poop[1] += velocity_y

        screen.blit(poop_image, (poop[0], poop[1]))      # this line displays the poop image at the updated coordinates defined above
        if poop[0] > 1280:
            poops.remove(poop)                           # this line removes the poop from the list of poops after it leaves the screen
        # poop represents each set of coordinates in the growing list
        # poop[0] is the x-coordinate and poop[1] is the y-coordinate; essentially, "poops" is lists within a larger list
        poop_rect = pygame.Rect(poop[0], poop[1], 24, 24)
        # this line creates an invisible "tracking rectangle" around the poop
        if poop_rect.colliderect(enemy_rect):
            # tracking rectanges in general are used to see if two object collide using the "colliderect" built-in function
            poops.remove(poop)                          # instead of having "HIT!" be print for every time poop and enemy are touching.
                                                        # "remove" method removes that specific "poop" within the list "poops", so that the print only occurs once
    
    # poll for events
    # pygame.QUIT event means the user clicked X to close your window
    for event in pygame.event.get():                    # checks for events (like key presses, mouse clicks, etc)
        if event.type == pygame.QUIT:                   # if the event is of type QUIT (like clicking the X to close the window),
            running = False                             # running will be False, which will end game loop and close the window
            
        if event.type == pygame.MOUSEBUTTONDOWN:        # this line checks for whether the user has clicked a mouse button
            mouse_x, mouse_y = pygame.mouse.get_pos()   # as soon as the mouse button is clicked, the position is recorded

            if placement_mode and len(towers) < 5:      # the order of conditions is interesting here: if placement_mode is ALREADY active, place the goose
            # note that "and" is used to fulfill both conditions here, as we do not add more than 5 towers
                towers.append([mouse_x, mouse_y, 0, attacking, 0])
                # explaining the purpose for each entry for each tower that is added in the list:
                # mouse_x and mouse_y are added to record where the goose tower should go
                # the first 0 refers to the whether the cooldown for each tower has expired or not by tracking and recording the time of the last attack (see tower[2])
                # attacking enables the animation for each tower separately when it is turned on
                # the second zero th time since the attack animation started
                placement_mode = False                  # and turn off placement mode temporarily until the user clicks the goose icon again
            if goose_icon_rect.collidepoint(mouse_x, mouse_y):
                placement_mode = True
            # if the mouse click intersects with the invisible rectangle, turn on placement mode
            if len(towers) >= 5:                        # these lines automatically turn off placement mode if numbers of towers reaches 5
                placement_mode = False                  # so the user cannot add any more
    
    for tower in towers:                                # this for loop will add a new goose every time the list of towers is updated
        tower_x = tower[0]                              # the variables in the next 3 lines are assigned to keep track of which information is present
        tower_y = tower[1]                              # with each tower
        tower_last_attack = tower[2]                    # every_time a tower attacks, it will store the current time since the game started to use that
                                                        # for its own individual cooldown, instead of a global cooldown timer
        tower_cooldown_ready = (current_time - tower_last_attack) >= attack_cooldown
        # this line compares the current time to the time since the last attack
        # if attack_cooldown is greater than 1250 ms, the towers will attack independently
        distance_to_enemy = enemy_x - tower[0]          # because this is referring to EACH x-value in EACH tower, every tower does this calculation separately
        enemy_has_not_passed = distance_to_enemy > 0
        # as a general rule, when a tower needs to do its own calculation, it is placed in the for loop
        # this is why is not advisable to have a "tower_attacking = False" state at the top, because that would immediately apply to all towers
        tower_enemy_in_range = 0 <= distance_to_enemy < 800
        # this line calculates whether the tower is in range for each tower individually
        if enemy_active and tower_enemy_in_range and tower_cooldown_ready and enemy_has_not_passed:
            poops.append([tower_x + 80, tower_y + 40])
            tower[2] = current_time
            # before, I thought that this line had to added right after the for loop with the other variables
            # this wouldn't work because the current time would be recorded every frame, instead of only after a tower has actually attacked,
            # so the cooldown period would never expire
            tower[3] = True
            # tower[3] controls whether attacking state is on or off depending on conditions above
            # this is defining the 5th variable in the towers list, and is originally stored as 0 
            tower[4] = current_time                    # when the attack happens, the time gets updated as the animation start time

        if current_time - tower[4] > 600:              # 600 is total attack animation time
            tower[3] = False
        # this condition needs to be outside the previous attack loop so that the "tower[3]" result is not contradicted
        # this would mean that the attack animation would never go back to idle

        if tower[3]:   # if the conditions above are met, it means that the attack animation can be played
            tower_attack_frame = (current_time - tower[4]) // 300
            # this line shows which attack frame we want depending on how much time has passed since the attack
            # floor division of 300 is used since each attack is supposed to be 300 ms
            if tower_attack_frame >= len(attack_frames):
                tower_attack_frame = len(attack_frames) - 1
            # this condition is added because an index error occurs when the geese towers are placed too close to the left, tower_attack_frame exceeds 1
            screen.blit(attack_frames[tower_attack_frame], (tower[0], tower[1]))
            # the attack animation is based on which frame should be present, depending on how much time has passed since the attack started
        # or else it will go back to the idle animation
        else:
            screen.blit(idle_frames[idle_frame], (tower[0], tower[1]))
        # this code needs to placed outside of any event loop, so that it is always visible, even when no input action is happening
        # the two conditions above need to be placed outside of the attack condition so that the towers can actually be drawn without needing an attack
    
    if len(towers) == 5:                                # this condition shows that the enemy only starts moving once the maximum number of towers are placed
        enemy_x -= 2
        # important concept: even though the enemy movement line is below the poop targetting line, the code stil works because the code reruns from top to bottom
        # 60 times a second, allowing enemy position values to be updated every time
        pygame.draw.rect(screen, "red", (enemy_x, enemy_y, 50, 50))
        # this line extends the coordinates to draw a red square in different coordinates through a loop

    if len(towers) < 5:  # this line keeps the instruction
        instruction_text = font.render("Click on the goose icon and then on the map to place 5 towers.", True, (255, 0, 0))
        screen.blit(instruction_text, (250, 680)) # these lines display the instructions until the user has placed all 5 towers

    # flip() the display to put your work on screen --> "Show everything I just programmed"
    pygame.display.flip()

    clock.tick(60)                                      # from above, shows that screen updates 60 times a second (FPS)

pygame.quit()