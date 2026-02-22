import turtle
import os #interact with computer's operating system

# ================== BACKEND (INVENTORY + WITHDRAWAL + RESTOCK) ==================

restocked = [[100, 10], [50, 10], [20, 10], [10, 20], [5, 20], [1, 20]]
restocked_flag = False   

if not os.path.exists("inventory.txt"): #only write new inventory.txt if doesn't exist for first time user
    with open("inventory.txt", "w") as f:
        for bill, qty in restocked:
            line = str(bill) + " " + str(qty) + "\n"
            f.write(line)

#READ FILE - read inventory
def load_inventory() -> list:
    """
    Read inventory.txt and append to list as [bill, qty].
    """
    available_list = [] #list pulled from inventory.txt
    with open("inventory.txt", "r") as f:
        for line in f:
            parts = line.strip().split() #strip \n and split by space. 100 10\n -> [100, 10]. Returns 1 bill/line
            bill = int(parts[0])
            qty = int(parts[1])
            available_list.append([bill, qty])
    return available_list

available = load_inventory() # global available list

#WRITE FILE - update inventory after transactions
def save_inventory():
    """
    Update current available list to inventory.txt.
    """
    global available #modifying the global list
    with open("inventory.txt", "w") as f:
        for bill, qty in available:
            line = str(bill) + " " + str(qty) + "\n"
            f.write(line)

def total_cash():
    """
    Calulate total $ available in ATM.
    """
    total = 0
    for bill, qty in available:
        total = total + bill * qty
    return total

#RESTOCK LOGIC
def restock():
    """ Restock ATM to full tank """
    global available, restocked_flag #modifying global 
    restocked_flag = True

    with open("inventory.txt", "w") as f: #update inventory.txt to full tank
        for bill, qty in restocked:
            line = str(bill) + " " + str(qty) + "\n"
            f.write(line)
    
    available = load_inventory() #Read updated inventory.txt and append to list as [bill, qty]
    return available, restocked_flag

#GREEDY - WITHDRAWAL LOGIC
def withdraw(amount: int):
    """
    Returns [bill, quantity] that minimize bills if successful.
    Returns [None, available] if fails.
    Updates available_list & inventory.txt after successful withdrawal.
    """
    global available #mutating the global available list instead of a local one w/ the same name
    remaining = amount
    result = [] #store bill and qty withdrawn
    at = 0

    copy_available = [] #make a copy so original inventory is not changed if withdrawal fails
    i = 0
    while i < len(available):
        copy_available.append([available[i][0], available[i][1]])
        i = i + 1

    while at < len(copy_available): #greedy - take from biggest bill 
        bill = copy_available[at][0]
        qty_available = copy_available[at][1]
        qty_withdraw  = 0 #count how many bill qty transaction is taking

        while remaining >= bill and qty_available > 0:
            remaining = remaining - bill
            qty_available = qty_available - 1
            qty_withdraw = qty_withdraw + 1

        result.append([bill, qty_withdraw]) 
        copy_available[at][1] = qty_available #update qty after transaction
        at = at + 1

    if remaining != 0: #edge case- e.g. no smaller bills for an odd transaction
        return None #no effective change to available

    # update real available list
    available = copy_available
    save_inventory() #Update current available list to inventory.txt.
    return result



# ================== FRONTEND (visual) ==================

screen = turtle.Screen()
screen.title("ATM Machine")

hi = turtle.Turtle()
hi.speed(0)
hi.hideturtle()

# the seperate turtle to present numbers and messages on screen. 
text_pen = turtle.Turtle()
text_pen.hideturtle()
text_pen.penup()

BTN_W = 100
BTN_H = 75

buttons = []        # save the buttons
current_input = ""  #the input money from users

def rectangle(x, y, width, height, color=None):
    hi.penup()
    hi.goto(x, y)
    hi.setheading(0)
    hi.pendown()
    if color:
        hi.fillcolor(color)
        hi.begin_fill()
    for _ in range(2):
        hi.forward(width)
        hi.right(90)
        hi.forward(height)
        hi.right(90)
    if color:
        hi.end_fill()

# ATM border
rectangle(-300, 300, 600, 700, "lightgray")
SCREEN_X = -275
SCREEN_Y = 275
SCREEN_W = 550
SCREEN_H = 250

# ATM white screen
rectangle(SCREEN_X, SCREEN_Y, SCREEN_W, SCREEN_H, "white")

def write_welcome():
    center_x = SCREEN_X + SCREEN_W / 2
    center_y = SCREEN_Y - SCREEN_H / 2 + 60
    hi.penup()
    hi.goto(center_x, center_y)
    hi.pendown()
    hi.write(
        "Welcome to the ATM!\nEnter your withdrawal amount and click the Withdraw button",
        align="center",
        font=("Georgia", 16, "bold")
    )

