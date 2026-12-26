
import rep

################################################### SELLER MENU #########################################################


def plotseller_menu(user_name):
    choice="y"
    while choice=="y":
        print("1.Add Plot")
        print("2.Display Plots")
        print("3.Search Plot")
        print("4.Update Plot")
        print("5.Delete Plot")
        x=int(input("Enter your choice:"))
        if x==1:
            rep.add_plot()
        elif x==2:
            rep.display_plot()
        elif x==3:
            PLOTID=input("Enter your Plot Id:")
            rep.search_plot(PLOTID)
        elif x==4:
            PLOTID=input("Enter your Plot Id:")
            rep.verifyplot_up_owner(PLOTID,user_name)
             
        elif x==5:
            PLOTID=input("Enter your Plot Id:")
            rep.verifyplot_del_owner(PLOTID,user_name)
            rep.delete_plot(PLOTID)
        else:
            print("Wrong choice")
        choice=input("Do you want to continue y/n")
        

def houseseller_menu(user_name):
    choice="y"
    while choice=="y":
        print("1.Add House")
        print("2.Display Houses")
        print("3.Search House")
        print("4.Update House")
        print("5.Delete House")
        x=int(input("Enter your choice:"))
        if x==1:
            rep.add_house()
        elif x==2:
            rep.display_house()
        elif x==3:
            HOUSEID=input("Enter your House Id:")
            rep.search_house(HOUSEID)
        elif x==4:
            HOUSEID=input("Enter your House Id:")
            rep.verifyhouse_up_owner(HOUSEID,user_name)
            rep.update_house(HOUSEID)
        elif x==5:
            HOUSEID=input("Enter your House Id:")
            rep.verifyhouse_del_owner(HOUSEID,user_name) 
            rep.delete_house(HOUSEID)
        else:
            print("Wrong choice")
        choice=input("Do you want to continue y/n")
        


def seller_menu(user_name):
    choice="y"
    while choice=="y":
        print("What do you want to sell?")
        print("1.Plot")
        print("2.House")
        x=int(input("Enter your choice:"))
        if x==1:
            plotseller_menu(user_name)
        elif x==2:
             houseseller_menu(user_name)
        else:
            print("Wrong choice")
        choice=input("Do you want to continue y/n?")    
        
           
            


############################################## BUYER MENU ##########################################################



def plotbuyer_menu(user_name):
    choice="y"
    while choice=="y":
        print("1.Display Plots")
        print("2.Search Plot")
        x=int(input("Enter your choice:"))
        if x==1:
            rep.display_plot()
        elif x==2:
            PLOTID=input("Enter your Plot Id:")
            rep.search_plot(PLOTID)
        else:
            print("Wrong choice")
        choice=input("Do you want to continue y/n")
        




def housebuyer_menu(user_name):
    choice="y"
    while choice=="y":
        print("1.Display Houses")
        print("2.Search House")
        x=int(input("Enter your choice:"))
        if x==1:
            rep.display_house()
        elif x==2:
            HOUSEID=input("Enter your House Id:")
            rep.search_house(HOUSEID)
        else:
            print("Wrong choice")
        choice=input("Do you want to continue y/n")
        

def buyer_menu(user_name):
    choice="y"
    while choice=="y":
        print("What do you want to buy?")
        print("1.Plot")
        print("2.House")
        x=int(input("Enter your choice:"))
        if x==1:
            plotbuyer_menu(user_name)
        elif x==2:
             housebuyer_menu(user_name)
        else:
            print("Wrong choice")
        choice=input("Do you want to continue y/n?")    
        
def seller_or_buyer(user_name):
    choice="y"
    while choice=="y":
        print("Are you a seller or buyer ?")
        print("1.Seller")
        print("2.Buyer")
        x=int(input("Enter your choice:"))
        if x==1:
            seller_menu(user_name)
        elif x==2:
            buyer_menu(user_name)
        else:
            print("Wrong choice")
        choice=input("Do you want to continue y/n")
        
#FOR REGISTRATION AND LOGIN

print("*********************** WELCOME ***************************")
print("1.Registration(if you don't have an account)")
print("2.Login (if you already have an account)")
      

x=int(input("Enter your choice:"))
if x==1:
    rep.user_registration()
    print("Login to you registered account")
    user_name=rep.user_login()
elif x==2:
    print("Login to you registered account") 
    user_name=rep.user_login()
else:
    print("Wrong Choice")
    


seller_or_buyer(user_name)   





















              
                                                                                                      
