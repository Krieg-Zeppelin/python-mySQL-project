import mysql.connector
from mysql.connector import Error, IntegrityError, ProgrammingError, DatabaseError
import tableprint as tp

class mySQLutils:
    def __init__(self):
        self.currentDB = None
        self.connection = None
        self.cursor = None

    # noneTypeCleaner is used to fit the function tp.table() by exporting 2D Array without NoneType
    def noneTypeCleaner(self, dataSet): 
        outterList = []
        for i in dataSet:
            innerList = []
            for j in i: 
                if j == None: 
                    innerList.append("Null")
                else:
                    innerList.append(j)
            outterList.append(innerList)
        return outterList

    def checkString(self, stringInput):
        if type(stringInput) is str:
            return f"\"{stringInput}\""
        else: 
            return stringInput
        
    def connect(self, host, port, user, password):
        try:
            self.connection = mysql.connector.connect(
                host=host,
                port=port,
                user=user,
                password=password,
            )
            print("Connection successsful")
            self.cursor = self.connection.cursor()
            
        except:
            print("Connection failed")

    def showDatabases(self):
        self.cursor.execute("SHOW DATABASES;")
        records = self.cursor.fetchall()
        databaseList = self.noneTypeCleaner(records)
        tp.table(databaseList, ["Databases avaliable"])
        print(f"Current database: {self.currentDB}")

    def createDatabase(self, DBname):
        try: 
            self.cursor.execute(f"CREATE DATABASE `{DBname}`;")
            print(f"Database '{DBname} is created'")
        except:
            print("Error occured")

    def deleteDatabase(self, DBname):
        try: 
            self.cursor.execute(f"DROP DATABASE `{DBname}`")
            print(f"Database '{DBname} is deleted'")
        except:
            print("Error occured")

    def useDatabase(self, DBname):
        try: 
            self.cursor.execute(f"USE `{DBname}`")
            print(f"Database '{DBname} is selected'")
            self.currentDB = DBname
        except:
            print("Error occured")

    def getCurrentDB(self):
        return self.currentDB
    
    def showTableList(self): 
        try: 
            self.cursor.execute("SHOW TABLES")
            records = self.cursor.fetchall()
            tablesList = self.noneTypeCleaner(records)
            tp.table(tablesList, ["Tables Avaliable"])
        except ProgrammingError as ie:
            print(f"Error: {ie}")
        except TypeError: 
            print("No tables are avaliable")
        except:
            print("Failed to show table")
        

    def showTable(self, tableName, orderHeader = None, descOrder = False, limit = None):
        try: 
            dataOrder = ""
            dataLimit = ""

            if descOrder: 
                dataOrder = f"ORDER BY `{orderHeader}` DESC"
            if limit != None:
                dataLimit = f"limit {limit}"
            self.cursor.execute(f"DESCRIBE `{tableName}`;")
            titleRecords = self.cursor.fetchall()
            tempList = []
            for i in titleRecords: 
                tempList.append(i[0])
            self.cursor.execute(f"SELECT * FROM `{tableName}` {dataOrder} {dataLimit};")
            dataRecords = self.cursor.fetchall()
            tp.table(self.noneTypeCleaner(dataRecords), tempList)
        except TypeError:
            print(f"Table `{tableName}` is empty")
        except: 
            print("Invalid Input")

    def describeTable(self, tableName):
        try:
            self.cursor.execute(f"DESCRIBE `{tableName}`")
            records = self.noneTypeCleaner(self.cursor.fetchall())
            print(f"Info for Table `{tableName}`>>>")
            tp.table(records, ["Field", "Type", "Null", "Key", "Default", "Extra"])

        except: 
            print(f"Error: Failed to execute DESCRIBE `{tableName}`")

    def findKey(self, tableName, itemName, key):
        self.cursor.execute(f"DESCRIBE `{tableName}`;")
        titleRecords = self.cursor.fetchall()
        tempList = []
        for i in titleRecords: 
            tempList.append(i[0])
        self.cursor.execute(f'SELECT * FROM `{tableName}` WHERE `{itemName}` LIKE "%{key}%";')
        dataRecords = self.cursor.fetchall()
        tp.table(self.noneTypeCleaner(dataRecords), tempList)

    def getRowTotal(self, tableName):
        self.cursor.execute(f"SELECT count(*) FROM `{tableName}`;")
        dataRecords = self.cursor.fetchall()
        return int(dataRecords[0][0])

    def getAvg(self, tableName, itemName):
        self.cursor.execute(f"SELECT avg({itemName}) FROM `{tableName}`;")
        dataRecords = self.cursor.fetchall()
        return float(dataRecords[0][0])

    def getColumnSum(self, tableName, itemName):
        self.cursor.execute(f"SELECT sum({itemName}) FROM `{tableName}`;")
        dataRecords = self.cursor.fetchall()
        return float(dataRecords[0][0])

    def getColumnMax(self, tableName, itemName):
        self.cursor.execute(f"SELECT max({itemName}) FROM `{tableName}`;")
        dataRecords = self.cursor.fetchall()
        return float(dataRecords[0][0])

    def getColumnMin(self, tableName, itemName):
        self.cursor.execute(f"SELECT min({itemName}) FROM `{tableName}`;")
        dataRecords = self.cursor.fetchall()
        return float(dataRecords[0][0])

    def disconnect(self):
        self.cursor.close
        self.connection.close()
        print(f"Disconnected from server")

    def createTable(self, tableName, items : dict):
        try: 
            inputString = ""
            counter = 1
            for i in items:
                if counter == len(items):
                    inputString += f"`{i}` {items[i]}"
                    
                    
                else: 
                    inputString += f"`{i}` {items[i]}, "
                    counter += 1
            
            print(f"CREATE TABLE `{tableName}`({inputString});")
            self.cursor.execute(f"CREATE TABLE `{tableName}`({inputString});")
        except:
            print(f"Error: Failed to execute CREATE TABLE `{tableName}`({inputString});")
            
    def assignPrimaryKey(self, tableName, columnName):
        try:
            self.cursor.execute(f"ALTER TABLE `{tableName}` ADD PRIMARY KEY ({columnName})")
            self.connection.commit()
            print(f"Assigned Primary Key `{columnName}` for Table `{tableName}` successfully")
        except:
            print("Error")


    # {TABLEname : Column}
    def assignForeignKey(self, target : dict, referenceTo : dict, method: str):
        if method.upper() != "CASCADE" or method.upper() != "NULL":
            print("Error: Method parameter must be either \"NULL\" or \"CASCADE\"")
        else:
            try: 
                if method.upper() != "CASCADE":
                    self.cursor.execute(f"ALTER TABLE `{target[0]}` ADD FOREIGN KEY(`{target[1]}`) REFERENCES `{referenceTo[0]}`(`{referenceTo[1]}`) ON DELETE CASCADE;")
                    self.connection.commit()

                elif method.upper() != "NULL": 
                    self.cursor.execute(f"ALTER TABLE `{target[0]}` ADD FOREIGN KEY(`{target[1]}`) REFERENCES `{referenceTo[0]}`(`{referenceTo[1]}`) ON DELETE SET NULL;")
                    self.connection.commit()
                else: 
                    print("Error: Method parameter must be either \"NULL\" or \"CASCADE\"")
            except: 
                print("Error: Failed to assign foregin key")

    def addData(self, tableName, dataArray):
        try:
            inputData = ""
            count = 1
            for i in dataArray: 
                if type(i) is str: 
                    i = f'"{i}"'
                if count != len(dataArray):
                    inputData += f"{i}, "
                else:
                    inputData += f"{i}"
                count += 1
            self.cursor.execute(f"INSERT INTO `{tableName}` VALUES({inputData})")
            self.connection.commit()
        except IntegrityError as ie: 
            print(f"Error: {ie}")
        except DatabaseError as ie:
            print(f"Error: {ie}")
        except:
            print(f"Error: failed to execute INSERT INTO `{tableName}` VALUES({inputData})")

    def deleteData(self, tableName, targetHeader, targetValue):
        try: 
            self.cursor.execute(f"DELETE FROM `{tableName}` WHERE `{targetHeader}` = {targetValue}")
            self.connection.commit()
        except:
            print(f"Error: Failed to execute DELETE FROM `{tableName}` WHERE `{targetHeader}` = {targetValue}")

    def updateVariable(self, tableName, targetVariable : dict, newVariable : dict):
        try:
            for i in newVariable:
                newColumn = i 
                newVar = self.checkString(newVariable[i])
            for j in targetVariable:
                targetColumn = j
                targetVar = self.checkString(targetVariable[j])
            self.cursor.execute(f"UPDATE `{tableName}` SET `{newColumn}` = {newVar} WHERE `{targetColumn}` = {targetVar}")
        except:
            print(f"Error: Failed to execute UPDATE `{tableName}` SET `{newColumn}` = {newVar} WHERE `{targetColumn}` = {targetVar}")

    def deleteTable(self, tableName):
        try:
            self.cursor.execute(f"DROP TABLE `{tableName}`")
            print(f"Deleted table {tableName} successfully")
        except: 
            print(f"Failed to delete table {tableName}") 
            
        


