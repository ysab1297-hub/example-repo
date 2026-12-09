class Course:
    
# Class attribute for the course name
    name = "Fundamentals of Computer Science"

    location = "Cape Town"

    # Class attribute for the contact website
    contact_website = "www.hyperiondev.com"

 # Method to display contact details
    def contact_details(self):
        print("Please contact us by visiting: ",self.contact_website)
        print("Office location: ",self.location)


# Example usage:

# Create an instance of the Course class
course = Course()
    
# Call the contact_details method to display contact information
course.contact_details()
     

class OOPCourse(Course):

    # class attributes

    description = " OOP Fundamentals"

    trainer = " Mr Anon A. Mouse "

    course_id = " #12345 "



    def trainer_details(self):
        print("Trainers name: ",self.trainer)
        print("Course description: ",self.description)

    def show_course_id(self):
        print("ID number of the course: ",self.course_id)


course_1 = OOPCourse()

course_1.contact_details()
course_1.trainer_details()
course_1.show_course_id()

