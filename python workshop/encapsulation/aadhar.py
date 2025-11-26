class Aadhar:
    def __init__(self,name,aadhar_number,dob,finger_print,retina):

        self.name=name
        self.aadhar_number=aadhar_number
        self.dob=dob
        self.finger_print=finger_print
        self.__retina=retina

    def display_userData(self):
            print(f"retena:{self.__retina},Aadharn umber:{self.aadhar_number}")


var=Aadhar("prasad",2456789,"16-mar-2003","fhjkkffffh" , 34567)
var.display_userData()
