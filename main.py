from kivy.app import App
from kivy.uix.widget import Widget
from kivy.uix.gridlayout import GridLayout
from kivy.uix.button import Button
from kivy.uix.label import Label
from kivy.uix.screenmanager import ScreenManager, Screen
from kivy.lang import Builder
from kivy.uix.popup import Popup
from kivy.factory import Factory
import sqlite3


class MainPage(Screen):
    pass      

class Income(Screen):
    
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        """The code above uses the constructor __init__ to initiate set up
         with the front and back end.
           It also preps keyword arguments (such as self.ids etc) """


    def add_income(self):
        wage = self.ids.Monthly_wage.text
        try:
            amount = float(wage)
            self.db.add_income(amount, "Monthly Wage")
            self.ids.Monthly_wage.text = ""
            print(f'{amount}' " added successfully!")
        except ValueError:
            print("Invalid entry! ")

            """This works with the monthly_wage text input in the kv 
                file to save the amount entered to the database
                while also error checking with try, except"""

    def Delete_Confirm_Popup(self):
        popup = Factory.DeleteConfirm()
        popup.open()
    """this uses the built in popup function to give the user a pop up box 
        which asks them to confirm their choice to delete"""
    
    def del_last(self):
        self.db.cursor.execute("DELETE FROM income WHERE id = (SELECT MAX(id) FROM income)")
        self.db.conn.commit()
        print("Previous input successfully removed ")
        #TO DO, save last input to a variable and show it in print statement to see what was deleted
       
        """This uses the cursor to go to the max id from the database
            which is the previous input, and remove it"""
    
    def show_income(self):
        popup = Factory.IncomePopup()
        income_grid = popup.ids.income_grid
        self.db.cursor.execute("SELECT id, amount FROM income")
        rows = self.db.cursor.fetchall()

        if not rows:
            income_grid.add_widget(Label(text='No data'))
            income_grid.add_widget(Label(text=''))
    
        else:
            for index, row in enumerate(rows, start=1):
                income_grid.add_widget(Label(text=str(index)))
                income_grid.add_widget(Label(text=str(row[1])))

        """this uses popup to show the user the income table with all their input data. 
            it also uses if and else to first check if data exists in the table and then 
            to check which data to print to the screen."""

        popup.open()

class Bills(Screen):
    
    def __init__(self, **kwargs):
        super().__init__(**kwargs)

    def add_bills(self):
        bill = self.ids.Bill_amount.text
        bill_type = self.ids.Bill_type.text
        try:
            amount = float(bill)
            billtype = str(bill_type)
            self.db.add_bills(amount, bill_type)
            self.ids.Bill_amount.text = ""
            self.ids.Bill_type.text = ""
            print(f"{amount} for {billtype} added successfully!")
        except ValueError:
            print("Invalid entry! ")
    #TO DO the values can be submitted with only a bill amount, need to make it so it wont be accepted unless both fields have valid inputs
    """saves the bill amount and type from the kv file into variables to 
        be used in the py file, error checks with try and except."""
    
    def Delete_Confirm_Popup(self):
        popup = Factory.DeleteConfirmBills()
        popup.open()

    def del_last(self):
        self.db.cursor.execute("DELETE FROM bills WHERE id = (SELECT MAX(id) FROM bills)")
        self.db.conn.commit()
        print("Previous input successfully removed ")


    def show_bills(self):
        popup = Factory.BillsPopup()
        bills_grid = popup.ids.bills_grid
        self.db.cursor.execute("SELECT id, amount, source FROM bills")
        rows = self.db.cursor.fetchall()

        if not rows:
            bills_grid.add_widget(Label(text='No data'))
            bills_grid.add_widget(Label(text=''))
    
        else:
            for index, row in enumerate(rows, start=1):
                amount = row[1]
                source = row[2]
                bills_grid.add_widget(Label(text=str(index)))
                bills_grid.add_widget(Label(text=str(source)))
                bills_grid.add_widget(Label(text=str(amount)))

        popup.open()


