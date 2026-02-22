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