import os
import mysql.connector

# Configure these values using environment variables (see .env.example).
mycon = mysql.connector.connect(
    host=os.getenv("DB_HOST", "localhost"),
    user=os.getenv("DB_USER", "root"),
    password=os.getenv("DB_PASSWORD", ""),
    database=os.getenv("DB_NAME", "REAL_ESTATE"),
)

def dbconnect():
    if mycon.is_connected==False:
        print("MYSQL is not connected")
        return False
    else:
        print("MYSQL is connected")
        return True


############################################## REGISTRATION #################################################

def user_registration():
    user_name=input("Enter your Name:")
    uemail=input("Enter your Email-Id:")
    uphno=input("Enter your Phone Number:")
    upassword=input("Enter your Password(maximum 4 characters):")
    cursor=mycon.cursor()
    sql="insert into user (username,uphno,uemail,upassword)values('{}','{}','{}','{}')".format(user_name,uphno,uemail,upassword)
    cursor.execute(sql)
    mycon.commit()
    print("************ Successfully registered *************")

#user_registration()


############################################ LOGIN ###########################################################

def user_login():
    user_name=input("Enter your Name:")
    password=input("Enter your Password(maximum 4 characters):")
    cursor=mycon.cursor()
    sql= "select * from user where username='{}' and upassword='{}'".format(user_name,password)
    cursor.execute(sql)
    records=cursor.fetchall()
    flag=0
    for i in records:
        flag=1
        print("*"*20)
        print("Login Successful")
        #print("name",i[1])
        print("*"*20)
        return user_name
    if flag==0:
        print("Login Unsuccessful")
        exit()
        
#user_login()        

def verifyplot_up_owner(PLOTID,user_name):
    sql="select*from plot where username='{}' and PLOTID={}".format(user_name,PLOTID)
    cursor=mycon.cursor()
    cursor.execute(sql)
    owner=cursor.fetchone()
    if owner is not None:
        print("Owner verified")
        update_plot(PLOTID)
    else:
        print("Not your property")
        exit()

def verifyplot_del_owner(PLOTID,user_name):
    sql="select*from plot where username='{}' and PLOTID={}".format(user_name,PLOTID)
    cursor=mycon.cursor()
    cursor.execute(sql)
    owner=cursor.fetchone()
    if owner is not None:
        print("*******Owner verified*******")
        delete_plot(PLOTID)
    else:
        print("*******Not your property*******")
        exit()


def verifyhouse_up_owner(HOUSEID,user_name):
    sql="select*from house where username='{}' and HOUSEID={}".format(user_name,HOUSEID)
    cursor=mycon.cursor()
    cursor.execute(sql)
    owner=cursor.fetchone()
    if owner is not None:
        print("*******Owner verified*******")
        update_house(HOUSEID)
    else:
        print("*******Not your property*******")
        exit()
        
def verifyhouse_del_owner(HOUSEID,user_name):
    sql="select*from house where username='{}' and HOUSEID={}".format(user_name,HOUSEID)
    cursor=mycon.cursor()
    cursor.execute(sql)
    owner=cursor.fetchone()
    if owner is not None:
        print("*******Owner verified*******")
        delete_house(HOUSEID) 
    else:
        print("*******Not your property*******")
        exit()        
################################################# PLOT #######################################################

def add_plot():
    area=float(input("Enter Plot Area:"))
    cost=float(input("Enter Total Cost:"))
    place=input("Enter the Place:")
    name=input("Enter owner's Name:")
    uname=input("Enter user name:")
    phno=input("Enter owner's Phone Number:")
    email=input("Enter owner's Email Id:")
    route=input("Enter the Route:")
    landmark=input("Enter any Landmark:")
    print("Choose '1' if the plot has the given facilities")
    print("Choose '0' if the plot does not have the given facilities")
    well=int(input("Does the plot have a well?"))
    roadside=int(input("Is the plot situated near the roadside?"))
    econnection=int(input("Does the plot have electricity connection?"))
    cursor=mycon.cursor()
    sql="insert into plot(area,cost,place,oname,username,uphno,uemail,route,landmark,well,roadside,econnection)values({},{},'{}','{}','{}','{}','{}','{}','{}',{},{},{})".format(area,cost,place,name,uname,phno,email,route,landmark,well,roadside,econnection,)
    cursor.execute(sql)
    mycon.commit()
    print("Plot is added")
#add_plot()
    


