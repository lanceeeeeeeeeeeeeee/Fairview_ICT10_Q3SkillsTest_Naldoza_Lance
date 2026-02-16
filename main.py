from pyscript import document

def create_account(e):
    username = document.getElementById("username").value
    password = document.getElementById("password").value
    result_div = document.getElementById("result")

    has_letter = password != "" and any(c.isalpha() for c in password) #from geeksforgeeks.org, checks if theres any alphabeical values 
    has_number = password != "" and any(c.isdigit() for c in password) #from geeksforgeeks.org, checks if theres any numerical values 
    long_enough = len(password) >= 10 and len(username) >= 7 #checks length of both username and password
    has_username = username != "" 

    if has_letter and has_number and long_enough and has_username:
        result_div.innerText = "Account Created Successfully!"
        result_div.className = "pass" 
    else:
        result_div.innerText = "INVALID\n Make sure:\n- Username is filled and is atleast 7+ characters\n- Password has aleast 10+ characters and at least 1 letter and 1 number"
        result_div.className = "fail"
