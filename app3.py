from tkinter import *

# create root window
root = Tk()

# root window title and dimension
root.title("HRMS")
# Set geometry(widthxheight)
root.geometry('800x500')

#---------------------------------------ENTRY AND RETRIEVE HEALTH DETAILS-----------------------------------------------------------
lbl1 = Label(root, text = "HEALTH DETAILS", font=6)   
lbl1.grid(column = 4 , row = 0)

#==========================================================PREGNANCY DETAILS=======================================================
lbl2 = Label(root, text = "Pregnancy")
lbl2.grid()

txt2 = Entry(root, width=10)
txt2.grid(column = 2, row =1)

#res  details
lbl3 = Label(root, text = "Pregnancy Details")
lbl3.grid()

# function to display user text when button is clicked
#function to retrieve bill details data
def get_preg_details():

	res1 = txt2.get()
	lbl3.configure(text = res1)

# button widget with red color text inside
btn = Button(root, text = "retrieve the data" ,
			fg = "blue", command=get_preg_details)
# Set Button Grid
btn.grid(column=3, row=1)


#======================================================Plasma Details=================================================
lbl4 = Label(root, text = "Plasma")
lbl4.grid()

txt3 = Entry(root, width=10)
txt3.grid(column =2, row =3)

#res health details
lbl5 = Label(root, text = " Plasma Details")
lbl5.grid()

# function to display user text when button is clicked
#function to retrieve bill details data
def get_plas_details():

	res3 = txt3.get()
	lbl5.configure(text = res3)

# button widget with red color text inside
btn = Button(root, text = "retrieve the data" ,
			fg = "blue", command=get_plas_details)
# Set Button Grid
btn.grid(column=3, row=3)

#================================================Blood Pressure details=======================================================
lbl6 = Label(root, text = "Blood pressure")
lbl6.grid()

txt4 = Entry(root, width=10)
txt4.grid(column =2, row =5)

#res health details
lbl7 = Label(root, text = " Blood Pressure Details")
lbl7.grid()

# function to display user text when button is clicked
#function to retrieve bill details data
def get_pre_details():

	res4 = txt4.get()
	lbl7.configure(text = res4)

# button widget with red color text inside
btn = Button(root, text = "retrieve the data" ,
			fg = "blue", command=get_pre_details)
# Set Button Grid
btn.grid(column=3, row=5)

#==========================================Skin Thickness Details====================================================================
lbl8 = Label(root, text = "Skin Thickness")
lbl8.grid()

txt5 = Entry(root, width=10)
txt5.grid(column =2, row =7)

#res health details
lbl9 = Label(root, text = " Skin Details")
lbl9.grid()

# function to display user text when button is clicked
#function to retrieve bill details data
def get_skin_details():

	res5 = txt5.get()
	lbl9.configure(text = res5)

# button widget with red color text inside
btn = Button(root, text = "retrieve the data" ,
			fg = "blue", command=get_skin_details)
# Set Button Grid
btn.grid(column=3, row=7)

#==========================================Insulin Details=======================================================================
lbl10 = Label(root, text = "Insulin")
lbl10.grid()

txt6 = Entry(root, width=10)
txt6.grid(column =2, row =9)

#res health details
lbl11 = Label(root, text = " Insulin Details")
lbl11.grid()

# function to display user text when button is clicked
#function to retrieve bill details data
def get_insulin_details():

	res6 = txt6.get()
	lbl11.configure(text = res6)

# button widget with red color text inside
btn = Button(root, text = "retrieve the data" ,
			fg = "blue", command=get_insulin_details)
# Set Button Grid
btn.grid(column=3, row=9)

#=================================================Body Mass Index details==========================================================
lbl12 = Label(root, text = "BMI")
lbl12.grid()

txt7 = Entry(root, width=10)
txt7.grid(column =2, row =11)

#res health details
lbl13 = Label(root, text = " BMI Details")
lbl13.grid()

# function to display user text when button is clicked
#function to retrieve bill details data
def get_bmi_details():

	res7 = txt7.get()
	lbl13.configure(text = res7)

# button widget with red color text inside
btn = Button(root, text = "retrieve the data" ,
			fg = "blue", command=get_bmi_details)
# Set Button Grid
btn.grid(column=3, row=11)

#==================================================Diabetes Pedigree Function====================================================
lbl14 = Label(root, text = "DPF")
lbl14.grid()

txt8 = Entry(root, width=10)
txt8.grid(column =2, row =13)

#res health details
lbl15 = Label(root, text = " DPF Details")
lbl15.grid()

# function to display user text when button is clicked
#function to retrieve bill details data
def get_dpf_details():

	res8 = txt8.get()
	lbl15.configure(text = res8)

# button widget with red color text inside
btn = Button(root, text = "retrieve the data" ,
			fg = "blue", command=get_dpf_details)
# Set Button Grid
btn.grid(column=3, row=13)

#=======================================================================Age========================================================
lbl16 = Label(root, text = "Age")
lbl16.grid()

txt9 = Entry(root, width=10)
txt9.grid(column =2, row =15)

#res health details
lbl17 = Label(root, text = " Age Details")
lbl17.grid()

# function to display user text when button is clicked
#function to retrieve bill details data
def get_age_details():

	res9 = txt9.get()
	lbl17.configure(text = res9)

# button widget with red color text inside
btn = Button(root, text = "retrieve the data" ,
			fg = "blue", command=get_age_details)
# Set Button Grid
btn.grid(column=3, row=15)


# Execute Tkinter
root.mainloop()
