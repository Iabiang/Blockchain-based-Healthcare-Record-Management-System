from tkinter import *

# create root window
root = Tk()

# root window title and dimension
root.title("HRMS")
# Set geometry(widthxheight)
root.geometry('500x200')

#---------------------------------------ENTRY AND RETRIEVE BILL DETAILS-----------------------------------------------------------

lbl1 = Label(root, text = "Set the Bill Details")
lbl1.grid()

txt1 = Entry(root, width=10)
txt1.grid(column = 2, row =0)

#res bill details
lbl2 = Label(root, text = "BILL DETAILS")
lbl2.grid()

# function to display user text when button is clicked
#function to retrieve bill details data
def get_bill_details():

	res1 = txt1.get()
	lbl2.configure(text = res1)

# button widget with red color text inside
btn = Button(root, text = "Retrieve the data" ,
			fg = "blue", command=get_bill_details)
# Set Button Grid
btn.grid(column=4, row=0)

#---------------------------------------ENTRY AND RETRIVE HEALTH DETAILS-----------------------------------------------------------
lbl3 = Label(root, text = "Set the Health Details")
lbl3.grid()

txt2 = Entry(root, width=10)
txt2.grid(column =2, row =2)

#res health details
lbl4 = Label(root, text = " HEALTH DETAILS")
lbl4.grid()

# function to display user text when button is clicked
#function to retrieve bill details data
def get_health_details():

	res2 = txt2.get()
	lbl4.configure(text = res2)

# button widget with red color text inside
btn = Button(root, text = "retrieve the data" ,
			fg = "blue", command=get_health_details)
# Set Button Grid
btn.grid(column=4, row=2)

# Execute Tkinter
root.mainloop()
