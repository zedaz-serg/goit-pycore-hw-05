def input_error(func):
    def inner(*args, **kwargs):
        try:
            return func(*args, **kwargs)
        except ValueError:
            return "Give me name and phone please."
        except IndexError:
            return "Not enough arguments"
        except KeyError:
            return "Absent element. Use 'All' command to enumerate all contacts"
    return inner

def parse_input(user_input: str) -> tuple:
    try:
        parts = user_input.split()
        if not parts:
            return "", ()

        cmd = parts[0].strip().lower()
        args = parts[1:]
        
        return cmd, *args
    except Exception:
        return "", ()

@input_error
def add_contact(args: list[str], contacts: dict) -> str:
    if len(args) != 2:
        raise IndexError
    
    name, phone = args
    contacts[name] = phone
    return "Contact added."

@input_error
def change_contact(args: list[str], contacts: dict) -> str:
    if len(args) != 2:
        raise IndexError
        
    name, new_phone = args
    
    if name not in contacts:
        raise KeyError
    
    contacts[name] = new_phone
    return "Contact updated."

@input_error
def show_phone(args: list[str], contacts: dict) -> str:
    if len(args) != 1:
        raise IndexError
        
    name = args[0]
    
    if name not in contacts:
        raise KeyError
    
    return contacts[name]

@input_error
def show_all(contacts: dict) -> str:
    if not contacts:
        return "No contacts saved."
    
    output = "All contacts:\n"
    max_name_len = max(len(name) for name in contacts.keys())
    
    for name, phone in contacts.items():
        output += f"{name:<{max_name_len}}: {phone}\n"
    
    return output.strip()


def main():
    contacts = {}
    print("Welcome to the assistant bot!")
    
    while True:
        try:
            user_input = input("Enter a command: ").strip()
            
            command, *args = parse_input(user_input)
        except Exception:
            command = ""
            args = []

        if command in ["close", "exit"]:
            print("Good bye!")
            break

        elif command == "hello":
            print("How can I help you?")

        elif command == "add":
            print(add_contact(args, contacts))

        elif command == "change":
            print(change_contact(args, contacts))

        elif command == "phone":
            print(show_phone(args, contacts))

        elif command == "all":
            print(show_all(contacts))

        else:
            print("Invalid command.")

if __name__ == "__main__":
    main()