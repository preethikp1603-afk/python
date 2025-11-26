class notification:
    def get_notification(self):
        pass

class Instagram(notification):

    def get_notification(self):
        print("notification from Instagram")

class Facebook(notification):

    def get_notification(self):
        print("notification from Facebook")

    Instagram=Instagram()
    Instagram.get_notification()




