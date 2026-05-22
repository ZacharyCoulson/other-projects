import keyboard
import json
import sys

MARCRO_FILE = "clipboard_macros.json"

def loadMacros(macro_list):
    try: 
        with open(MARCRO_FILE, "r") as file:
            macro_list.update(json.load(file)) 
        file.close()
    except FileNotFoundError:
        saveMacros(macro_list)

def saveMacros(macro_list):
    with open(MARCRO_FILE, "w") as file:
        json.dump(macro_list, file, indent=4) 
    file.close()
    print("Saved macros sucessfuly.")

def addMacro(macro_list):
    print('-' * 20)
    print("Press the key of the macro to add.")
    event = keyboard.read_event(suppress=True)
    while event.event_type != keyboard.KEY_DOWN:
        event = keyboard.read_event(suppress=True)
    key = event.name
    message = input("Enter the message to copy: ")
    macro_list[key] = message
    print("Successfully added macro.")

def removeMacro(macro_list):
    print('-' * 20)
    print("Press the key of the macro to remove.")
    event = keyboard.read_event(suppress=True)
    while event.event_type != keyboard.KEY_DOWN:
        event = keyboard.read_event(suppress=True)
    key = event.name
    if key in macro_list.keys():
        del macro_list[key]
    else:
        print(f"No macro binded to '{key}' found.")

def listMacros(macro_list):
    print('-' * 20)
    for key, value in macro_list.items():
        print(f"{key}: \"{value}\"")

def activateMacros(macro_list):
    for key, value in macro_list.items():
        keyboard.add_hotkey(key, lambda message=value: keyboard.write(message))
    print("Macros active, press ESC to open menu.")
    keyboard.wait("esc")
    keyboard.unhook_all_hotkeys()

def mainMenu(macro_list):
    choice = 0
    print('-' * 20)
    print("1 - Add/Overwrite Macro")
    print("2 - Remove Macro")
    print("3 - List Macro's")
    print("4 - Activate Macros")
    print("5 - Save & Exit")
    while choice not in range(1, 6):
        try:
            choice = int(input("Please enter 1-5: "))
        except ValueError:
            print("Invalid input! Please enter a integer.")
    match choice:
        case 1:
            addMacro(macro_list)
        case 2:
            removeMacro(macro_list)
        case 3:
            listMacros(macro_list)
        case 4:
            activateMacros(macro_list)
        case 5:
            saveMacros(macro_list)
            sys.exit()
        case _:
            raise Exception("Failed to validate choice.")    
    mainMenu(macro_list)

# Main code
macros = {}
print("Welcome to the clipboard macro program.")
loadMacros(macros)
mainMenu(macros)