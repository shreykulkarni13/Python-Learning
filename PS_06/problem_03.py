# 3. A spam comment is defined as a text containing following keywords:
# “Make a lot of money”, “buy now”, “subscribe this”, “click this”. Write a program
# to detect these spams.

t1 = "make a lot of money"
t2 = "buy now"
t3 = "subscribe this"
t4 = "click this"

comment = input("Enter your comment: ").lower()

if (t1 in comment or t2 in comment or t3 in comment or t4 in comment):
    print ("its a spam!!")

else:
    print ("its not spam")