import pygame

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
def display_intro_text(screen, page):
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
    intro_title = title_font.render(intro_texts[page][0], True, PURPLE)  #the title is purple and has the title font
    intro_title_position = intro_title.get_rect(center = (screen.get_width() //2, 100)) #position the title at the centre of the screen, 100 pixels below the top 
    screen.blit(intro_title, intro_title_position) #draw the title on the screen at this centered upper position 

    #render each line of the text (index 1, 2, 3, etc. of each page)
    starting_y = 200 #start the text portion 200 pixels below the top of the screen
    line_spacing = 30 #each line is spaced 30 pixels below the previous one
    lines = intro_texts[page][1:] #use list slicing to get all the lines of text AFTER the title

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