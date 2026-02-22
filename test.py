import backend_logic as atm # atm.function name calls the functions from file backend_logic


#  Test 1: total_cash after restock
atm.restock()
expected_total = 2020 #100*10 + 50*10 + 20*10 + 10*20 + 5*20 + 1*20
got_total = atm.total_cash() #Calulate total $ available in ATM.

print("Test 1: total_cash() after restock")
print("Given trigger: user hitting 'RESTOCK' ")
print(f"Expected total cash: ${expected_total}") #f-string: casting numerical values as str
print(f"Got: ${got_total}\n")

#  Test 2: withdraw amount > 2020 - Invalid 
atm.restock() 
amount = 3000
result = atm.withdraw(amount)

print("Test 2: Invalid withdrawal (amount > 2020)")
print(f"Given input: withdraw({amount})")
print("Expected: None")
print(f"Got: {result}\n") #on the front-end, ATM displays warning message. on the back-end, function simply returns None

# Test 3: valid withdrawal
atm.restock()
amount = 186
result = atm.withdraw(amount)

expected_result = [
    [100, 1],
    [50, 1],
    [20, 1],
    [10, 1],
    [5, 1],
    [1, 1]
]

print("Test 3: Valid withdraw assuming full restock")
print(f"Given input: withdraw({amount})")
print(f"Expected [bill, qty]: {expected_result}")
print(f"Got [bill, qty]: {result}")