#https://www.youtube.com/watch?v=6a9FShyUayE 
# - The following code is based on the 
# video above, which demonstrates how to loop through a string in Python.

if __name__ == "__main__":
    first_string = "Programming is awesome!"
    print(first_string)

    #Method 1: Loop with Indexes
    for i in range(len(first_string)):
        print(f'Index: {i} = {first_string[i]}')
    
    print('-' *80)
    #Method 2: Loop with Direct Character Access (without indexes)
    for char in first_string:
        print(char) 