def display_plot():
    cursor=mycon.cursor()
    cursor.execute("select*from plot")
    data=cursor.fetchall()
    for row in data:
        print("PlotId:",row[0])
        print("Area:",row[1],"cent")
        print("Cost:",row[2],"/-")
        print("Place:",row[3])
        print("Owner name:",row[4])
        print("User name:",row[5])
        print("Owner phone no:",row[6])
        print("Owner Email Id:",row[7])
        print("Route:",row[8])
        print("Landmark:",row[9])
        if row[10]==0:
            print("No well")
        else:
            print("Well with plenty of water")
        if row[11]==0:
            print("Plot is not situated near roadside")
        else:
            print("Plot situated near roadside")
        if row[12]==0:
            print("No electricity connection")
        else:
            print("Uninterupted electricity connection")
        print("***************************")
        
#display_plot()


def search_plot(PLOTID):
    cursor=mycon.cursor()
    sql="select * from plot where plotid={}".format(PLOTID)
    cursor.execute(sql)
    data=cursor.fetchone()
    if data==None:
        print("Plot Not Found")
        exit()
    else:
        print("PlotId:",data[0])
        print("Area:",data[1],"cent")
        print("Cost:",data[2],"/-")
        print("Place:",data[3])
        print("Owner name:",data[4])
        print("User name:",data[5])
        print("Owner phone no:",data[6])
        print("Owner Email Id:",data[7])
        print("Route:",data[8])
        print("Landmark:",data[9])
        if data[10]==0:
            print("No well")
        else:
            print("Well with plenty of water")
        if data[11]==0:
            print("Plot is not situated near roadside")
        else:
            print("Plot situated near roadside")
        if data[12]==0:
            print("No electricity connection")
        else:
            print("Uninterupted electricity connection")
        print("***************************")
        
#search_plot(2)    
    
    
def update_plot(PLOTID):
    search_plot(PLOTID)
    print("What you want to update?")
    print("1.Area")
    print("2.Cost")
    print("3.Place")
    print("4.Owner name")
    print("5.Owner phone no")
    print("6.Owner Email Id")
    print("7.Route:")
    print("8.Landmark")
    print("9.Well")
    print("10.Roadside")
    print("11.Econnection")
    
    x=int(input("Enter your choice"))
    if x==1:
        n_area=float(input("Enter New Plot Area:"))
        sql="update plot set area='{}'where PlotId={}".format(n_area,PLOTID)
        print("Area updated to",n_area)
    elif x==2:
        n_cost=float(input("Enter New Total Cost:"))
        sql="update plot set cost='{}'where PlotId={}".format(n_cost,PLOTID)
        print("Cost updated to",n_cost)
    elif x==3:
        n_place=input("Enter the New Place:")
        sql="update plot set place='{}'where PlotId={}".format(n_place,PLOTID)
        print("Place updated to",n_place)
    elif x==4:
        n_oname=input("Enter owner's New Name:")
        sql="update plot set oname='{}'where PlotId={}".format(n_oname,PLOTID)
        print("Name updated to",n_oname)
    elif x==5:
        n_ophno=input("Enter owner's New Phone Number:")
        sql="update plot set uphno='{}'where PlotId={}".format(n_ophno,PLOTID)
        print("Phno updated to",n_ophno) 
    elif x==6:
        n_oemail=input("Enter owner's Email Id:")
        sql="update plot set uemail='{}'where PlotId={}".format(n_oemail,PLOTID)
        print("Email updated to",n_oemail) 
    elif x==7:
        n_route=input("Enter the Route:")
        sql="update plot set route='{}'where PlotId={}".format(n_route,PLOTID)
        print("Route updated to",n_route)
    elif x==8:
        n_landmark=input("Enter any Landmark:")
        sql="update plot set landmark='{}'where PlotId={}".format(n_landmark,PLOTID)
        print("Landmark updated to",n_landmark)
    elif x==9:
        print("1.Well with plenty of water")
        print("0.No well")
        n_well=int(input("Enter 1 or 0:"))
        sql="update plot set well='{}'where PlotId={}".format(n_well,PLOTID)
        if n_well==1:
            print("Well updated to",n_well)
        elif n_well==0:
           print("Well updated to",n_well) 
        else:
            print("Wrong choice")
    elif x==10:
        print("1.Plot situated near roadside")
        print("0.Plot is not situated near roadside")
        n_roadside=int(input("Enter 1 or 0:"))
        sql="update plot set roadside='{}'where PlotId={}".format(n_roadside,PLOTID)
        if n_roadside==1:
            print("Roadside updated to",n_roadside)
        elif n_well==0:
           print("Roadside updated to",n_roadside) 
        else:
            print("Wrong choice")
    elif x==11:
        print("1.Uninterupted electricity connection")
        print("0.No electricity connection")
        n_econnection=int(input("Enter 1 or 0:"))
        sql="update plot set roadside='{}'where PlotId={}".format(n_econnection,PLOTID)
        if n_econnection==1:
            print("Econnection updated to",n_econnection)
        elif n_well==0:
           print("Econnection updated to",n_econnection) 
        else:
            print("Wrong choice")  
            
    else:
        print("wrong choice")
        exit()

    cursor=mycon.cursor()
    cursor.execute(sql)
    mycon.commit()
    print("*"*20)

                 




