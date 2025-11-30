import mysql.connector
db_connection=mysql.connector.connect(
    host="localhost",
    user="root",
    password="Dhana@12345678",
    database="SBIbank"
)
cursor=db_connection.cursor()
def  deletecustomer():
    did=int(input("enter the id for deleting a customer"))
    cursor.execute("delete from   accounts where user_id=%s",(did,))
    cursor.execute("delete from   request where user_id=%s",(did,))
    cursor.execute("delete from   users where user_id=%s",(did,))
    db_connection.commit()
def searchcustomer():
    cursor.execute("select users.user_id,users.user_name,accounts.acc_bal,request.req_type from users left join accounts using(user_id) left join request using(user_id)")
    data=cursor.fetchall()
    id=int(input("enter the searching customer id"))
    for i in data:
        if i[0]==id and i[3]=="loan":
            print(i)
    
    
def reqraise(user_id,req):
    qtamount=int(input("enter the qouting amount fro loan:"))
    cursor.execute("insert into request(user_id,req_type,req_status,qt_amount) values(%s,%s,%s,%s)",(user_id,req,"pending",qtamount))
    db_connection.commit()
       
def withdraw(user_id):
    cursor.execute("select * from accounts where user_id=%s",(user_id,))
    data=cursor.fetchone()
    ac_id,u_id,ac_ty,a_bal=data
    withdrawamount=int(input("enter the amount------"))
    if withdrawamount>a_bal:
        print("insuffiecient balanece")
    elif withdrawamount<a_bal:
        cursor.execute("update accounts set acc_bal=acc_bal-%s where user_id=%s",(withdrawamount,u_id))
        db_connection.commit()
        cursor.execute("select * from accounts where user_id=%s",(user_id,))
        data=cursor.fetchone()
        ac_id,u_id,ac_ty,a_bal=data
        print(f"{withdrawamount}id debited and your available balance is {a_bal}")
def deposit(user_id):
    depoamount=int(input("enter the amount"))
    if depoamount>0:
        cursor.execute("update accounts set acc_bal=acc_bal+%s where user_id=%s",(depoamount,user_id))
        db_connection.commit()
        cursor.execute("select * from accounts where user_id=%s",(user_id,))
        data=cursor.fetchone()
        aid,usid,ac_type,ac_bal=data
        print(f"{depoamount}is added to your account and your available balance is{ac_bal} ")
def checkbalance(user_id):
    cursor.execute("select * from accounts where user_id=%s",(user_id,))
    data=cursor.fetchone()
    a_id,u_id,ac_type,ac_bal=data
    print(f" your available baalnce is ypour account {ac_bal}")

def signup():
    user_name=input("enter the name----").strip().lower()
    user_role=input("enter the role (customer/admin)-----").strip().lower()
    user_pw=input("enter the pssword----").strip()
    cursor.execute("insert into users(user_name,user_role,user_pw) values(%s,%s,%s)",(user_name,user_role,user_pw))
    db_connection.commit()
    cursor.execute("select * from users where user_name=%s",(user_name,))
    data=cursor.fetchone()
    id,name,role,pw=data
    print(id)
    acc_type=input("enter the type here (current/savings)")
    cursor.execute("insert into accounts(user_id,acc_type,acc_bal)values(%s,%s,%s)",(id,acc_type,5000))
    db_connection.commit()
def login():
    name=input("enter the name--")
    password=input("enter pw here---------")
    role=input("enter role here (  customer/admin)----------")
    cursor.execute("select * from users where user_name=%s",(name,))
    data=cursor.fetchone()
    uid,un,ur,up=data
    if ur=="customer":
        print("------------------customermemu-------")
        print("1.withdraw")
        print("2.deposit")
        print("3.check balance")
        print("4.requst")
        choose=int(input("enter the value:"))
        if choose==1:
            withdraw( uid)
        if choose==2:
            deposit(uid)
        if choose==3:
            checkbalance(uid)
        if choose==4:
            print("1.loan")
            print("2.atmcard")
            print("3.checkbook")
            print("4.netbanking")
            option=int(input("enter the option---"))
            if option==1:
                req="loan"
                reqraise(uid,req)
            if option==2:
                req="atmcard"
                reqraise(uid,req)
            if option==3:
                 req="checkbook"
                 reqraise(uid,req)
            if option==4:
                req='netbanking'
                reqraise(uid,req)    
    if ur==role and up==password:
        print("---------adminmenu-------")
        print("1.delete customer")
        print("2.search customer")
        choose=int(input("enter the option "))
        if choose==2:
            searchcustomer()
        if choose==1:
            deletecustomer()
print("1.signup")
print("2.login")
print("3.exit")
choice=int(input("enter the value:-------"))
if choice==1:
    signup()
if choice==2:
    login()
