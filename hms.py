from tkinter import*
from tkinter import ttk
import random
import time
import datetime
from tkinter import messagebox
import mysql.connector



class Hospital:
    def __init__(self, root):
        self.root = root
        self.root.title("Hospital Management System")
        self.root.geometry("1540x800+0+0")

        #Variables
        self.NameOfTablet=StringVar()
        self.ref=StringVar()
        self.Dose=StringVar()
        self.NoOfTablets=StringVar()
        self.Lot=StringVar()    
        self.IssueDate=StringVar()
        self.ExpDate=StringVar()
        self.DailyDose=StringVar()
        self.SideEffect=StringVar()
        self.FurtherInfo=StringVar()
        self.BloodPressure=StringVar()
        self.Storage=StringVar()
        self.Medicine=StringVar()
        self.PatientId=StringVar()
        self.NhsNumber=StringVar()
        self.PatientName=StringVar()
        self.DateOfBirth=StringVar()
        self.PatientAddress=StringVar()

 
        lbltitle = Label(self.root,bd=10, relief =RIDGE, text="Hospital Management System", font=("times new roman", 45, "bold"), bg="blue", fg="white")
        lbltitle.pack(side=TOP, fill=X)

        #================================DATA Frame=====================

        Dataframe=Frame(self.root, bd=10, relief=RIDGE, padx=20)
        Dataframe.place(x=0, y=100, width=1350, height=390) 
        
        DataframeLeft=LabelFrame(Dataframe, bd=10, relief=RIDGE, padx=20, font=("times new roman", 12, "bold"), text="Patient Information")
        DataframeLeft.place(x=0, y=5, width=960, height=350)

        DataframeRight=LabelFrame(Dataframe, bd=10, relief=RIDGE, padx=20, font=("times new roman", 12, "bold"), text="Prescription")
        DataframeRight.place(x=980, y=5, width=320, height=350)

        #================================Button Frame=====================

        Buttonframe=Frame(self.root, bd=10, relief=RIDGE, padx=20)
        Buttonframe.place(x=0, y=495, width=1350, height=80)

        #================================Details Frame=====================

        Detailsframe=Frame(self.root, bd=10, relief=RIDGE, padx=20)
        Detailsframe.place(x=0, y=580, width=1350, height=105)

        #===============================DataframeLeft=====================
        
        lblNameTablet=Label(DataframeLeft,text="Names of Tablet", font=("times new roman",12, "bold"), padx=2,pady=6)
        lblNameTablet.grid(row=0, column=0)


        comNametablet=ttk.Combobox(DataframeLeft,textvariable=self.NameOfTablet,font=("times new roman",12,"bold"),
                                   width=33)
        comNametablet["values"]=("Nice",
                                 "Corona Vacacine",
                                 "Acetaminophen",
                                 "Adderall",
                                 "Amlodipine",
                                 "Ativan")
        comNametablet.grid(row=0, column=1)


        lblref=Label(DataframeLeft,font=("arial",12,"bold"),text="Refence No:",padx=2)
        lblref.grid(row=1,column=0,sticky=W)
        txtref=Entry(DataframeLeft,textvariable=self.ref,font=("arial",13,"bold"),width=35)
        txtref.grid(row=1,column=1)


        lblDose=Label(DataframeLeft,font=("arial",12,"bold"),text="Dose:",padx=2,pady=4)
        lblDose.grid(row=2,column=0,sticky=W)
        txtDose=Entry(DataframeLeft,textvariable=self.Dose,font=("arial",13,"bold"),width=35)
        txtDose.grid(row=2,column=1)


        lblNoOftablets=Label(DataframeLeft,font=("arial",12,"bold"),text="No Of tablets:",padx=2,pady=6)
        lblNoOftablets.grid(row=3,column=0,sticky=W)
        txtNoOftablets=Entry(DataframeLeft,textvariable=self.NoOfTablets,font=("arial",13,"bold"),width=35)
        txtNoOftablets.grid(row=3,column=1)


        lblLot=Label(DataframeLeft,font=("arial",12,"bold"),text="Lot:",padx=2,pady=6)
        lblLot.grid(row=4,column=0,sticky=W)
        txtLot=Entry(DataframeLeft,textvariable=self.Lot,font=("arial",13,"bold"),width=35)
        txtLot.grid(row=4,column=1)


        lblissueDate=Label(DataframeLeft,font=("arial",12,"bold"),text="Issue Date:",padx=2,pady=6)
        lblissueDate.grid(row=5,column=0,sticky=W)
        txtissueDate=Entry(DataframeLeft,textvariable=self.IssueDate,font=("arial",13,"bold"),width=35)
        txtissueDate.grid(row=5,column=1)


        lblExpDate=Label(DataframeLeft,font=("arial",12,"bold"),text="Exp Date:",padx=2,pady=6)
        lblExpDate.grid(row=6,column=0,sticky=W)
        txtExpDate=Entry(DataframeLeft,textvariable=self.ExpDate,font=("arial",13,"bold"),width=35)
        txtExpDate.grid(row=6,column=1)


        lblDailyDose=Label(DataframeLeft,font=("arial",12,"bold"),text="Daily Dose:",padx=2,pady=4)
        lblDailyDose.grid(row=7,column=0,sticky=W)
        txtDailyDose=Entry(DataframeLeft,textvariable=self.DailyDose,font=("arial",13,"bold"),width=35)
        txtDailyDose.grid(row=7,column=1)


        lblSideEffect=Label(DataframeLeft,font=("arial",12,"bold"),text="Side Effect:",padx=2,pady=6)
        lblSideEffect.grid(row=8,column=0,sticky=W)
        txtSideEffect=Entry(DataframeLeft,textvariable=self.SideEffect,font=("arial",13,"bold"),width=35)
        txtSideEffect.grid(row=8,column=1)


        lblFurtherinfo=Label(DataframeLeft,font=("arial",12,"bold"),text="Further Information:",padx=2)
        lblFurtherinfo.grid(row=0,column=2,sticky=W)
        txtFurtherinfo=Entry(DataframeLeft,textvariable=self.FurtherInfo,font=("arial",12,"bold"),width=35)
        txtFurtherinfo.grid(row=0,column=3)


        lblBloodPressure=Label(DataframeLeft,font=("arial",12,"bold"),text="Blood Presure:",padx=2,pady=6)
        lblBloodPressure.grid(row=1,column=2,sticky=W)
        txtBloodPressure=Entry(DataframeLeft,textvariable=self.BloodPressure,font=("arial",12,"bold"),width=35)
        txtBloodPressure.grid(row=1,column=3)


        lblStorage=Label(DataframeLeft,font=("arial",12,"bold"),text="Storage Advice :",padx=2,pady=6)
        lblStorage.grid(row=2,column=2,sticky=W)
        txtStorage=Entry(DataframeLeft,textvariable=self.Storage,font=("arial",12,"bold"),width=35)
        txtStorage.grid(row=2,column=3)


        lblMedicine=Label(DataframeLeft,font=("arial",12,"bold"),text="Medication :",padx=2,pady=6)
        lblMedicine.grid(row=3,column=2,sticky=W)
        txtMedicine=Entry(DataframeLeft,textvariable=self.Medicine,font=("arial",12,"bold"),width=35)
        txtMedicine.grid(row=3,column=3)


        lblPatientId=Label(DataframeLeft,font=("arial",12,"bold"),text="Patient Id:",padx=2,pady=6)
        lblPatientId.grid(row=4,column=2,sticky=W)
        txtPatientId=Entry(DataframeLeft,textvariable=self.PatientId,font=("arial",12,"bold"),width=35)
        txtPatientId.grid(row=4,column=3)


        lblNhsNumber=Label(DataframeLeft,font=("arial",12,"bold"),text="NHS Number:",padx=2,pady=6)
        lblNhsNumber.grid(row=5,column=2,sticky=W)
        txtNhsNumber=Entry(DataframeLeft,textvariable=self.NhsNumber,font=("arial",12,"bold"),width=35)
        txtNhsNumber.grid(row=5,column=3)


        lblPatientname=Label(DataframeLeft,font=("arial",12,"bold"),text="Patient Name:",padx=2,pady=6)
        lblPatientname.grid(row=6,column=2,sticky=W)
        txtPatientname=Entry(DataframeLeft,textvariable=self.PatientName,font=("arial",12,"bold"),width=35)
        txtPatientname.grid(row=6,column=3)


        lblDateOfBirth=Label(DataframeLeft,font=("arial",12,"bold"),text="Date Of Birth :",padx=2,pady=6)
        lblDateOfBirth.grid(row=7,column=2,sticky=W)
        txtDateOfBirth=Entry(DataframeLeft,textvariable=self.DateOfBirth,font=("arial",12,"bold"),width=35)
        txtDateOfBirth.grid(row=7,column=3)


        lblPatientAddress=Label(DataframeLeft,font=("arial",12,"bold"),text="Patient Address :",padx=2,pady=6)
        lblPatientAddress.grid(row=8,column=2,sticky=W)
        txtPatientAddress=Entry(DataframeLeft,textvariable=self.PatientAddress,font=("arial",12,"bold"),width=35)
        txtPatientAddress.grid(row=8,column=3)



        #====================================DataframeRight========================================

        self.txtPrescription=Text(DataframeRight,font=("arial",12,"bold"),width=30,height=15.50,padx=2,pady=6)
        self.txtPrescription.grid(row=0,column=0)


        #=======================================Buttons==============================

        btnPrescription=Button(Buttonframe,command=self.iPrescriptionData,text="Prescription",fg="white",bg="green",font=("arial",12,"bold"),width=20,height=2,padx=2,pady=4) 
        btnPrescription.grid(row=0,column=0)


        btnPrescriptionData=Button(Buttonframe,command=self.add_data,text="Prescription Data",fg="white",bg="green",font=("arial",12,"bold"),width=20,height=2,padx=2,pady=4) 
        btnPrescriptionData.grid(row=0,column=1)


        btnUpdate=Button(Buttonframe,command=self.update_data,text="Update",fg="white",bg="green",font=("arial",12,"bold"),width=20,height=2,padx=2,pady=4) 
        btnUpdate.grid(row=0,column=2)


        btnDelete=Button(Buttonframe,command=self.idelete,text="Delete",fg="white",bg="green",font=("arial",12,"bold"),width=20,height=2,padx=2,pady=4) 
        btnDelete.grid(row=0,column=3)


        btnClear=Button(Buttonframe,command=self.clear,text="Clear",fg="white",bg="green",font=("arial",12,"bold"),width=20,height=2,padx=2,pady=4) 
        btnClear.grid(row=0,column=4)


        btnExit=Button(Buttonframe,command=self.iExit,text="Exit",fg="white",bg="green",font=("arial",12,"bold"),width=20,height=2,padx=2,pady=4) 
        btnExit.grid(row=0,column=5)
    

    #==========================================Table=============================================
    #======================================ScrollBar=============================================

        scroll_x=ttk.Scrollbar(Detailsframe,orient=HORIZONTAL)
        scroll_y=ttk.Scrollbar(Detailsframe,orient=VERTICAL)
        self.hospital_table=ttk.Treeview(Detailsframe,column=("name of tablets",
                                                              "ref","dose",
                                                              "no of tablets",
                                                              "lot","issue date",
                                                              "exp date",
                                                              "dailydose",
                                                              "side effect",
                                                              "further info",
                                                              "blood pressure",
                                                              "storage",
                                                              "medication",
                                                              "patient id",
                                                              "nhsnumber",
                                                              "pateintname",
                                                              "dob",
                                                              "address"),xscrollcommand=scroll_y.set,yscrollcommand=scroll_x.set)
        scroll_x.pack(side=BOTTOM,fill=X)
        scroll_y.pack(side=RIGHT,fill=Y)


        scroll_x=ttk.Scrollbar(command=self.hospital_table.xview)
        scroll_y=ttk.Scrollbar(command=self.hospital_table.yview)


        self.hospital_table.heading("name of tablets", text="Name of tablets")
        self.hospital_table.heading("ref", text="Reference No")
        self.hospital_table.heading("dose", text="Dose")
        self.hospital_table.heading("no of tablets", text="No of Tablets")
        self.hospital_table.heading("lot", text="Lot")
        self.hospital_table.heading("issue date", text="Issue Date")
        self.hospital_table.heading("exp date", text="Exp Date")
        self.hospital_table.heading("dailydose", text="Daily Dose")
        self.hospital_table.heading("side effect", text="Side Effect")  
        self.hospital_table.heading("further info", text="Further Info")
        self.hospital_table.heading("blood pressure", text="Blood Pressure")
        self.hospital_table.heading("storage", text="Storage")
        self.hospital_table.heading("medication", text="Medication")
        self.hospital_table.heading("patient id", text="Patient Id")
        self.hospital_table.heading("nhsnumber", text="NHS Number")
        self.hospital_table.heading("pateintname", text="Patient Name")
        self.hospital_table.heading("dob", text="Date of Birth")
        self.hospital_table.heading("address", text="Address")            


        self.hospital_table["show"]="headings"


        self.hospital_table.column("name of tablets", width=100)
        self.hospital_table.column("ref", width=80)
        self.hospital_table.column("dose", width=50)
        self.hospital_table.column("no of tablets", width=50)  
        self.hospital_table.column("lot", width=50)
        self.hospital_table.column("issue date", width=70)
        self.hospital_table.column("exp date", width=70)
        self.hospital_table.column("dailydose", width=70)
        self.hospital_table.column("side effect", width=70)
        self.hospital_table.column("further info", width=80)
        self.hospital_table.column("blood pressure", width=80)
        self.hospital_table.column("storage", width=80) 
        self.hospital_table.column("medication", width=70)
        self.hospital_table.column("patient id", width=80)
        self.hospital_table.column("nhsnumber", width=80)
        self.hospital_table.column("pateintname", width=80)
        self.hospital_table.column("dob", width=80)
        self.hospital_table.column("address", width=80)


        self.hospital_table.pack(fill=BOTH, expand=1)
        self.hospital_table.bind("<ButtonRelease-1>",self.get_cursor)
        self.fetch_data()


        #===============================functionality Declration===============================

    def add_data(self):
        if self.NameOfTablet.get()=="" or self.ref.get()=="":
                messagebox.showerror("Error","All fields are required")
        else:
            try: 
                conn=mysql.connector.connect(host="localhost",username="root",password="@Hospital123@",database="hospital_db")
                my_cursor=conn.cursor()

                my_cursor.execute("""
                                   insert into hospital
                                   (NameOfTablet,
                                   ref,
                                   Dose,
                                   NoOfTablets,
                                   Lot,
                                   IssueDate,
                                   ExpDate,
                                   DailyDose,
                                   SideEffect,
                                   FurtherInfo,
                                   BloodPressure,
                                   Storage,
                                   Medicine,
                                   PatientId,
                                   NhsNumber,
                                   PatientName,
                                   DateOfBirth,
                                   PatientAddress)

values(%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s)
""",(
    self.NameOfTablet.get(),
    self.ref.get(),
    self.Dose.get(),
    self.NoOfTablets.get(),
    self.Lot.get(),
    self.IssueDate.get(),
    self.ExpDate.get(),
    self.DailyDose.get(),
    self.SideEffect.get(),
    self.FurtherInfo.get(),
    self.BloodPressure.get(),
    self.Storage.get(),
    self.Medicine.get(),
    self.PatientId.get(),
    self.NhsNumber.get(),
    self.PatientName.get(),
    self.DateOfBirth.get(),
    self.PatientAddress.get()

))

                conn.commit()
                self.fetch_data()
                conn.close()

                
                messagebox.showinfo("Success","Record has been inserted")

            except Exception as es:
                messagebox.showerror("Error",f" Error Due To :{str(es)}")


    def update_data(self):
         conn=mysql.connector.connect(
              host="localhost",
              username="root",
              password="@Hospital123@",
              database="hospital_db"
              )

         my_cursor=conn.cursor()

         my_cursor.execute("""
                           update hospital set
                           NameOfTablet=%s,
                           Dose=%s,
                           NoOfTablets=%s,
                           Lot=%s,
                           IssueDate=%s,
                           ExpDate=%s,
                           DailyDose=%s,
                           SideEffect=%s,
                           FurtherInfo=%s,
                           BloodPressure=%s,
                           Storage=%s,
                           Medicine=%s,
                           PatientId=%s,
                           NhsNumber=%s,
                           PatientName=%s,
                           DateOfBirth=%s,
                           PatientAddress=%s
                           where ref=%s
                           """,(
                                self.NameOfTablet.get(),
                                self.Dose.get(),
                                self.NoOfTablets.get(),
                                self.Lot.get(),
                                self.IssueDate.get(),
                                self.ExpDate.get(),
                                self.DailyDose.get(),
                                self.SideEffect.get(),
                                self.FurtherInfo.get(),
                                self.BloodPressure.get(),
                                self.Storage.get(),
                                self.Medicine.get(),
                                self.PatientId.get(),
                                self.NhsNumber.get(),
                                self.PatientName.get(),
                                self.DateOfBirth.get(),
                                self.PatientAddress.get(),
                                self.ref.get()
                        ))
         conn.commit()
         self.fetch_data()
         conn.close()
         
         messagebox.showinfo("Success","Record updated successfully")


    def fetch_data(self):
                    conn=mysql.connector.connect(host="localhost",username="root",password="@Hospital123@",database="hospital_db")
                    my_cursor=conn.cursor()
                    my_cursor.execute("select * from hospital")
                    rows=my_cursor.fetchall()
                    if len(rows)!=0:
                        self.hospital_table.delete(*self.hospital_table.get_children())
                        for row in rows:
                            self.hospital_table.insert("",END,values=row)
                        conn.commit()
                    conn.close()


    def get_cursor(self, event=""):
      cursor_row=self.hospital_table.focus()
      content=self.hospital_table.item(cursor_row)                
      row=content["values"]

      self.NameOfTablet.set(row[0])
      self.ref.set(row[1])
      self.Dose.set(row[2])
      self.NoOfTablets.set(row[3])
      self.Lot.set(row[4])
      self.IssueDate.set(row[5])
      self.ExpDate.set(row[6])
      self.DailyDose.set(row[7])
      self.SideEffect.set(row[8])
      self.FurtherInfo.set(row[9])
      self.BloodPressure.set(row[10])
      self.Storage.set(row[11])
      self.Medicine.set(row[12])
      self.PatientId.set(row[13])
      self.NhsNumber.set(row[14])
      self.PatientName.set(row[15])
      self.DateOfBirth.set(row[16])
      self.PatientAddress.set(row[17])


    def iPrescriptionData(self):
            self.txtPrescription.insert(END,"Name of Tablet:\t\t"+self.NameOfTablet.get()+"\n")
            self.txtPrescription.insert(END,"Reference No:\t\t"+self.ref.get()+"\n")
            self.txtPrescription.insert(END,"Dose:\t\t"+self.Dose.get()+"\n")
            self.txtPrescription.insert(END,"No Of Tablets:\t\t"+self.NoOfTablets.get()+"\n")
            self.txtPrescription.insert(END,"Lot:\t\t"+self.Lot.get()+"\n")
            self.txtPrescription.insert(END,"Issue Date:\t\t"+self.IssueDate.get()+"\n")
            self.txtPrescription.insert(END,"Exp Date:\t\t"+self.ExpDate.get()+"\n")
            self.txtPrescription.insert(END,"Daily Dose:\t\t"+self.DailyDose.get()+"\n")
            self.txtPrescription.insert(END,"Storage Advice:\t\t"+self.Storage.get()+"\n")
            self.txtPrescription.insert(END,"NHS Number:\t\t"+self.NhsNumber.get()+"\n")
            self.txtPrescription.insert(END,"Patient Name:\t\t"+self.PatientName.get()+"\n")
            self.txtPrescription.insert(END,"Date Of Birth:\t\t"+self.DateOfBirth.get()+"\n")
            self.txtPrescription.insert(END,"Patient Address:\t\t"+self.PatientAddress.get()+"\n")


    def idelete(self):
        if self.ref.get()=="": 
            messagebox.showerror("Error","Reference number is required")
        else:
             conn=mysql.connector.connect(
             host="localhost",
             username="root",
             password="@Hospital123@",
             database="hospital_db"
        )

        my_cursor=conn.cursor()

        sql="delete from hospital where ref=%s"
        val=(self.ref.get(),)

        my_cursor.execute(sql,val)

        conn.commit()
        conn.close()

        self.fetch_data()

        messagebox.showinfo("Delete","Record deleted successfully")


    def clear(self):
        self.NameOfTablet.set("")
        self.ref.set("")
        self.Dose.set("")
        self.NoOfTablets.set("")
        self.Lot.set("")
        self.IssueDate.set("")
        self.ExpDate.set("")
        self.DailyDose.set("")
        self.Storage.set("")
        self.NhsNumber.set("")
        self.PatientName.set("")
        self.DateOfBirth.set("")
        self.PatientAddress.set("")
        self.SideEffect.set("")
        self.FurtherInfo.set("")
        self.BloodPressure.set("")
        self.Medicine.set("")
        self.PatientId.set("")
        self.txtPrescription.delete("1.0",END)
        

    def iExit(self):
        iExit=messagebox.askyesno("Hospital Management System","Do you want to exit?")
        if iExit>0:
            self.root.destroy()
            return






root = Tk()
obj = Hospital(root)
root.mainloop()