from time import ctime

class Waiter:
    def __init__(self, name=None, pos=None, roblox=None, status=False, swaper=None):
        self.name = name
        self.pos = pos
        self.swaper = swaper
        self.roblox = roblox
        self.status = status

    def update_status(self):
        if self.status == False:
            self.status = "WAITING SWAP"
        elif self.status == True:
            self.status = "SWAPED"

    def add_swaper(self, swaper):
        self.swaper = swaper
        self.status = True

    def add_roblox(self, roblox):
        self.roblox = roblox

    def add_pos(self, pos):
        self.pos = pos

    def rename(self, name):
        self.name = name

def add_swap_request(array, name=None):
    new_user = Waiter(name)
    array.append(new_user)

def print_requests(array):
    pos = 0
    print("", "-----------SWAP LIST-----------", sep='\n')
    for user in array:
        user.update_status()
        pos += 1
        print(f"[№{pos}] [{getattr(user, 'status')}] {getattr(user, 'swaper')} --> {getattr(user, 'name')}" ,  f"[q{getattr(user, 'pos')}]" if user.pos else "")
        print(f"Roblox name: {getattr(user, 'roblox')}")
        print()
    print(f"\n{get_time()}\n")

def get_time():
    full_time = ctime().split(" ")
    normal_time = f"[{full_time[2]} {full_time[1]} {full_time[4]}] [{full_time[3]} MSK]"
    return normal_time

def get_help(redaction_flag):
    if redaction_flag:
        print(("""\n
add_roblox - добавить ник в roblox
add_swaper - добавить свапера
rewr - выйти из режима редактирования"""))
    else:
        print("""\n
pr - вывести список
add_reqw [имя игрока] - добовляет пользователя в список
rewr [id] - редактировать инфо об пользователе""")
