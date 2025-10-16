a = float(input("Введите сумму, которую вы хотите снять: "))
schet = float(input("Введите баланс счёта: "))
if a %5!=0:
    print("Incorrect Amount (not multiple of 5)")
elif schet-a-0.25<0:
    print("Insufficient funds")
else:
    schet= schet - a -0.25
    print(f"{schet}\nSuccesful transaction!")