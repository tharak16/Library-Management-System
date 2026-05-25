import DBConnect as dbc
import re
import bcrypt

class Users:
    def insertUser(self):
        fname = ""
        lname = ""
        email = ""
        password = ""
        role = ""
        while fname == "":
            fname = input("Please Enter first Name: ")
            if fname == "": 
                print("First Name can't be empty.")
            elif not(self.__nameValidation(fname)):
                print("Name must be alphabetical. Special Characters or Numeric are not allowed.")
                fname = ""
        
        while lname == "":
            lname = input("Please Enter last Name: ")
            if lname == "":
                print("Last Name can't be empty.")
            elif not(self.__nameValidation(lname, "L")):
                print("Name must be alphabetical. Special Characters or Numeric are not allowed.")
                lname = ""

        while email == "":
            email = input("Please Enter email id: ")
            if email == "":
                print("Email can't be empty.")
            elif not(self.__emailValidation(email)):
                print("Invalid emial!")
                email = ""

        while password == "":
            password = input("Please Enter password: ")
            if password == "":
                print("Password can't be empty.")
            elif not(self.__pwdValidation(password)):
                print("Password should contain")
                print("Combination of Upper and lower case characters.")
                print("Special Character: !@#$%^&*() are allowed.")
                print("Minimum 8 characters, Maximum 15 Characters are allowed.")
                password = ""
            else:
                password = self.__doEncryption(password)

        while role == "":
            role = input("Please specify the role, A - Admin, S - Student: ")
            if role == "":
                print("Role can't be empty.")
            elif role not in ["A","S"]:
                print("Only role types A - Admin or S - Student are allowed.")
                role = ""
        result = {"Table": "users", "FirstName": fname, "LastName": lname, "Email":email, "UserPassword": password, "UserRole":role}
        dbcon = dbc.DBConnect()
        dbcon.insertData(result)

    def updateUser(self):
        userID = ""
        result = dict()
        while userID == "":
            try:
                userID = int(input("Enter the User ID you want to update: "))
            except Exception as e:
                print("Enter a valid user ID")
                userID = ""
            else:
                if userID != "":
                    print('\n\n\n')
                    print("1. First Name")
                    print("2. Last Name")
                    print("3. Email ID")
                    print("4. Exit")
                    print('\n')
                    updOp = ""
                    while updOp == "":
                        try:
                            updOp = int(input("Please Select an Option to update: "))
                        except Exception as e:
                            print("Invalid Option.")
                            updOp = ""
                        else:
                            if updOp != "":
                                upFName = ""
                                upLName = ""
                                upEmail = ""
                                match updOp:
                                    case 1:
                                        while upFName == "":
                                            upFName = input("Please Enter User First Name: ")
                                            if not(self.__nameValidation(upFName)):
                                                print("Name must be alphabetical. Special Characters or Numeric are not allowed.")
                                                upFName = ""
                                            elif upFName == "":
                                                print("Name can't Empty.")
                                        result["FirstName"] =  upFName

                                    case 2:
                                        while upLName == "":
                                            upLName = input("Please Enter User Last Name: ")
                                            if not(self.__nameValidation(upLName, "L")):
                                                print("Name must be alphabetical. Special Characters or Numeric are not allowed.")
                                                upLName = ""
                                            elif upLName == "":
                                                print("Name can't Empty.")
                                        result["LastName"] = upLName

                                    case 3:
                                        while upEmail == "":
                                            upEmail = input("Please Enter User Email: ")
                                            if not(self.__emailValidation(upEmail)):
                                                print("Invalid Email")
                                                upEmail = ""
                                            elif upEmail == "":
                                                print("Email can't Empty.")
                                        result["Email"] = upEmail
                                    case 4:
                                        return "Exit"
                                    case _:
                                        print("Invalid Input")
                                        updOp = ""
        result["Table"] = "users"
        result["UserID"] = userID
        dbcon = dbc.DBConnect()
        dbcon.updateData(result)
        
    def __nameValidation(self, name, modes = "F"):
        if modes == "L":
            pat = r"[A-Za-z]+"
        else:
            pat = r"[A-Za-z ]+"
        if re.fullmatch(pat,name) == None:
            return False
        return True
    
    def __emailValidation(self, mail):
        pat = r"[a-z0-9]+@[a-z]+.com"
        if re.fullmatch(pat,mail) == None:
            return False
        return True

    def __pwdValidation(self, pwd):
        pat = r"[A-Za-z0-9!@#$%^&*()]{8,15}"
        if re.fullmatch(pat, pwd) == None:
            return False
        return True
    
    def __doEncryption(self, pwd):
        encode_pwd = pwd.encode('utf-8')
        hash_pwd = bcrypt.hashpw(encode_pwd, bcrypt.gensalt())
        decode_pwd = hash_pwd.decode('utf-8')
        return decode_pwd
    

user = Users()
user.insertUser()
#user.updateUser()

#print(f"Result : {result}")