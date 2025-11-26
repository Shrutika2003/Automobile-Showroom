import pymysql

class CarServices:
    def addnewcar(self,no,nm,co,pr):
        try:
            con=pymysql.connect(host='bdqsjfhklwjackb38px0-mysql.services.clever-cloud.com',user='u05kh8lvhfe3o7y0',password='hlIYiXg4tjkeDY3rlh0D',database='bdqsjfhklwjackb38px0')
            curs=con.cursor()
            curs.execute("insert into cars values('%s','%s','%s',%.2f)" %(no,nm,co,pr))
            con.commit()
            stat="success"
        except:
            stat="failed"    
        return stat
    
    def getalldata(self):
       con=pymysql.connect(host='bdqsjfhklwjackb38px0-mysql.services.clever-cloud.com',user='u05kh8lvhfe3o7y0',password='hlIYiXg4tjkeDY3rlh0D',database='bdqsjfhklwjackb38px0')
       curs=con.cursor()
       curs.execute("select * from cars")
       data=curs.fetchall()
       return data
    
    def getuser(self):
       con=pymysql.connect(host='bdqsjfhklwjackb38px0-mysql.services.clever-cloud.com',user='u05kh8lvhfe3o7y0',password='hlIYiXg4tjkeDY3rlh0D',database='bdqsjfhklwjackb38px0')
       curs=con.cursor()
       curs.execute("select * from Users")
       data=curs.fetchall()
       return data
    
    def searchcar(self,no):
        con=pymysql.connect(host='bdqsjfhklwjackb38px0-mysql.services.clever-cloud.com',user='u05kh8lvhfe3o7y0',password='hlIYiXg4tjkeDY3rlh0D',database='bdqsjfhklwjackb38px0')
        curs=con.cursor()
        curs.execute("select * from cars where carid='%s'" %no)
        data=curs.fetchone()
        car={}

        if data:
            car['modelnm']=data[1]
            car['company']=data[2]
            car['price']=data[3]
            car['FUEL']=data[4]
            car['engine_capacity']=data[5]
            car['No_of_wheels']=data[6]
        else:
            car['modelnm']='not found'
            car['company']='not found'
            car['price']=0
            car['FUEL']='not found'
            car['engine_capacity']='not found'
            car['No_of_wheels']='not found'
        con.close()
        return car
    
    def searchCust1(self,no):
        con=pymysql.connect(host='bdqsjfhklwjackb38px0-mysql.services.clever-cloud.com',user='u05kh8lvhfe3o7y0',password='hlIYiXg4tjkeDY3rlh0D',database='bdqsjfhklwjackb38px0')
        curs=con.cursor()
        curs.execute("select * from customers where custno = %d" %no)
        data=curs.fetchone()
        cust={}

        if data:
            cust['custnm']=data[1]
            cust['city']=data[2]
            cust['carid']=data[3]
            cust['paymode']=data[4]
            cust['contact']=data[5]

        else:
            cust['custnm']='not found'
            cust['city']='not found'
            cust['carid']='not found'            
            cust['paymode']='not found'
            cust['contact']='not found'

        con.close()
        return cust
    
    def searchCust2(self,nm):
        con=pymysql.connect(host='bdqsjfhklwjackb38px0-mysql.services.clever-cloud.com',user='u05kh8lvhfe3o7y0',password='hlIYiXg4tjkeDY3rlh0D',database='bdqsjfhklwjackb38px0')
        curs=con.cursor()
        curs.execute("select * from customers where custnm = '%s'" %nm)
        data=curs.fetchone()
        cust={}

        if data:
            cust['custno']=data[1]
            cust['city']=data[2]
            cust['carid']=data[3]
            cust['paymode']=data[4]
            cust['contact']=data[5]

        else:
            cust['custno']='not found'
            cust['city']='not found'
            cust['carid']='not found'            
            cust['paymode']='not found'
            cust['contact']='not found'

        con.close()
        return cust
    
    def CustEntry(self,no,nm,ct,id,pm,co):
        try:
            con=pymysql.connect(host='bdqsjfhklwjackb38px0-mysql.services.clever-cloud.com',user='u05kh8lvhfe3o7y0',password='hlIYiXg4tjkeDY3rlh0D',database='bdqsjfhklwjackb38px0')
            curs=con.cursor()
            curs.execute("insert into customers values(%d,'%s','%s','%s','%s',%i)" %(no,nm,ct,id,pm,co))
            con.commit()
            stat="success"
        except:
            stat="failed"
            
        return stat
    
    def CustData(self):
       con=pymysql.connect(host='bdqsjfhklwjackb38px0-mysql.services.clever-cloud.com',user='u05kh8lvhfe3o7y0',password='hlIYiXg4tjkeDY3rlh0D',database='bdqsjfhklwjackb38px0')
       curs=con.cursor()
       curs.execute("select * from customers")
       data=curs.fetchall()
       return data
    
    def useradd(self,nm,ps):
            con=pymysql.connect(host='bdqsjfhklwjackb38px0-mysql.services.clever-cloud.com',user='u05kh8lvhfe3o7y0',password='hlIYiXg4tjkeDY3rlh0D',database='bdqsjfhklwjackb38px0')
            curs=con.cursor()
            curs.execute("SELECT * FROM Users WHERE username = %s AND password = %s", (nm,ps))
            con.commit()
            data=curs.fetchone()           
            return data
    
    def addlog(self,ml,ps):
            con=pymysql.connect(host='bdqsjfhklwjackb38px0-mysql.services.clever-cloud.com',user='u05kh8lvhfe3o7y0',password='hlIYiXg4tjkeDY3rlh0D',database='bdqsjfhklwjackb38px0')
            curs=con.cursor()
            curs.execute("SELECT * FROM register WHERE email = %s AND password = %s", (ml,ps))
            con.commit()
            data=curs.fetchone()           
            return data
    
    def regentry(self,nm,ml,ps):
        try:
            con=pymysql.connect(host='bdqsjfhklwjackb38px0-mysql.services.clever-cloud.com',user='u05kh8lvhfe3o7y0',password='hlIYiXg4tjkeDY3rlh0D',database='bdqsjfhklwjackb38px0')
            curs=con.cursor()
            curs.execute("insert into register values('%s','%s','%s')" %(nm,ml,ps))
            con.commit()
            stat="success"
        except:
            stat="failed"
            
        return stat
    
    def modCRprice(self,id,pr):
        msg=None
        con=pymysql.connect(host='bdqsjfhklwjackb38px0-mysql.services.clever-cloud.com',user='u05kh8lvhfe3o7y0',password='hlIYiXg4tjkeDY3rlh0D',database='bdqsjfhklwjackb38px0')
        curs=con.cursor()
        curs.execute("select * from cars where carid='%s'" %id)
        data=curs.fetchone()

        if data:
            curs.execute("update cars set price=%.2f where carid='%s'" %(pr,id))
            con.commit()
            msg="car price updated successfully"
        else:
            msg="Customer not found"
        
        con.close()
        return msg
    
    def updtcont(self,no,co):
        msg=None
        con=pymysql.connect(host='bdqsjfhklwjackb38px0-mysql.services.clever-cloud.com',user='u05kh8lvhfe3o7y0',password='hlIYiXg4tjkeDY3rlh0D',database='bdqsjfhklwjackb38px0')
        curs=con.cursor()
        curs.execute("select * from customers where custno=%d" %no)
        data=curs.fetchone()

        if data:
            curs.execute("update customers set contact=%s where custno='%d'" %(co,no))
            con.commit()
            msg="Customer Contact Number updated successfully"
        else:
            msg="Customer not found"
        
        con.close()
        return msg
    
