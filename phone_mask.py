phone = input("Enter your phone number: ")
masked_phone = phone[:2] + "******" + phone[-2:]
print("Masked phone number:", masked_phone)