def delete_plot(PLOTID):
    search_plot(PLOTID)
    x=input("Press 'y' to confirm this delete")
    if x=="y":
        cursor=mycon.cursor()
        sql="delete from plot where PlotId={}".format(PLOTID)
        cursor.execute(sql)
        mycon.commit()
        print("Plot Deleted")
    else:
        print("Plot not deleted") 
        
#delete_plot(1)        
    
    
################################################ HOUSE #################################################    



def add_house():
    area=float(input("Enter House Area:"))
    bhk=int(input("Enter your house bhk:"))
    sqfeet=float(input("Enter your house square feet:"))
    storey=int(input("Enter your house storey:"))
    cost=float(input("Enter Total Cost:"))
    place=input("Enter the Place:")
    name=input("Enter owner's Name:")
    uname=input("Enter user name:")
    uphno=input("Enter owner's Phone Number:")
    uemail=input("Enter owner's Email Id:")
    route=input("Enter the Route:")
    landmark=input("Enter any Landmark:")
    print("Choose '1' if the plot has the given facilities")
    print("Choose '0' if the plot does not have the given facilities")
    well=int(input("Does the plot have a well?"))
    econnection=int(input("Does the plot have electricity connection?"))
    roadside=int(input("Is the plot situated near the roadside?"))
    cursor=mycon.cursor()
    sql="insert into house(area,bhk,sqfeet,storey,cost,place,oname,username,uphno,uemail,route,landmark,well,econnection,roadside)values({},{},{},{},{},'{}','{}','{}','{}','{}','{}','{}',{},{},{})".format(area,bhk,sqfeet,storey,cost,place,name,uname,uphno,uemail,route,landmark,well,econnection,roadside)
    cursor.execute(sql)
    mycon.commit()
    print("House is added")
#add_house()
    


def display_house():
    cursor=mycon.cursor()
    cursor.execute("select*from house")
    data=cursor.fetchall()
    for row in data:
        print("HouseId:",row[0])
        print("Area:",row[1],"cent")
        print("bhk:",row[2],"bhk")
        print("Square feet:",row[3],"sqfeet")
        print("Storey:",row[4],"storey")
        print("Cost:",row[5],"/-")
        print("Place:",row[6])
        print("Owner name:",row[7])
        print("User name:",row[8])
        print("Owner phone no:",row[9])
        print("Owner Email Id:",row[10])
        print("Route:",row[11])
        print("Landmark:",row[12])
        if row[13]==0:
            print("No well")
        else:
            print("Well with plenty of water")
        if row[14]==0:
            print("No electricity connection")
        else:
            print("Uninterupted electricity connection")
        if row[15]==0:
            print("House is not situated near roadside")
        else:
            print("House situated near roadside")
        
        print("***************************")
        
#display_house()



def search_house(HOUSEID):
    cursor=mycon.cursor()
    sql="select * from house where houseid={}".format(HOUSEID)
    cursor.execute(sql)
    data=cursor.fetchone()
    if data==None:
        print("House Not Found")
        exit()
    else:
        print("HouseId:",data[0])
        print("Area:",data[1],"cent")
        print("bhk:",data[2],"bhk")
        print("Square feet:",data[3],"sqfeet")
        print("Storey:",data[4],"storey")
        print("Cost:",data[5],"/-")
        print("Place:",data[6])
        print("Owner name:",data[7])
        print("User name:",data[8])
        print("Owner phone no:",data[9])
        print("Owner Email Id:",data[10])
        print("Route:",data[11])
        print("Landmark:",data[12])
        if data[13]==0:
            print("No well")
        else:
            print("Well with plenty of water")
        if data[14]==0:
            print("No electricity connection")
        else:
            print("Uninterupted electricity connection")
        if data[15]==0:
            print("House is not situated near roadside")
        else:
            print("House situated near roadside")

