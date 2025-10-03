isbn = input("Enter your ISBN number")
odd = 0 
even = 0
count = 0
for i in isbn:
    count+=1
    if count % 2 != 0:
        odd += int(i)
    else:
        even += int(i);

sum = odd + 3 * even
last_digit = sum % 10

if(last_digit == 0 ):
    print("Correct ISBN")
else:
    print("Icorrect ISBN")
    