class Spending(Screen):
    
    def __init__(self, **kwargs):
        super().__init__(**kwargs)

    def add_spending(self):
        spending = self.ids.spending.text
        
        try:
            amount = float(spending)
            self.db.add_spending(amount, 'spending')
            self.ids.spending.text = ""
            print(f"{amount} added successfully!")
        except ValueError:
            print("Invalid entry! ")

    def del_last(self):
        self.db.cursor.execute("DELETE FROM spending WHERE id = (SELECT MAX(id) FROM spending)")
        self.db.conn.commit()
        print("Previous input successfully removed ")

    def Delete_Confirm_Popup(self):
        popup = Factory.DeleteConfirmSpending()
        popup.open()

    def show_spending(self):
        popup = Factory.SpendingPopup()
        spending_grid = popup.ids.spending_grid
        self.db.cursor.execute("SELECT id, amount FROM spending")
        rows = self.db.cursor.fetchall()

        if not rows:
            spending_grid.add_widget(Label(text='No data'))
            spending_grid.add_widget(Label(text=''))
    
        else:
            for index, row in enumerate(rows, start=1):
                spending_grid.add_widget(Label(text=str(index)))
                spending_grid.add_widget(Label(text=str(row[1])))

        popup.open()

class Database:
    def __init__(self, db_name="bapp.db"):
        self.conn = sqlite3.connect(db_name)
        self.cursor = self.conn.cursor()
        self.create_table_income()
        self.create_table_bills()
        self.create_table_spending()
    """initialise the db, set name to bapp.db, create a connection to the db and create a cursor for interaction 
        with the db then call the create table functions to check if tables exist
        and create them if they dont exist."""
    
    def create_table_income(self):
        self.cursor.execute("""
        CREATE TABLE IF NOT EXISTS income (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            amount REAL,
            source TEXT
            )

        """)
        self.conn.commit()

    def add_income(self, amount, source):
        self.cursor.execute('INSERT INTO income (amount, source) VALUES (?, ?)', (amount, source))
        self.conn.commit()

    def create_table_bills(self):
        self.cursor.execute("""
        CREATE TABLE IF NOT EXISTS bills (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            amount REAL,
            source TEXT
            )

        """)
        self.conn.commit()

    def add_bills(self, amount, source):
        self.cursor.execute('INSERT INTO bills (amount, source) VALUES (?, ?)', (amount, source))
        self.conn.commit()

    def create_table_spending(self):
        self.cursor.execute("""
        CREATE TABLE IF NOT EXISTS spending (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            amount REAL,
            source TEXT
            )

        """)
        self.conn.commit()

    def add_spending(self, amount, source):
        self.cursor.execute('INSERT INTO spending (amount, source) VALUES (?, ?)', (amount, source))
        self.conn.commit()


    def get_all_income(self):
        self.cursor.execute('SELECT * FROM income')
        return self.cursor.fetchall()
    
    def get_total(self, table_name):
        self.cursor.execute(f"SELECT SUM(amount) FROM {table_name}")
        result = self.cursor.fetchone()[0]
        return result if result else 0.0

    def close(self):
        self.conn.close()

        """above are just further functions used to interact with the database, 
        used when the user enters values that need to be inserted to the db or when 
            the user wants to query to retrieve data from the db. """

class Totals(Screen):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)

    def update_totals(self):
        income_total = self.db.get_total('income')
        bills_total = self.db.get_total('bills')
        spending_total = self.db.get_total('spending')
        money_left = income_total - (bills_total + spending_total)

        self.ids.total_income.text = f"Total Income: ${income_total:.2f}"
        self.ids.total_bills.text = f"Total Bills: ${bills_total:.2f}"
        self.ids.total_spending.text = f"Total Spending: ${spending_total:.2f}"
        self.ids.money_left.text = f"Money Left: ${money_left:.2f}"
        
        """function to do the maths of the totals using income bills 
        and spending, leaving whats left shown on the totals page .2f is used
        to show output to 2 decimal places."""

class thelabapp(App): 
    def build(self):

        """here we will create the screens for transition 
        to different pages inside the app using screen manager"""

        self.db = Database()
        self.screen_manager = ScreenManager()

        self.MainPage = MainPage()
        screen = Screen(name="Main")
        screen.add_widget(self.MainPage)
        self.screen_manager.add_widget(screen)

        self.Income = Income(name="Income")
        self.Income.db = self.db
        self.screen_manager.add_widget(self.Income)

        self.Bills = Bills(name="Bills")
        self.Bills.db = self.db
        self.screen_manager.add_widget(self.Bills)

        self.Spending = Spending(name="Spending")
        self.Spending.db = self.db
        self.screen_manager.add_widget(self.Spending)

        self.Totals = Totals(name="Totals")
        self.Totals.db = self.db
        self.screen_manager.add_widget(self.Totals)



        return self.screen_manager


thelabapp().run()