write_welcome()

def draw_amount_or_message(msg: str):
    """ this is to deliver the amount / notifications on screen (under the welcome sentence)."""
    text_pen.clear()
    x = SCREEN_X + SCREEN_W / 2
    y = SCREEN_Y - 235
    text_pen.goto(x, y)
    text_pen.write(msg, align="center", font=("Georgia", 18, "bold"))

def make_button(x, y, label, btype="num", color="white", font_size=20):
    """draw a button and then save info."""
    rectangle(x, y, BTN_W, BTN_H, color)
    center_x = x + BTN_W / 2
    center_y = y - BTN_H / 2

    hi.penup()
    hi.goto(center_x, center_y - 10)
    hi.pendown()
    hi.write(label, align="center", font=("Georgia", font_size, "bold"))

    buttons.append({
        "x": x,
        "y": y,
        "w": BTN_W,
        "h": BTN_H,
        "label": label,
        "type": btype
    })

# keypad 
make_button(-175, -20, "1")
make_button(-50,  -20, "2")
make_button(75,   -20, "3")

make_button(-175, -110, "4")
make_button(-50,  -110, "5")
make_button(75,   -110, "6")

make_button(-175, -200, "7")
make_button(-50,  -200, "8")
make_button(75,   -200, "9")

make_button(-50,  -285, "0")   # number 0 in the middle

# the button with " RESTOCK " (yellow and on the left) ----
make_button(-175, -285, "RESTOCK", btype="restock", color="gold", font_size=12)

# ---- the WITHDRAW button (red, on the right and has a circle inside ) ----
def draw_withdraw_button():
    x, y = 75, -285
    w, h = 100, 75
    rectangle(x, y, w, h, "red")

    cx = x + w / 2
    cy = y - h / 2

    hi.penup()
    hi.goto(cx, cy + 20)
    hi.pendown()
    hi.write("WITHDRAW", align="center", font=("Georgia", 13, "bold"))

    r = 16
    hi.pensize(2.5)
    hi.pencolor("black")
    hi.penup()
    hi.goto(cx, cy - r)
    hi.setheading(0)
    hi.pendown()
    hi.circle(r)
    hi.pensize(1)

    buttons.append({
        "x": x,
        "y": y,
        "w": w,
        "h": h,
        "label": "WITHDRAW",
        "type": "withdraw"
    })

draw_withdraw_button()

#make it Clickable 

def on_click(x, y):
    global current_input, restocked_flag, available

    for btn in buttons:
        bx = btn["x"]
        by = btn["y"]
        bw = btn["w"]
        bh = btn["h"]

        if bx <= x <= bx + bw and by - bh <= y <= by:
            btype = btn["type"]
            label = btn["label"]

            # ---- numbers buttons ----
            if btype == "num":
                if label.isdigit():
                    current_input = current_input + label
                    draw_amount_or_message(current_input)

            # ---- the restock button ----
            elif btype == "restock": 
                restock()
                total = total_cash()
                draw_amount_or_message(f"ATM restocked. Total: ${total}")
                current_input = ""

            # ---- the WITHDRAW button ----
            elif btype == "withdraw":
                if current_input == "":
                    draw_amount_or_message("Please enter an amount first.")
                    return

                amount = int(current_input)

                # make the condition has to be <= $2020
                if amount > 2020:
                    draw_amount_or_message("Enter an integer less than or equal to $2020.")
                    current_input = ""
                    return

                total_available = total_cash()

                
                # if the amount of money after withdraw < 0 => has to be restocked
                
                if total_available - amount < 0 or amount > total_available:
                    draw_amount_or_message("Insufficient funds!\nPress RESTOCK to restock the ATM.")
                    current_input = ""
                    return
                # if the money left is >= 200 but also  > the amount of money available => still has to be restocked
                
                
                bills_given = withdraw(amount)
                if bills_given is None:
                    draw_amount_or_message("Cannot dispense that exact amount. Hit RESTOCK")
                    current_input = ""
                    return

                # Message after restocking. 'ATM restocked. You received:'
                lines = []
                if restocked_flag == True:
                    lines.append("ATM restocked.")
                    restocked_flag = False

                lines.append(f"You receive ${amount}:") # Message w/t restock 'You received:'
                i = 0
                while i < len(bills_given):
                    bill = bills_given[i][0]
                    qty  = bills_given[i][1]
                    if qty > 0:
                        lines.append(f"${bill} x {qty}") #f-string allows converting values inside {} to string
                    i = i + 1

                draw_amount_or_message("\n".join(lines)) #x.join: Take str in lines list and break into new lines -> str
                current_input = ""

            break  

screen.onscreenclick(on_click) #tell Turtle to run when a button is clicked

turtle.done() #keep window open. Python is done drawing -> waiting for user interaction