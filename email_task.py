"""
Starting template for creating an email simulator program using
classes, methods, and functions.

This template provides a foundational structure to develop your own
email simulator. It includes placeholder functions and conditional statements
with 'pass' statements to prevent crashes due to missing logic.
Replace these 'pass' statements with your implementation once you've added
the required functionality to each conditional statement and function.

Note: Throughout the code, update comments to reflect the changes and logic
you implement for each function and method.
"""

# --- OOP Email Simulator --- #

# --- Email Class --- #
# Create the class, constructor and methods to create a new Email object[cite: 20].

class Email:
    def __init__(self, email_address, subject_line, email_content):
        self.email_address = email_address
        self.subject_line = subject_line
        self.email_content = email_content
        self.has_been_read = False  # Initialized to False[cite: 20]

    def mark_as_read(self):
        """Sets the has_been_read instance variable to True[cite: 20]."""
        self.has_been_read = True


# --- Lists --- #
# Initialise an empty list outside the class to store the email objects[cite: 20].
inbox_emails = []


# --- Functions --- #
def populate_inbox():
    """Populates the inbox with three sample email objects at start-up[cite: 20]."""
    email1 = Email("Jack@yahoo.com", "School", "Academic content") 
    email2 = Email("newdesktop@gmail.com", "Technology resource", "IT Help")
    email3 = Email("oceanfire718@yahoo.com", "mentor help", "coding correction")

    inbox_emails.append(email1)
    inbox_emails.append(email2)
    inbox_emails.append(email3)


def list_emails():
    """Loops through the inbox and prints each email's subject line and index[cite: 20, 21]."""
    print("\n--- Inbox ---")
    for index, email in enumerate(inbox_emails):
        status = "Read" if email.has_been_read else "Unread"
        print(f"{index} {email.subject_line} - [{status}]")
    print("---------------")


def read_email(index):
    """Displays the email_address, subject_line, and email_content, then marks it as read[cite: 21]."""
    try:
        selected_email = inbox_emails[index]
        print(f"\n--- Inbox Email {index} ---")
        print(f"From: {selected_email.email_address}")
        print(f"Subject: {selected_email.subject_line}")
        print(f"Content: {selected_email.email_content}")
        print("---------------------------")

        selected_email.mark_as_read()
        print(f"Email from {selected_email.email_address} marked as read.\n")
    except IndexError:
        print("Invalid index. No email exists at that position.\n")


# --- Email Program --- #

# Call the function to populate the inbox for further use in your program[cite: 20, 21].
populate_inbox()

# Display the menu options for each iteration of the loop.
while True:
    try:
        user_choice = int(
            input(
                """\nWould you like to:
1. Read an email
2. View unread emails
3. Quit application

Enter selection: """
            )
        )
    except ValueError:
        print("Oops - incorrect input. Please enter a valid number (1, 2, or 3).")
        continue

    if user_choice == 1:
        list_emails()
        try:
            index_input = int(input("Enter the index of the email you want to read: "))
            read_email(index_input)
        except ValueError:
            print("Invalid input. Please enter a valid number.")

    elif user_choice == 2:
        # Access the class variable to retrieve the subject_line only[cite: 21]
        print("\n--- Unread emails ---")
        unread_found = False
        for email in inbox_emails:
            if not email.has_been_read:
                print(f"- {email.subject_line}")
                unread_found = True
        if not unread_found:
            print("No unread emails.")
        print("---------------------")
        
    elif user_choice == 3:
        print("Goodbye!")
        break

    else:
        print("Oops - incorrect input. Please select 1, 2, or 3.")