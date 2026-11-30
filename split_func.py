booking_id=("Your Booking ID is: 123456. Please keep it safe.")
id = booking_id.split(": ")[1].split(".")[0].strip()
print("Extracted Booking ID:", id)