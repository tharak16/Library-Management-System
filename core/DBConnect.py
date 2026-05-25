import mysql.connector
import os
from dotenv import load_dotenv


class DBConnect:
    def __init__(self):
        load_dotenv()
        __DB_HOST = os.getenv("DB_HOST")
        __DB_USER = os.getenv("DB_USER")
        __DB_PASSWD = os.getenv("DB_PASSWD")
        __DB_DB = os.getenv("DB_DB")
        self.con = mysql.connector.connect(host = __DB_HOST, user = __DB_USER, passwd = __DB_PASSWD, db = __DB_DB)
        self.cur = self.con.cursor()

    def closeConnect(self):
        self.cur.close()
        self.con.close()

    # User Register
    def insertData(self, data):
        table_name = data["Table"]
        key_data = ""
        val_data = ""
        for key,val in data.items():
            if not(key == "Table"):
                key_data = key_data + ","+key
                val_data = val_data + ",'"+val+"'"
        insertStm = f"insert into {table_name}({key_data[1:]}) values({val_data[1:]})"
        #print(f"Insert Statement: {insertStm}")
        try:
            self.cur.execute(insertStm)
            self.con.commit()
        except Exception as e:
            print(e)
        else:
            print("Inserted Sucessfully")
        finally:
            self.closeConnect()

    def updateData(self, data):
        table_name = data["Table"]
        key_data = ""
        val_data = ""
        updStm = ""
        if table_name == "users":
            user_id = data["UserID"]
            for key,val in data.items():
                if key not in ("Table", "UserID"):
                    key_data = key
                    val_data = val
                    updStm = f"update {table_name} set {key_data} = '{val_data}' where UserID = {user_id}"
        try:
            self.cur.execute(updStm)
            self.con.commit()
        except Exception as e:
            print(e)
        else:
            print("Updated Successfully!")
        finally:
            self.closeConnect()





