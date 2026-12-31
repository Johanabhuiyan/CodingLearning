#  Write a def in python where I will give you a date and will return 
#     1) Dadys birthday if date is April 1st
#     2) Moms birthday if date is November 15th
#     3) Samehs birthday if date is January 3rd
#     4) Johanas birthday if date is Sept 16th
#     5) Other date will say "Ohh no! Nobodys birthday!"

def check_birthday(date):
 Karbirthday = 'Janinah'
 if date == "April 1st":
    Karbirthday = 'Dadys Birthday'
    # print ("Dadys Birthday")
 elif date == "November 15":
   Karbirthday = 'Mommys Birthday'
#    print ("Meommys Birthday")
 elif date == "January 3rd":
   Karbirthday = 'Samehs Birthday'
#    print ("Sameehs Birthday")
 elif date == "September 16":
   Karbirthday = 'Johanas Birthday'
#    print ("Johanas Birthday")
 else:
   print ("Oh no! Nobodys Birthday!")
 return Karbirthday
#  ============================================
# Calling definitions from here

print(check_birthday("January 13rd"))