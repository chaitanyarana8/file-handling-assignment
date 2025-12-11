#Task 1: 
file_name = "sample.txt"
try:
    with open(file_name,"rt") as fh:
        print("Reading file context: ")
        lines = fh.readlines()
        
        for i,line  in enumerate(lines,start=1):
            print(f"Line {i}: {line.strip()}.")
except FileNotFoundError:
    print(f"Error: the file {file_name} was not found.")
