from mySQL_module import mySQLutils

def main():
    db = mySQLutils()
    
    # Connect to MySQL Server
    print("=== MySQL Connection ===")
    host = input("Host (default: localhost): ") or "localhost"
    port = input("Port (default: 3306): ") or "3306"
    user = input("Username: ")
    password = input("Password: ")
    db.connect(host, port, user, password)
    
    while True:
        print("\n=== Main Menu ===")
        print("1. Database Operations")
        print("2. Table Operations")
        print("3. Data Operations")
        print("4. View Data")
        print("5. Disconnect & Exit")
        
        choice = input("Choose option (1-5): ")
        
        if choice == '1':
            # Database operations submenu
            print("\n--- Database Operations ---")
            print("1. Show Databases")
            print("2. Create Database")
            print("3. Delete Database")
            print("4. Select Database")
            
            db_choice = input("Choose option (1-4): ")
            
            if db_choice == '1':
                db.showDatabases()
            elif db_choice == '2':
                db_name = input("Enter database name to create: ")
                db.createDatabase(db_name)
            elif db_choice == '3':
                db_name = input("Enter database name to delete: ")
                db.deleteDatabase(db_name)
            elif db_choice == '4':
                db_name = input("Enter database name to use: ")
                db.useDatabase(db_name)
                
        elif choice == '2':
            # Table operations submenu
            if not db.getCurrentDB():
                print("Please select a database first!")
                continue
                
            print("\n--- Table Operations ---")
            print("1. Show Tables")
            print("2. Create Table")
            print("3. Delete Table")
            print("4. Describe Table")
            
            table_choice = input("Choose option (1-4): ")
            
            if table_choice == '1':
                db.showTableList()
            elif table_choice == '2':
                table_name = input("Enter table name: ")
                columns = {}
                while True:
                    col_name = input("Column name (or 'done' to finish): ")
                    if col_name.lower() == 'done':
                        break
                    col_type = input(f"Type for {col_name} (e.g., VARCHAR(255)): ")
                    columns[col_name] = col_type
                db.createTable(table_name, columns)
            elif table_choice == '3':
                table_name = input("Enter table name to delete: ")
                db.deleteTable(table_name)
            elif table_choice == '4':
                table_name = input("Enter table name to describe: ")
                db.describeTable(table_name)
                
        elif choice == '3':
            # Data operations submenu
            if not db.getCurrentDB():
                print("Please select a database first!")
                continue
                
            print("\n--- Data Operations ---")
            print("1. Add Data")
            print("2. Delete Data")
            print("3. Update Data")
            
            data_choice = input("Choose option (1-3): ")
            table_name = input("Enter table name: ")
            
            if data_choice == '1':
                data = input("Enter data as comma-separated values: ").split(',')
                db.addData(table_name, data)
            elif data_choice == '2':
                column = input("Enter target column: ")
                value = input("Enter target value: ")
                db.deleteData(table_name, column, value)
            elif data_choice == '3':
                target_col = input("Enter target column: ")
                target_val = input("Enter target value: ")
                new_col = input("Enter new column: ")
                new_val = input("Enter new value: ")
                db.updateVariable(table_name, {target_col: target_val}, {new_col: new_val})
                
        elif choice == '4':
            # View data submenu
            if not db.getCurrentDB():
                print("Please select a database first!")
                continue
                
            print("\n--- View Data ---")
            print("1. Show Table")
            print("2. Search Data")
            
            view_choice = input("Choose option (1-2): ")
            table_name = input("Enter table name: ")
            
            if view_choice == '1':
                db.showTable(table_name)
            elif view_choice == '2':
                column = input("Enter column to search: ")
                keyword = input("Enter search keyword: ")
                db.findKey(table_name, column, keyword)
                
        elif choice == '5':
            db.disconnect()
            print("Goodbye!")
            break
            
        else:
            print("Invalid choice! Please try again.")

if __name__ == "__main__":
    main()