user_name=input(" Hello\n Enter your username:")

print("Greetings! ",user_name,"\n")

age=int(input("Enter your age \n"))

def age_checker(x):
    if(age>18):
        print("You are over 18\n")
    elif(age==18):
       print("You are  18\n")        
    
    else:
    
        print("You are below 18\n")
    
age_checker(age)    

def password_checker(x):
            
            is_valid=True
             
            if not(len(password)>=8):
                print("Make your password greater or equal to 8 characters\n")
                is_valid=False
            if not any(char.isupper() for char in password):
                print("Try including an uppercase character\n")
                is_valid=False
            if not any(char.islower() for char in password):
                print("Try inlcuding a lowercase character\n")
                is_valid=False
            if not any(char.isdigit() for char in password):
                print("Try inlcuding a digit \n")
                is_valid=False
            if not any(char.isalnum() for char in password):
                print("Try inlcuding a character and  a digit")
                is_valid=False
            return is_valid
print("Enter a password\n")                

while (True):
        password=input()
        
        if(password_checker(password)==True):
             print("Your password is set !\n")
             break

        

                
                       