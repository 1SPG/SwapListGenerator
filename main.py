from functions import *

users = []
redaction = False
get_help(redaction)
while True:
    try:
        command = input("command >> ")
        string = command.split()
        action = string.pop(0).lower()

        if not redaction:
            match action, string:
                case "pr", _:
                    print_requests(users)
                
                case "add_reqw", _ if len(string) == 1:
                    add_swap_request(users, string[0])

                case "rewr", _ if len(string) == 1:
                    target = users[int(string[0]) - 1]
                    redaction = True
                    print("Вы в режиме редактирования")
                
                case "info", _:
                    print(users)
                    print(type(users[0]))

                case _:
                    print("ERROR")
             
        else:
            get_help(redaction)
            match action, string:
                case "add_roblox", _ if len(string) == 1:
                    target.add_roblox(str(string))

                case "add_swaper", _ if len(string) == 1:
                    target.add_swaper(str(string))

                case "rewr", _:
                    redaction = False
                    target = None

            
                case _:
                    print("ERROR_RED")

    except Exception as crit_error:
            print("crit: ", crit_error)