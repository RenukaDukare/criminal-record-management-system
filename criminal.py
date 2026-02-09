from tkinter import *
from PIL import Image, ImageTk
from tkinter import ttk
import mysql.connector as connector
from tkinter import messagebox
from tkcalendar import DateEntry
from db_config import DB_CONFIG

def main():

    root = Tk()

    # == VARIABLES FOR CRIMINAL RECORDS TABLE ==
    var_CaseID=IntVar()
    var_Criminal_Name=StringVar()
    var_Arrest_Date=StringVar()
    var_Address=StringVar()
    var_Occupation=StringVar()
    var_Criminal_No=StringVar()
    var_Nick_Name=StringVar()
    var_Date_of_Crime=StringVar()
    var_Age=IntVar()
    var_Birth_Mark=StringVar()
    var_Criminal_Type=StringVar()
    var_Father_Name=StringVar()
    var_Gender=StringVar()
    var_Most_Wanted=StringVar()

    # == NEW VARIABLES FOR CRIME DETAILS TABLE ==
    var_Section_Applied=StringVar()
    var_Police_Station=StringVar()
    var_Crime_Place=StringVar()
    var_Victim_Name=StringVar()
    var_Crime_Details_Text=StringVar()


    # ===================================================
    #   FUNCTION DEFINITIONS (Moved to the top to fix NameError)
    # ===================================================

    def add_data():
        # Get data from Criminal Records fields
        cr_id = int(var_CaseID.get())
        cr_name = var_Criminal_Name.get()
        cr_type = var_Criminal_Type.get()
        cr_arrestdate = var_Arrest_Date.get()
        cr_address = var_Address.get()
        cr_occupation = var_Occupation.get()
        cr_number = var_Criminal_No.get()
        cr_nickname = var_Nick_Name.get()
        cr_crimedate = var_Date_of_Crime.get()
        cr_age = var_Age.get()
        cr_birthmark = var_Birth_Mark.get()
        cr_father = var_Father_Name.get()
        cr_gender = var_Gender.get()
        cr_wanted = var_Most_Wanted.get()

        # Get data from NEW Crime Details fields
        crime_section = var_Section_Applied.get()
        crime_station = var_Police_Station.get()
        crime_place = var_Crime_Place.get()
        crime_victim = var_Victim_Name.get()
        crime_details_txt = var_Crime_Details_Text.get()

        try:
            conn = connector.connect(**DB_CONFIG)
            my_cursor = conn.cursor()

            # --- 1. INSERT INTO criminal_records TABLE ---
            my_cursor.execute('''
                INSERT INTO criminal_records (
                    VAR_CASEID, VAR_CRIMINAL_NAME, VAR_CRIMINAL_TYPE, VAR_ARREST_DATE, VAR_ADDRESS,
                    VAR_OCCUPATION, VAR_CRIMINAL_NO, VAR_NICK_NAME, VAR_DATE_OF_CRIME, VAR_AGE,
                    VAR_BIRTH_MARK, VAR_FATHER_NAME, VAR_GENDER, VAR_MOST_WANTED
                ) VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
            ''', (cr_id, cr_name, cr_type, cr_arrestdate, cr_address, cr_occupation, cr_number,
                cr_nickname, cr_crimedate, cr_age, cr_birthmark, cr_father, cr_gender, cr_wanted))

            # --- 2. INSERT INTO NEW crime_details TABLE ---
            # NOTE: You must ensure this table exists in your MySQL database!
            my_cursor.execute('''
                INSERT INTO crime_details (
                    VAR_CASEID, VAR_SECTION_APPLIED, VAR_POLICE_STATION, VAR_CRIME_PLACE,
                    VAR_VICTIM_NAME, VAR_CRIME_DETAILS
                ) VALUES (%s, %s, %s, %s, %s, %s)
            ''', (cr_id, crime_section, crime_station, crime_place, crime_victim, crime_details_txt))


            conn.commit()
            conn.close()
            messagebox.showinfo('Success', 'Criminal and Crime records saved successfully!')
            fetch_data() # Refresh table

        except Exception as es:
            messagebox.showerror('Error', f"Database Error: {es}\nCheck both tables in MySQL.")


    def update_data():
        # Get data from all fields
        cr_id = int(var_CaseID.get())
        cr_name = var_Criminal_Name.get()
        cr_arrestdate = var_Arrest_Date.get()
        cr_address = var_Address.get()
        cr_occupation = var_Occupation.get()
        cr_number = var_Criminal_No.get()
        cr_nickname = var_Nick_Name.get()
        cr_crimedate = var_Date_of_Crime.get()
        cr_age = var_Age.get()
        cr_birthmark = var_Birth_Mark.get()
        cr_type = var_Criminal_Type.get()
        cr_father = var_Father_Name.get()
        cr_gender = var_Gender.get()
        cr_wanted = var_Most_Wanted.get()

        crime_section = var_Section_Applied.get()
        crime_station = var_Police_Station.get()
        crime_place = var_Crime_Place.get()
        crime_victim = var_Victim_Name.get()
        crime_details_txt = var_Crime_Details_Text.get()

        try:
            conn = connector.connect(**DB_CONFIG)
            my_cursor = conn.cursor()

            # --- 1. UPDATE criminal_records TABLE ---
            sql_update_criminal = """
            UPDATE criminal_records
            SET
                VAR_CRIMINAL_NAME = %s, VAR_ARREST_DATE = %s, VAR_ADDRESS = %s, VAR_OCCUPATION = %s,
                VAR_CRIMINAL_NO = %s, VAR_NICK_NAME = %s, VAR_DATE_OF_CRIME = %s, VAR_AGE = %s,
                VAR_BIRTH_MARK = %s, VAR_CRIMINAL_TYPE = %s, VAR_FATHER_NAME = %s, VAR_GENDER = %s,
                VAR_MOST_WANTED = %s
            WHERE VAR_CASEID = %s
            """
            my_cursor.execute(sql_update_criminal, (
                cr_name, cr_arrestdate, cr_address, cr_occupation, cr_number, cr_nickname, cr_crimedate,
                cr_age, cr_birthmark, cr_type, cr_father, cr_gender, cr_wanted, cr_id
            ))

            # --- 2. UPDATE crime_details TABLE ---
            sql_update_crime = """
            UPDATE crime_details
            SET
                VAR_SECTION_APPLIED = %s, VAR_POLICE_STATION = %s, VAR_CRIME_PLACE = %s,
                VAR_VICTIM_NAME = %s, VAR_CRIME_DETAILS = %s
            WHERE VAR_CASEID = %s
            """
            my_cursor.execute(sql_update_crime, (
                crime_section, crime_station, crime_place, crime_victim, crime_details_txt, cr_id
            ))

            conn.commit()
            conn.close()

            messagebox.showinfo('success', 'Criminal and Crime details updated successfully')
            fetch_data() # Refresh table

        except Exception as es:
            messagebox.showinfo('error', f"Database Error: {es}")


    def delete_data():
        cr_id = int(var_CaseID.get())
        try:
            conn = connector.connect(**DB_CONFIG)
            my_cursor = conn.cursor()

            # Deleting from crime_details first is crucial if VAR_CASEID is a Foreign Key
            my_cursor.execute("DELETE FROM crime_details WHERE VAR_CASEID = %s", (cr_id,))
            my_cursor.execute("DELETE FROM criminal_records WHERE VAR_CASEID = %s", (cr_id,))

            conn.commit()
            conn.close()

            messagebox.showinfo('success', f'Record for Case ID {cr_id} has been deleted successfully')
            clear_fields()
            fetch_data() # Refresh table

        except Exception as es:
            messagebox.showinfo('error', f"Database Error: {es}")


    def clear_fields():
        # Clear Criminal Records variables
        var_CaseID.set(0)
        var_Criminal_Name.set("")
        var_Arrest_Date.set("")
        var_Address.set("")
        var_Occupation.set("")
        var_Criminal_No.set("")
        var_Nick_Name.set("")
        var_Date_of_Crime.set("")
        var_Age.set(18)  # Set Spinbox to start value
        var_Birth_Mark.set("")
        var_Criminal_Type.set("")
        var_Father_Name.set("")
        var_Gender.set("")
        var_Most_Wanted.set("")

        # Clear NEW Crime Details variables
        var_Section_Applied.set("")
        var_Police_Station.set("")
        var_Crime_Place.set("")
        var_Victim_Name.set("")
        var_Crime_Details_Text.set("")


    def fetch_data():
        # This function only loads data from the main criminal_records table
        try:
            conn = connector.connect(**DB_CONFIG)
            my_cursor = conn.cursor()
            my_cursor.execute("SELECT * FROM criminal_records")
            rows = my_cursor.fetchall()
            if len(rows) != 0:
                criminal_table.delete(*criminal_table.get_children())
                for row in rows:
                    criminal_table.insert('', END, values=row)
            conn.close()
        except Exception as es:
            messagebox.showerror("Error", str(es))

    def get_cursor(event):
        cursor_row = criminal_table.focus()
        content = criminal_table.item(cursor_row)
        row = content['values']

        if row:
            # Load data into Criminal Records fields
            var_CaseID.set(row[0])
            var_Criminal_Name.set(row[1])
            var_Criminal_Type.set(row[2])
            var_Arrest_Date.set(row[3])
            var_Address.set(row[4])
            var_Occupation.set(row[5])
            var_Criminal_No.set(row[6])
            var_Nick_Name.set(row[7])
            var_Date_of_Crime.set(row[8])
            var_Age.set(row[9])
            var_Birth_Mark.set(row[10])
            var_Father_Name.set(row[11])
            var_Gender.set(row[12])
            var_Most_Wanted.set(row[13])

            # Load data from crime_details table using the CaseID
            try:
                conn = connector.connect(**DB_CONFIG)
                my_cursor = conn.cursor()
                my_cursor.execute("SELECT VAR_SECTION_APPLIED, VAR_POLICE_STATION, VAR_CRIME_PLACE, VAR_VICTIM_NAME, VAR_CRIME_DETAILS FROM crime_details WHERE VAR_CASEID=%s", (row[0],))
                crime_row = my_cursor.fetchone()
                conn.close()

                if crime_row:
                    var_Section_Applied.set(crime_row[0])
                    var_Police_Station.set(crime_row[1])
                    var_Crime_Place.set(crime_row[2])
                    var_Victim_Name.set(crime_row[3])
                    var_Crime_Details_Text.set(crime_row[4])
                else:
                    # Clear crime details if no match is found
                    var_Section_Applied.set("")
                    var_Police_Station.set("")
                    var_Crime_Place.set("")
                    var_Victim_Name.set("")
                    var_Crime_Details_Text.set("")

            except Exception as es:
                messagebox.showerror("DB Error", f"Could not fetch crime details: {es}")


    def search_data():
        search_by = Clicked.get()
        search_txt = caseentry_search.get()

        if search_by == "Select Option":
            messagebox.showerror("Error", "Please select a search criteria")
            return

        column_map = {
            "CaseId": "VAR_CASEID",
            "Criminal_No": "VAR_CRIMINAL_NO"
        }

        try:
            conn = connector.connect(**DB_CONFIG)
            my_cursor = conn.cursor()
            # Searching only in the main criminal_records table
            query = f"SELECT * FROM criminal_records WHERE {column_map[search_by]} LIKE %s"
            my_cursor.execute(query, ('%' + search_txt + '%',))
            rows = my_cursor.fetchall()

            if len(rows) != 0:
                criminal_table.delete(*criminal_table.get_children())
                for row in rows:
                    criminal_table.insert('', END, values=row)
            else:
                messagebox.showinfo("Info", "No records found")
            conn.close()
        except Exception as es:
            messagebox.showerror("Error", str(es))


    # ===================================================
    #   GUI LAYOUT (Modified to include Crime Details Frame)
    # ===================================================

    #window
    root.title('Criminal Records Management System')
    root.geometry("1350x700")

    lbl_title=Label(root,text="CRIMINAL RECORDS MANAGEMENT SYSTEM", font=('times new roman', 30,"bold"),bg='black',fg='gold')
    lbl_title.place(x=0,y=0,width=1350,height=50)

    #main frame
    main_frame=Frame(root,bd=2,relief=RIDGE,bg="white")
    main_frame.place(x=10,y=55,width=1330,height=600)

    # --- 1. CRIMINAL PERSONAL INFORMATION FRAME (LEFT) ---
    upper_frame=LabelFrame(main_frame,bd=2,relief=RIDGE,text='Criminal Personal Information',font=('times new roman', 11,"bold"),fg='red')
    upper_frame.place(x=8,y=10,width=830,height=250)

    # --- 2. CRIME DETAILS FRAME (RIGHT) ---
    crime_frame=LabelFrame(main_frame,bd=2,relief=RIDGE,text='Crime Details',font=('times new roman', 11,"bold"),fg='red')
    crime_frame.place(x=845,y=10,width=475,height=250)
    
    # --- IMAGE (Placeholder if needed, position adjusted) ---
    try:
        image = Image.open('D:\B.E\V SEM\DBMS\policelogo2.jpg')
        photo = ImageTk.PhotoImage(image)
        # Placeholder for image, note: it may cover a part of the crime_details frame
       
    except:
        pass # Ignore image error for now

    # ===================================================
    #   UPPER FRAME (Personal Info) WIDGETS
    # ===================================================
    
    #caseid
    caseid=Label(upper_frame,text='Case ID :',font=('arial',10,'bold'),fg='black')
    caseid.grid(row=0,column=0,padx=2,sticky=W)
    caseentry=Entry(upper_frame,textvariable=var_CaseID,width=22,font=('arial',10,'bold'),fg='black')
    caseentry.grid(row=0,column=1,padx=2,sticky=W)

    #criminalno
    criminalno=Label(upper_frame,text='Criminal NO :',font=('arial',10,'bold'),fg='black')
    criminalno.grid(row=0,column=2,padx=2,sticky=W,pady=7)
    criminalno_entry=Entry(upper_frame,textvariable=var_Criminal_No,width=22,font=('arial',10,'bold'),fg='black')
    criminalno_entry.grid(row=0,column=3,padx=2,sticky=W,pady=7)

    #criminaltype
    criminaltype=Label(upper_frame,text='Criminal Type :',font=('arial',10,'bold'),fg='black')
    criminaltype.grid(row=0,column=4,padx=2,sticky=W,pady=7)
    criminaltype_entry=Entry(upper_frame,textvariable=var_Criminal_Type,width=22,font=('arial',10,'bold'),fg='black')
    criminaltype_entry.grid(row=0,column=5,padx=2,sticky=W,pady=7)

    #criminalname
    criminalname=Label(upper_frame,text='Criminal Name :',font=('arial',10,'bold'),fg='black')
    criminalname.grid(row=1,column=0,padx=2,sticky=W,pady=7)
    criminalname_entry=Entry(upper_frame,textvariable=var_Criminal_Name,width=22,font=('arial',10,'bold'),fg='black')
    criminalname_entry.grid(row=1,column=1,padx=2,sticky=W,pady=7)

    #nickname
    nickname=Label(upper_frame,text='Nick Name :',font=('arial',10,'bold'),fg='black')
    nickname.grid(row=1,column=2,padx=2,sticky=W,pady=7)
    nickname_entry=Entry(upper_frame,textvariable=var_Nick_Name,width=22,font=('arial',10,'bold'),fg='black')
    nickname_entry.grid(row=1,column=3,padx=2,sticky=W,pady=7)

    #fathername
    fathername=Label(upper_frame,text='Father Name :',font=('arial',10,'bold'),fg='black')
    fathername.grid(row=1,column=4,padx=2,sticky=W,pady=7)
    fathername_entry=Entry(upper_frame,textvariable=var_Father_Name,width=22,font=('arial',10,'bold'),fg='black')
    fathername_entry.grid(row=1,column=5,padx=2,sticky=W,pady=7)

    #arrestdate
    arrestdate_lbl=Label(upper_frame,text='Arrest Date:',font=('arial',10,'bold'),fg='black')
    arrestdate_lbl.grid(row=2,column=0,padx=2,sticky=W,pady=7)
    arrestdate_entry=DateEntry(upper_frame,textvariable=var_Arrest_Date,width=20,font=('arial',10,'bold'),fg='black', selectmode='day', date_pattern='yyyy-mm-dd')
    arrestdate_entry.grid(row=2,column=1,padx=2,sticky=W,pady=7)

    #date of crime
    dateofcrime=Label(upper_frame,text='Date Of Crime:',font=('arial',10,'bold'),fg='black')
    dateofcrime.grid(row=2,column=2,padx=2,sticky=W,pady=7)
    dateofcrime_entry=DateEntry(upper_frame,textvariable=var_Date_of_Crime,width=20,font=('arial',10,'bold'),fg='black', selectmode='day', date_pattern='yyyy-mm-dd')
    dateofcrime_entry.grid(row=2,column=3,padx=2,sticky=W,pady=7)

    #gender
    gender=Label(upper_frame,text='Gender :',font=('arial',10,'bold'),fg='black')
    gender.grid(row=2,column=4,padx=2,sticky=W,pady=7)
    radio_button_gender=Frame(upper_frame,bd=2,relief=RIDGE,bg='white')
    radio_button_gender.place(x=648,y=80,width=159,height=25)
    male=Radiobutton(radio_button_gender,variable=var_Gender,text='male',value='male',font=('arial',10,'bold'),bg='white')
    male.place(x=7,y=4,width=50,height=15)
    female=Radiobutton(radio_button_gender,variable=var_Gender,text='female',value='female',font=('arial',10,'bold'),bg='white')
    female.place(x=70,y=4,width=65,height=15)

    #address
    address=Label(upper_frame,text='Address :',font=('arial',10,'bold'),fg='black')
    address.grid(row=3,column=0,padx=2,sticky=W,pady=7)
    address_entry=Entry(upper_frame,textvariable=var_Address,width=22,font=('arial',10,'bold'),fg='black')
    address_entry.grid(row=3,column=1,padx=2,sticky=W,pady=7)

    #age (SPINBOX)
    age_lbl=Label(upper_frame,text='Age:',font=('arial',10,'bold'),fg='black')
    age_lbl.grid(row=3,column=2,padx=2,sticky=W,pady=7)
    age_entry=Spinbox(upper_frame,textvariable=var_Age, from_=18, to=100, width=20,font=('arial',10,'bold'),fg='black')
    age_entry.grid(row=3,column=3,padx=2,sticky=W,pady=7)

    #mostwanted
    mostwanted=Label(upper_frame,text='Most Wanted:',font=('arial',10,'bold'),fg='black')
    mostwanted.grid(row=3,column=4,padx=2,sticky=W,pady=7)
    wanted_button_wanted=Frame(upper_frame,bd=2,relief=RIDGE,bg='white')
    wanted_button_wanted.place(x=648,y=115,width=160,height=23)
    wanted=Radiobutton(wanted_button_wanted,variable=var_Most_Wanted,text='Yes',value='wanted',font=('arial',10,'bold'),bg='white')
    wanted.place(x=0,y=4,width=60,height=15)
    unwanted=Radiobutton(wanted_button_wanted,variable=var_Most_Wanted,text='No',value='unwanted',font=('arial',10,'bold'),bg='white')
    unwanted.place(x=55,y=4,width=70,height=15)

    #occupation
    occupation=Label(upper_frame,text='Occupation :',font=('arial',10,'bold'),fg='black')
    occupation.grid(row=4,column=0,padx=2,sticky=W,pady=7)
    occupation_entry=Entry(upper_frame,textvariable=var_Occupation,width=22,font=('arial',10,'bold'),fg='black')
    occupation_entry.grid(row=4,column=1,padx=2,sticky=W,pady=7)

    #birthmark
    birthmark=Label(upper_frame,text='Birth Mark :',font=('arial',10,'bold'),fg='black')
    birthmark.grid(row=4,column=2,padx=2,sticky=W,pady=7)
    birthmark_entry=Entry(upper_frame,textvariable=var_Birth_Mark,width=22,font=('arial',10,'bold'),fg='black')
    birthmark_entry.grid(row=4,column=3,padx=2,sticky=W,pady=7)


    # ===================================================
    #   CRIME DETAILS FRAME WIDGETS (NEW)
    # ===================================================

    #section applied
    section_lbl=Label(crime_frame,text='Section Applied:',font=('arial',10,'bold'),fg='black')
    section_lbl.grid(row=0,column=0,padx=2,sticky=W,pady=7)
    section_entry=Entry(crime_frame,textvariable=var_Section_Applied,width=22,font=('arial',10,'bold'),fg='black')
    section_entry.grid(row=0,column=1,padx=2,sticky=W,pady=7)

    #police station
    station_lbl=Label(crime_frame,text='Police Station:',font=('arial',10,'bold'),fg='black')
    station_lbl.grid(row=1,column=0,padx=2,sticky=W,pady=7)
    station_entry=Entry(crime_frame,textvariable=var_Police_Station,width=22,font=('arial',10,'bold'),fg='black')
    station_entry.grid(row=1,column=1,padx=2,sticky=W,pady=7)

    #crime place
    place_lbl=Label(crime_frame,text='Crime Place:',font=('arial',10,'bold'),fg='black')
    place_lbl.grid(row=2,column=0,padx=2,sticky=W,pady=7)
    place_entry=Entry(crime_frame,textvariable=var_Crime_Place,width=22,font=('arial',10,'bold'),fg='black')
    place_entry.grid(row=2,column=1,padx=2,sticky=W,pady=7)

    #victim name
    victim_lbl=Label(crime_frame,text='Victim Name:',font=('arial',10,'bold'),fg='black')
    victim_lbl.grid(row=3,column=0,padx=2,sticky=W,pady=7)
    victim_entry=Entry(crime_frame,textvariable=var_Victim_Name,width=22,font=('arial',10,'bold'),fg='black')
    victim_entry.grid(row=3,column=1,padx=2,sticky=W,pady=7)

    #crime details
    details_lbl=Label(crime_frame,text='Crime Details:',font=('arial',10,'bold'),fg='black')
    details_lbl.grid(row=4,column=0,padx=2,sticky=W,pady=7)
    details_entry=Entry(crime_frame,textvariable=var_Crime_Details_Text,width=22,font=('arial',10,'bold'),fg='black')
    details_entry.grid(row=4,column=1,padx=2,sticky=W,pady=7)


    # ===================================================
    #   BUTTON FRAME
    # ===================================================

    #button frame
    btn_frame=Frame(upper_frame,bd=2,relief=RIDGE)
    btn_frame.place(x=0,y=178,width=820,height=50)

    #save buttond
    btn_add=Button(btn_frame,command=add_data,text='Save Record',font=('arial',13,'bold'),bg='blue',fg='white')
    btn_add.place(x=10,y=8,width=180,height=30)

    #update button
    btn_update=Button(btn_frame,command=update_data,text='Update',font=('arial',13,'bold'),bg='blue',fg='white')
    btn_update.place(x=200,y=8,width=180,height=30)

    #delete button
    btn_delete=Button(btn_frame,command=delete_data,text='Delete',font=('arial',13,'bold'),bg='blue',fg='white')
    btn_delete.place(x=390,y=8,width=180,height=30)

    #clear button
    btn_clear=Button(btn_frame,command=clear_fields,text='Clear',font=('arial',13,'bold'),bg='blue',fg='white')
    btn_clear.place(x=580,y=8,width=180,height=30)

    # ===================================================
    #   LOWER FRAME (Table and Search)
    # ===================================================

    #down frame
    down_frame=LabelFrame(main_frame,bd=2,relief=RIDGE,text='Criminal Information Table',font=('times new roman', 11,"bold"),fg='red')
    down_frame.place(x=8,y=280,width=1310,height=300)

    #search frame
    search_frame=LabelFrame(down_frame,bd=2,relief=RIDGE,text='Search Criminal Record',font=('times new roman', 11,"bold"),fg='red')
    search_frame.place(x=2,y=0,width=1300,height=100)

    searchby=Label(search_frame,text='Search By :',font=('arial',10,'bold'),fg='white',bg='red')
    searchby.place(x=10,y=10,width=80,height=20)

    #combo box
    options=[
        'Select Option',
        'CaseId',
        'Criminal_No',
            ]

    Clicked=StringVar()
    Clicked.set(options[0])

    combo_search_box=OptionMenu(search_frame,Clicked,*options)
    combo_search_box.place(x=100,y=10,width=150,height=30)

    # Renamed the search entry variable to avoid conflict with the CaseID entry above
    caseentry_search=Entry(search_frame,width=22,font=('arial',10,'bold'),fg='black')
    caseentry_search.place(x=275,y=10,width=180,height=25)

    #search button
    btn_search=Button(search_frame, text='search', font=('arial',13,'bold'), bg='blue', fg='white', command=search_data)
    btn_search.place(x=470,y=3,width=100,height=30)


    #all button
    btn_all=Button(search_frame, text='Show all', font=('arial',13,'bold'), bg='blue', fg='white', command=fetch_data)
    btn_all.place(x=588,y=3,width=100,height=30)


    nationalagency=Label(search_frame,bd=1,relief=RIDGE,text='National Crime Agency',font=('times new roman', 25,"bold"),fg='crimson')
    nationalagency.place(x=750,y=0,width=500,height=40)


    #table frame
    table_frame=LabelFrame(down_frame,bd=2,relief=RIDGE)
    table_frame.place(x=5,y=60,width=1300,height=200)


    #scroll bar
    scroll_x=Scrollbar(table_frame,orient=HORIZONTAL)
    scroll_y=Scrollbar(table_frame,orient=VERTICAL)

    scroll_x.pack(side=BOTTOM,fill='x')
    scroll_y.pack(side=RIGHT,fill='y')


    criminal_table=ttk.Treeview(table_frame,column=("1","2","3","4","5","6","7","8","9","10","11","12","13","14"),xscrollcommand=(scroll_x.set,scroll_y.set))

    scroll_x.configure(command=criminal_table.xview)
    scroll_y.configure(command=criminal_table.yview)

    # Bind the table click event to the get_cursor function
    criminal_table.bind('<ButtonRelease-1>', get_cursor)

    #table headings
    criminal_table.heading("1",text='CaseID')
    criminal_table.heading("2",text='Criminal Name')
    criminal_table.heading("3",text='Criminal Type')
    criminal_table.heading("4",text='Arrest Date')
    criminal_table.heading("5",text='Address')
    criminal_table.heading("6",text='Occupation')
    criminal_table.heading("7",text='Criminal No')
    criminal_table.heading("8",text='Nickname')
    criminal_table.heading("9",text='Date of Crime')
    criminal_table.heading("10",text='Age')
    criminal_table.heading("11",text='Birth Mark')
    criminal_table.heading("12",text='Father Name')
    criminal_table.heading("13",text='Gender')
    criminal_table.heading("14",text='Most Wanted')

    #modify table columns
    criminal_table.column("1",width=120)
    criminal_table.column("2",width=120)
    criminal_table.column("3",width=120)
    criminal_table.column("4",width=120)
    criminal_table.column("5",width=120)
    criminal_table.column("6",width=120)
    criminal_table.column("7",width=120)
    criminal_table.column("8",width=120)
    criminal_table.column("9",width=120)
    criminal_table.column("10",width=120)
    criminal_table.column("11",width=120)
    criminal_table.column("12",width=120)
    criminal_table.column("13",width=120)
    criminal_table.column("14",width=120)

    criminal_table['show']='headings'

    criminal_table.pack(fill=BOTH,expand=1)

    # Initial data load
    fetch_data()

    root.mainloop()


if __name__ == "__main__":
    main()