#search_house(1)    
    
    
def update_house(HOUSEID):
    print("Hello")
    search_house(HOUSEID)
    print("What you want to update?")
    print("1.Area")
    print("2.BHK")
    print("3.Square feet")
    print("4.Storey")
    print("5.Cost")
    print("6.Place")
    print("7.Owner name")
    print("8.Owner phone no")
    print("9.Owner Email Id")
    print("10.Route:")
    print("11.Landmark")
    print("12.Well")
    print("13.Econnection")
    print("14.Roadside")
    
    x=int(input("Enter your choice"))
    if x==1:
        n_area=float(input("Enter New House Area:"))
        sql="update house set area='{}'where HouseId={}".format(n_area,HOUSEID)
        print("Area updated to",n_area)
    elif x==2:
        n_bhk=float(input("Enter New BHK:"))
        sql="update house set bhk='{}'where HouseId={}".format(n_bhk,HOUSEID)
        print("BHK updated to",n_bhk)
    elif x==3:
        n_sqfeet=float(input("Enter New Square Feet:"))
        sql="update house set sqfeet='{}'where HouseId={}".format(n_sqfeet,HOUSEID)
        print("Square Feet updated to",n_sqfeet)
    elif x==4:
        n_storey=float(input("Enter New Storey:"))
        sql="update house set storey='{}'where HouseId={}".format(n_storey,HOUSEID)
        print("Storey updated to",n_storey)
    elif x==5:
        n_cost=float(input("Enter New Total Cost:"))
        sql="update house set cost='{}'where HouseId={}".format(n_cost,HOUSEID)
        print("Cost updated to",n_cost)
    elif x==6:
        n_place=input("Enter the New Place:")
        sql="update house set place='{}'where HouseId={}".format(n_place,HOUSEID)
        print("Place updated to",n_place)
    elif x==7:
        n_oname=input("Enter owner's New Name:")
        sql="update house set uname='{}'where HouseId={}".format(n_oname,HOUSEID)
        print("Name updated to",n_oname)
    elif x==8:
        n_ophno=input("Enter owner's New Phone Number:")
        sql="update house set uphno='{}'where HouseId={}".format(n_uphno,HOUSEID)
        print("Phno updated to",n_ophno) 
    elif x==9:
        n_oemail=input("Enter owner's Email Id:")
        sql="update house set uemail='{}'where HouseId={}".format(n_uemail,HOUSEID)
        print("Email updated to",n_oemail) 
    elif x==10:
        n_route=input("Enter the Route:")
        sql="update house set route='{}'where HouseId={}".format(n_route,HOUSEID)
        print("Route updated to",n_route)
    elif x==11:
        n_landmark=input("Enter any Landmark:")
        sql="update house set landmark='{}'where HouseId={}".format(n_landmark,HOUSEID)
        print("Landmark updated to",n_landmark)
    elif x==12:
        print("1.Well with plenty of water")
        print("0.No well")
        n_well=int(input("Enter 1 or 0:"))
        sql="update house set well='{}'where HouseId={}".format(n_well,HOUSEID)
        if n_well==1:
            print("Well updated to",n_well)
        elif n_well==0:
           print("Well updated to",n_well) 
        else:
            print("Wrong choice")
    elif x==13:
        print("1.Uninterupted electricity connection")
        print("0.No electricity connection")
        n_econnection=int(input("Enter 1 or 0:"))
        sql="update house set roadside='{}'where HouseId={}".format(n_econnection,HOUSEID)
        if n_econnection==1:
            print("Econnection updated to",n_econnection)
        elif n_well==0:
           print("Econnection updated to",n_econnection) 
        else:
            print("Wrong choice")  
            
    elif x==14:
        print("1.House situated near roadside")
        print("0.House is not situated near roadside")
        n_roadside=int(input("Enter 1 or 0:"))
        sql="update house set roadside='{}'where HouseId={}".format(n_roadside,HOUSEID)
        if n_roadside==1:
            print("Roadside updated to",n_roadside)
        elif n_well==0:
           print("Roadside updated to",n_roadside) 
        else:
            print("Wrong choice")
    
    else:
        print("wrong choice")
        exit()

    cursor=mycon.cursor()
    cursor.execute(sql)
    mycon.commit()
    print("*"*20)

#update_house(1)                   

               
    
def delete_house(HOUSEID):
    search_house(HOUSEID)
    x=input("Press 'y' to confirm this delete")
    if x=="y":
        cursor=mycon.cursor()
        sql="delete from house where HouseId={}".format(HOUSEID)
        cursor.execute(sql)
        mycon.commit()
        print("House Deleted")
    else:
        print("House not deleted") 
        
#delete_house(1)        
        
        
#######################################################################################################################        
        
    
    
    
    
               
    

