class Application:
    def __init__(self,application_name,category,company,app_size,no_of_users,ratings):
        self.application_name=application_name
        self.category=category
        self.company=company
        self.app_size=app_size
        self.no_of_users=no_of_users
        self.ratings=ratings

    def signup(self):
        print(f"signup done,{self.application_name}")
    def login(self):
         print(f"Welcome to {self.application_name}")
    def logout(self):
        print("thank you for using")

    def display_details(self):
        print("---- Application Details ------")
        print(f"Name: {self.application_name}")
        print(f"Category: {self.category}")
        print(f"Company: {self.company}")
        print(f"App Size: {self.app_size} MB")
        print(f"No. of Users: {self.no_of_users}")
        print(f"Ratings: {self.ratings}")
        print("------------------------")


app1=Application("Instagram","social Media","meta",42.47,1000,4.4)
app2=Application("Facebook", "Social media", "meta",100, 1000,4.4)
app3=Application("snapchat", "Social media", "meta",100, 1000,4.4)

app1.signup()
app2.login()
app1.logout()

app1.display_details()
app2.display_details()
app3.display_details()