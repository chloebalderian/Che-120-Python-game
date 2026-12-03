import pygame 

keys = pygame.key.get_pressed()

#pressing the p button on the keyboard pauses the game 
if keys[pygame.K_p]:  
    pygame.pause_game()

def pause_game(self):

    '''Pause the game when the p button of the keyboard is pressed. 
    Unpause the game when the enter button is pressed. 
    If paused, let the user still exit the game by pressing closing the window'''

    #assign paused/not paused to a variable, is_game_paused
    is_game_paused = True 

    #pause loop will execute while the state of the game is paused 
    while is_game_paused == True:

        for event in pygame.event.get():

            if event.type == pygame.KEYDOWN:

                #pressing the enter key unpauses the game (exits the pause loop)
                if event.key == pygame.K_RETURN: 
                    is_game_paused == False

            #even if paused, let the user exit the game by clicing the x to close the window (exits the pause loop and the entire game loop)
            if event.type == pygame.QUIT:
                is_game_paused == False
                run = False 
                pygame.quit()
