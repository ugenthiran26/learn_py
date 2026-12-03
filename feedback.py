feedback = input("Please provide your feedback: ")
with open("feedback.txt", "a")as file:
    file.write(feedback + "\n")
    print("Thank you for your feedback! It has been saved to feedback.txt.")