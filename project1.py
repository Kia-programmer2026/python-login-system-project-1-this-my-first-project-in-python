#sgin in (site)
name=input ('what s your name??')
print(name   + '  welcome to my site')
age=input('how old are you ??')
print ("your age is : {}".format(age))
num=input ('enter your phone number:')
print ((name).capitalize())
print (age)
print ("your number phone is: {}".format(num))

print ("__________________________________________")
print ("the site is loading........")
print ("___________________________________________")
pas=input ("choose a strong password for your site:")
password=None 
while password != pas :
    password=input ("enter your password:")
    if password != pas:
        print ("your password is incorrect")
print ("your password is correct")

