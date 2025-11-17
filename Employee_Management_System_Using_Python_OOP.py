class employ:
    company_name="The Kiran Academy"
    company_location="pune"
    manager_name="vaibhav patil"
    def __init__(self,ei,na,dp,sl):
        self.emp_id=ei
        self.name=na
        self.deparment=dp
        self.salary={"salary": sl,"increment_salary" : 0,"decrement_salary" : 0}
        
    #this method is used for the show the employ details
    
    def show_details(self):
        data=f'''
        emp_id       : {self.emp_id}
        name         : {self.name}
        deparment    : {self.deparment}
        total salary : {self.salary['salary']}
        inc salary   : {self.salary['increment_salary']}
        dic salary   : {self.salary['decrement_salary']}        
        location     : {employ.company_location}
        company name : {employ.company_name}
            '''
        return data
    
    #this method is used for the increment the employ salary
    
    def increment_salary(self):
        print("\n")
        per=int(input("enter a how many percantage of salary increment : "))
        percantage_saalary=(self.salary['salary']/100)*per
        total_salary=self.salary['salary']+percantage_saalary
        self.salary['salary']=total_salary
        self.salary['increment_salary']=percantage_saalary
        print("\n")
        print(f"salary increment by {per} %")
        
        return 
    
    #this method is used for the decrement the salary of employ
    
    def decrement_salary(self):
        print("\n")
        pers=int(input("enter a how many percantage of salary decrement : "))
        percantage_salary=(self.salary['salary']/100)*pers
        final_salary=self.salary['salary']-percantage_salary
        self.salary['salary']=final_salary
        self.salary['decrement_salary']=percantage_salary
        print("\n")
        print(f"salary decrement by {pers} %")
        return 
    
    #this memthod is used for the change the depaqrment of the employ
    
    def change_deparment(self):
        print("\n")
        dp=input("enter a deparmant name : ")
        self.deparment=dp
        return
    
    #this method is used for the change the location of company
    
    @classmethod
    def change_location(cls):
        nl=input("enter a new location name : ")
        cls.company_location=nl
        return
    
    #this method is used for the change comapany name 
    
    @classmethod
    def change_company_name(cls):
        print("\n")
        nm=input("enter a new comapany name : ")
        cls.company_name=nm
        return
    
    #this method is used for the change manager name 
    
    @classmethod
    def change_manager_name(cls):
        print("\n")
        nn=input("enter a new manager name : ")
        cls.manager_name=nn
    
    # this method is help to whil=ch employ salayry is more then 50000
    
    def salary_more_than_given_salary(self):
        print("\n")
        s=int(input("enter a salary for check the given salay is grater the or less then employ salary : "))
        if self.salary["salary"] > s :
            return f"{self.name} salary is grater than 50000 the currentt salary of {self.name} is {self.salary['salary']}"
        else:
            return f"{self.name} salary is not grater than 50000 the currentt salary of {self.name} is {self.salary['salary']}"
        
    # this method help check the employ is worfing in pune or not 
    
    def employ_working_in_given_location_or_not(self):
        print("\n")
        s=input("enter a location fofr the given employ is working in the given locaton or not : ")
        if employ.company_location.lower() == s.lower():
            return f"{self.name} is working in {employ.company_location}"
        else:
            return f"{self.name} is not working in pune. {self.name} is working in {employ.company_location}"
        
    #this method is help to check the employ is working under a given manager name
    
    def how_is_manager_of_employ(self):
        s_manager_name=input("enter a manager name to check the employ is working under a givem manager or not : ")
        if employ.manager_name.lower() == s_manager_name.lower():
            return f"yes {self.name} is working under a {s_manager_name} manager"
        else:
            return f"No {self.name} is not working under a {s_manager_name} manager {self.name} is working under a {employ.manager_name}"
        
            
    
    
e1=employ(1,"shravan","HR",1000)
e2=employ(1,"shravan","HR",1000)
e3=employ(1,"shravan","HR",1000)
e4=employ(1,"shravan","HR",1000)


print("1 Show Details")
print("2 Increment Salary")
print("3 Decrement Salary")
print("4 Change Deparment")
print("5 Change Location")
print("6 Change Comapany Name")
print("7 Ceck employ is working at given location or not")
print("8 Check employ is woring at given manager or not ")
print("9 check the employ salary is grater  then given salary or less than ")
print("10 Change Manager name")

c=eval(input("enter a obgect name : "))

while True:
    number=input("enter a number for perform a operation from above operation and for exit (type 'exit') ")

    if number == "1":
        print(c.show_details())
        continue
    elif number == "2":
        c.increment_salary()
        print(c.show_details())
        continue
    elif number == "3":
        c.decrement_salary()
        print(c.show_details())
        continue
    elif number == "4":
        c.change_deparment()
        print(c.show_details())
        continue
    elif number == "5":
        c.change_location()
        print(c.show_details())
        continue
    elif number == "6":
        c.change_company_name()
        print(c.show_details())
        continue
    elif number == "7":
        print(c.employ_working_in_given_location_or_not())
        print(c.show_details())
        continue
    elif number == "8":
        print(c.how_is_manager_of_employ())
        print(c.show_details())
        continue
    elif number == "9":
        print(c.salary_more_than_given_salary())
        print(c.show_details())
        continue
    elif number == "10":
        print(c.change_manager_name())
        print(c.show_details())
        continue
    elif number.lower() == "exit":
        print(c.show_details())
        break
    else:
        print("please ! enter a currect oprtaion number form above")
    
    
    
    
