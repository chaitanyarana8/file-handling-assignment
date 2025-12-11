# Task 2:
user_input = input("Enter text to write to the file:  ")

with open("output.txt","wt") as fh:
    fh.write(user_input+"\n")
    print("Data successfully written to output.txt.")
    
print()    
    
user_input_for_append = input("Enter additional text to append: ")

with open("output.txt","at") as fh:
    fh.write(user_input_for_append+"\n")
    print("Data successfully appended.")

print()   
 
print("Final content of output.txt:")   
with open("output.txt","rt") as fh:
    content=fh.readlines()
    print(content)