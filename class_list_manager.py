# Class List Manager - Group 11
# MIS 211 Bonus Assignment (GitHub Teamwork)

names = ["Sara", "Noura", "Lama", "Reem", "Amal", "Lama"]


# ===== Each student adds her function BELOW this line =====

# Written by: Nouf Alqahtani (Task 1)
def count_names(names):
    count = 0
    for name in names:
        count += 1
    return count
    
# Written by: Reema Alsaleh (Task 2)
def search_name(names, name):
    return name in names

# Written by: Jana Alzkeri (task 5)
def names_starting_with(names, letter):
    result = []
    for name in names:
        if name.startswith(letter):
            result.append(name)
    return result
    
# Written by: Jory Alqahtani (Task 8)
def remove_duplicates(names):
    unique_names = []  
    for name in names:  
        if name not in unique_names: 
            unique_names.append(name)
    return unique_names

def main():
    print("Welcome to the Class List Manager!")
    print("Class list:", names)
    print("Number of names:", count_names(names))
    print("Search for Lama:", search_name(names, "Lama"))
    print("Names without duplicates:", remove_duplicates(names))
    print("Names starting with L:", names_starting_with(names, "L"))

main()
