# Function to print dictionary values given the keys
def simpson_catch_phrases(dictionary, key_list): # edited def title
    for key in key_list:
        if key in dictionary:
            print(dictionary[key]) # add key instead of k

# Print dictionary values from simpson_catch_phrases
simpson_dict = {"lisa": "BAAAAAART!", # changed variable name
                         "bart": "Eat My Shorts!", 
                         "marge": "Mmm~mmmmm", 
                         "homer": "d'oh!", # addedcorret quotation around Homers pharse
                         "maggie": "(Pacifier Suck)"
                         }

simpson_catch_phrases(simpson_dict, ["lisa", "bart", "homer"]). # changed qoutation around names 

'''
    Expected console output:

    BAAAAAART!
    Eat My Shorts!
    d'oh!

'''

