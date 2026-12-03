import pygame 

#Initialize Pygame
pygame.init()

#define the dimensions and create the game window
screen_width = 1024
screen_height = 768
screen = pygame.display.set_mode((screen_width, screen_height))

#create a caption for the game window 
pygame.display.set_caption("Help the Geese Win Back Waterloo!")

#define a frame per second variable to limit frame rate of the game to 60 FPS
FPS = 60 

#create clock to control the FPS rate 
clock = pygame.time.Clock()

#define the title & body fonts used for the intro text  
title_font = pygame.font.SysFont("broadway", 48, bold = True) # title font
text_font = pygame.font.SysFont("georgia", 24) #text font 

#assign colours to variables using their RGB values  
BLACK = (0, 0, 0)
PURPLE = (128, 0, 128)
LILAC = (203, 195, 227)

#outro text 

outro_texts = [ #success message
                ["Congratulations!", "", "All classes have cancelled, the Waterloo students have all failed", "and the University has closed.",
                "You have successfully helped the geese win back their home!",
                "", "Press the x button in the top right corner to exit the game."], 
                #failure message
                ["Oh No!", "", "The Waterloo students made it to class and are getting their degrees.",
                 "The geese will sadly have to continue sharing their home.", "", "Press the x button in the top right corner to exit the game."]]



#display the corresponding message if student wins or loses the game 
def display_outro_text(index):
    '''
    (index) -> None 
    Given the index, 0 for success and 1 for failure, display the success or failure message 

    >>>display_outro_text(0)
    Displays the success message of outro_texts on the screen, 
    which has title Congratulations! and text detailing the success story 

    >>>display_outro_text(1)
    Displays the failure message of outro_texts on the screen, 
    which has title Oh No! and text detailing the failure story 
    '''

    #make a lilac background for the text
    screen.fill(LILAC)

    #check for success
    if index == 0:
        #render and centre the title of the page (which has index of 0 in success sub-list)
        outro_title = title_font.render(outro_texts[0][0], True, PURPLE)  #the title is purple and has the title font
        outro_title_position = outro_title.get_rect(center = (screen_width //2, 100)) #position the title at the centre of the screen, 100 pixels below the top 
        screen.blit(outro_title, outro_title_position) #draw the title on the screen at this centered upper position 

        #define the intial y-position of the text & the desired spacing between lines of text
        starting_y = 200 #start the text portion 200 pixels below the top of the screen
        line_spacing = 30 #each line is spaced 30 pixels below the previous one

        outro_lines = outro_texts[0][1:] #use list slicing to get all the lines of text AFTER the success title

        #iterate through each line of the success message and draw it on the screen
        #each line (seperated by comma in the sublist) starts at the same x position, and is spaced 30 pixels below the previous one 

        for line in outro_lines:
            page_text = text_font.render(line, True, BLACK) #text of lines is black and has the text font 
            text_position = page_text.get_rect(center = (screen_width //2, starting_y)) #position each line of text in the centre of the screen
                                                                             #starting_y changes for each line so they are spaced 30 pixels apart 
                                                                             #exception: the first line of text is 100 pixels below the title 
            screen.blit(page_text, text_position) #display the line of text on the screen at this position 
                    
            #update value of starting_y so each new line of text appears 30 pixels below the previous one 
            starting_y += line_spacing


    #if the user did not succeed, then they lost the game 
    else: 
        #render and centre the title of the page (which has index of 0 in failure sub-list)
        outro_title = title_font.render(outro_texts[1][0], True, PURPLE)  #the title is purple and has the title font
        outro_title_position = outro_title.get_rect(center = (screen_width //2, 100)) #position the title at the centre of the screen, 100 pixels below the top 
        screen.blit(outro_title, outro_title_position) #draw the title on the screen at this centered upper position 
        
        #define the intial y-position of the text & the desired spacing between lines of text
        starting_y = 200 #start the text portion 200 pixels below the top of the screen
        line_spacing = 30 #each line is spaced 30 pixels below the previous one
        
        outro_lines = outro_texts[1][1:] #use list slicing to get all the lines of text AFTER the failure title
        
        #iterate through each line of the success message and draw it on the screen
        #each line (seperated by comma in the sublist) starts at the same x position, and is spaced 30 pixels below the previous one 
        
        for line in outro_lines:
            page_text = text_font.render(line, True, BLACK) #text of lines is black and has the text font 
            text_position = page_text.get_rect(center = (screen_width //2, starting_y)) #position each line of text in the centre of the screen
                                                                                     #starting_y changes for each line so they are spaced 30 pixels apart 
                                                                                     #exception: the first line of text is 100 pixels below the title 
            screen.blit(page_text, text_position) #display the line of text on the screen at this position 
                            
            #update value of starting_y so each new line of text appears 30 pixels below the previous one 
            starting_y += line_spacing



#game loop - keep the window open until the user closes it 

#the game will end by printing the outro message
#this part of the program will run when the game state is set to outro 

game_state = "outro" 
success = False   #VALUE OF THIS VARIABLE HERE WILL HAVE TO DEPEND ON THE ACTUAL GAME  


run = True

while run:

    clock.tick(FPS) #set to 60 frames per sec by calling the FPS variable 

    #event handler - check for events that exit the game 
    for event in pygame.event.get():

        #quit program if user clicks the x button and closes the game window
        if event.type == pygame.QUIT:

            #exit the while loop & end the program by changing run to False 
            run = False

        #if the game is in the outro state, show the correct succes or fail message 
        if game_state == "outro":

            #check if the user won the game & output success message
            if success: 
                display_outro_text(0)

            #user did not win, so output the failure message 
            else:
                display_outro_text(1)

    #show the updated screen with what has been drawn!
    pygame.display.flip()

#close pygame when user exits the game window by pressing the X         
pygame.quit()