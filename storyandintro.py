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

#introduction text - each sublist contains the text for one page, clicking the space bar will switch the screen to the next page 

intro_texts = [
              #first page of intro text - the story
              ["Geese VS Warriors",
               "Welcome to Geese VS Warriors!", "",
               "Ever since the University of Waterloo was built,",
               "the poor geese have been forced to share their home with the students.",
               "They are tired of having to live with the Waterloo Warriors",
               "and they want their home back!", "",
               "Press the space button to learn your goal."],

                #second page of intro text - the goal 
               ["Your Goal", 
                "In this game, you will be playing as the geese.", 
                "", "If more than ___ students make it to class, their lecture will be run.",
               "The geese must prevent enough students from attending class at RCH,", 
               "so their lecture is cancelled.", 
               "Without attending class, they will all fail and the University will close,", 
               "giving the geese back their home!", "",
               "Press the space button to learn how to play."],

              #third page of intro text - game instructions
              ["How to Play:",
               "You have 5 defense geese. To place each one on the map,", "click on the goose icon then click on the map.", "",
               "Once all 5 geese are placed, the warriors will attack!","",
               "To pause the game, press the p key.","",
               "Press the space button to begin!"]]

#convert each page of intro text into an image, display it on the screen
def display_intro_text(message_index):
    '''
    (int) -> None 
    Given the parameter, message_index, the function displays the corresponding sublist (page) of intro_texts. 
    It draws the text on the screen, centered and uniformly spaced. 
    The first line of each page is the title, which has the title font. 
    The rest of the lines are the body text with the text font.

    >>>display_intro_text(0)
    Displays the first page of intro text on the screen, 
    which has title Geese VS Warriors and text detailing the game's story 

    >>>display_intro_text(1)
    Displays the second page of intro text on the screen, 
    which has title Your Goal and text detailing the players's goal 

    >>>display_intro_text(2)
    Displays the third page of intro text on the screen, 
    which has title How to Play and text detailing the game's playing instructions 
    '''

    #make a lilac background for the text
    screen.fill(LILAC)

    #render and centre the title of the page (which has index of 0 in that page's sublist)
    intro_title = title_font.render(intro_texts[message_index][0], True, PURPLE)  #the title is purple and has the title font
    intro_title_position = intro_title.get_rect(center = (screen_width //2, 100)) #position the title at the centre of the screen, 100 pixels below the top 
    screen.blit(intro_title, intro_title_position) #draw the title on the screen at this centered upper position 

    #render each line of the text (index 1, 2, 3, etc. of each page)
    starting_y = 200 #start the text portion 200 pixels below the top of the screen
    line_spacing = 30 #each line is spaced 30 pixels below the previous one
    lines = intro_texts[message_index][1:] #use list slicing to get all the lines of text AFTER the title

    #iterate through each line of text in the page's sublist and draw it on the screen
    #each line (seperated by comma in the sublist) starts at the same x position, and is spaced 30 pixels below the previous one 
    for line in lines:
    
        page_text = text_font.render(line, True, BLACK) #text of lines is black and has the text font 
        text_position = page_text.get_rect(left = 100, top = starting_y) #position each line of text to the left of the screen
                                                                                   #starting_y changes for each line so they are spaced 30 pixels apart 
                                                                                   #exception: the first line of text is 100 pixels below the title 
        screen.blit(page_text, text_position) #display the line of text on the screen at this position 
        
        #update value of starting_y so each new line of text appears 30 pixels below the previous one 
        starting_y += line_spacing


#this part of the code will only run when the game state is set to intro
#upon opening the game, we must set the game state to intro!
game_state = "intro" 

#start at the first page of intro_texts, which has an index of 0
current_page = 0 #this will be updated to the next page when the space bar is pressed

#game loop - keep the window open until the user closes it 
run = True

while run:

    clock.tick(FPS) #set to 60 frames per sec by calling the FPS variable 

    #event handler - check for events that exit the game 
    for event in pygame.event.get():

        #quit program if user clicks the x button and closes the game window
        if event.type == pygame.QUIT:

            #exit the while loop & end the program by changing run to False 
            run = False

        #if the game is in the intro state, navigate the pages by pressing the space bar 
        if game_state == "intro":
            if event.type == pygame.KEYDOWN and event.key == pygame.K_SPACE: #pressing the space bar 
                current_page += 1  # Move to the next page when space bar is pressed 

                if current_page >= len(intro_texts): #once all intro pages have been displayed, it is game time!
                    game_state = "playing" #change the game state to the actual game to exit the intro pages and start the actual game 

    #check the state of the game 
    if game_state == "intro":  #intro state of the game - display the intro pages
        display_intro_text(current_page) #show the page in intro_texts corresponding to the index current_page 
        
    elif game_state == "playing": #intro state has ended - begin the actual game 
        screen.fill(LILAC)  #THIS WILL BE REPLACED WITH THE ACTUAL GAME BACKGROUND AND GAME STUFF 

    #show the updated screen with what has been drawn!
    pygame.display.flip()

#close pygame when user exits the game window by pressing the X         
pygame.quit()