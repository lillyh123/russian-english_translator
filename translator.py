from googletrans import Translator

from tkinter import *
from tkinter.ttk import Combobox
from tkinter import messagebox

translating = Translator()
colour = "#112233"

def main():
    def r():
        mainwindow.destroy()
        russian()
    def e():
        mainwindow.destroy()
        english()
    def p():
        mainwindow.destroy()
        pronouce()
    mainwindow = Tk()
    mainwindow.geometry("420x300")
    mainwindow.title("Translator")
    mainwindow.configure(background=colour)

    heading = Label(mainwindow,bg=colour, text="Russian-English Translator", fg="#ffffff",font=("Arial",25))
    heading.grid(row=0,columnspan=2)
    subheading = Label(mainwindow,bg=colour, text="Please select from the following options:", fg="#ffffff",font=("Arial",15))
    subheading.grid(row=1,columnspan=2)

    blank = Label(mainwindow,bg=colour, text="   ", fg="#ffffff",font=("Arial",15))
    blank.grid(row=2,columnspan=2)
    blank1 = Label(mainwindow,bg=colour, text="   ", fg="#ffffff",font=("Arial",10))
    blank1.grid(row=4,columnspan=2)
    blank2 = Label(mainwindow,bg=colour, text="   ", fg="#ffffff",font=("Arial",10))
    blank2.grid(row=6,columnspan=2)
 
    
    option1 = Button(mainwindow,text="Translate 🡢 Russian",bg="#334455",font=("Arial",12),fg="#ffffff",command=r)
    option1.grid(row=3,columnspan=2)
    option2 = Button(mainwindow,text="Translate 🡢 English",bg="#334455",font=("Arial",12),fg="#ffffff",command=e)
    option2.grid(row=5,columnspan=2)
    option3 = Button(mainwindow,text="View Pronunciation",bg="#334455",font=("Arial",12),fg="#ffffff",command=p)
    option3.grid(row=7,columnspan=2)

    mainwindow.mainloop() #allows it to be opened in terminal without immediately closing


def russian():
    def submit():
        item  = itemEn.get()
        russian = translating.translate(item, dest="ru")
        results.delete("1.0",END)
        results.insert(END,str(russian.text))
    def back():
        rWindow.destroy()
        main()
    rWindow = Tk()
    rWindow.geometry("420x300")
    rWindow.title("Russian")
    rWindow.configure(background=colour)
    
    heading = Label(rWindow,bg=colour, text="English 🡢 Russian", fg="#ffffff",font=("Arial",30))
    heading.grid(row=0,column=1,columnspan=2)
    subheading = Label(rWindow,bg=colour, text="Enter text to translate:", fg="#ffffff",font=("Arial",10))
    subheading.grid(row=1,column=1,columnspan=2)
    
    blank1 = Label(rWindow,bg=colour, text="     ", fg="#ffffff",font=("Arial",5))
    blank1.grid(row=3,columnspan=2)
    blank2 = Label(rWindow,bg=colour, text="     ", fg="#ffffff",font=("Arial",5))
    blank2.grid(row=5,columnspan=2)
    blank3 = Label(rWindow,bg=colour, text="       ", fg="#ffffff",font=("Arial",5))
    blank3.grid(row=0,column=0)
    blank4 = Label(rWindow,bg=colour, text="       ", fg="#ffffff",font=("Arial",10))
    blank4.grid(row=8,column=0)
    
    subheading2 = Label(rWindow,bg=colour, text="Translated text:", fg="#ffffff",font=("Arial",10))
    subheading2.grid(row=6,column=1,columnspan=2)

    itemEn = Entry(rWindow,width=30)
    itemEn.grid(row=2,column=1,columnspan=3)

    enter = Button(rWindow, text="Submit",bg="#334455",font=("Arial",12),fg="#ffffff",command=submit)
    enter.grid(row=4,column=1,columnspan=2)

    results = Text(rWindow,height=1,width=23)
    results.grid(row=7,column=1,columnspan=2)

    returnButton = Button(rWindow, text="Return",bg="#990011",font=("Arial",10),fg="#ffffff",command=back)
    returnButton.grid(row=9,columnspan=2)

def english():
    def submit():
        item  = itemEn.get()
        english = translating.translate(item, dest="en")
        results.delete("1.0",END)
        results.insert(END,str(english.text))
    def back():
        eWindow.destroy()
        main()
    eWindow = Tk()
    eWindow.geometry("420x300")
    eWindow.title("English")
    eWindow.configure(background=colour)
    
    heading = Label(eWindow,bg=colour, text="Russian 🡢 English", fg="#ffffff",font=("Arial",30))
    heading.grid(row=0,column=1,columnspan=2)
    subheading = Label(eWindow,bg=colour, text="Enter text to translate:", fg="#ffffff",font=("Arial",10))
    subheading.grid(row=1,column=1,columnspan=2)
    
    blank1 = Label(eWindow,bg=colour, text="     ", fg="#ffffff",font=("Arial",5))
    blank1.grid(row=3,columnspan=2)
    blank2 = Label(eWindow,bg=colour, text="     ", fg="#ffffff",font=("Arial",5))
    blank2.grid(row=5,columnspan=2)
    blank3 = Label(eWindow,bg=colour, text="       ", fg="#ffffff",font=("Arial",5))
    blank3.grid(row=0,column=0)
    blank4 = Label(eWindow,bg=colour, text="       ", fg="#ffffff",font=("Arial",10))
    blank4.grid(row=8,column=0)
    
    subheading2 = Label(eWindow,bg=colour, text="Translated text:", fg="#ffffff",font=("Arial",10))
    subheading2.grid(row=6,column=1,columnspan=2)

    itemEn = Entry(eWindow,width=30)
    itemEn.grid(row=2,column=1,columnspan=3)

    enter = Button(eWindow, text="Submit",bg="#334455",font=("Arial",12),fg="#ffffff",command=submit)
    enter.grid(row=4,column=1,columnspan=2)

    results = Text(eWindow,height=1,width=23)
    results.grid(row=7,column=1,columnspan=2)

    returnButton = Button(eWindow, text="Return",bg="#990011",font=("Arial",10),fg="#ffffff",command=back)
    returnButton.grid(row=9,columnspan=2)

def pronouce():
    def a():
        pWindow.destroy()
        tp()
    def b():
        pWindow.destroy()
        pro()
    def back():
        pWindow.destroy()
        main()
    pWindow = Tk()
    pWindow.geometry("420x300")
    pWindow.title("Translator")
    pWindow.configure(background=colour)

    heading = Label(pWindow,bg=colour, text="Russian Pronunciation", fg="#ffffff",font=("Arial",25))
    heading.grid(row=0,column=1,columnspan=2)
    subheading = Label(pWindow,bg=colour, text="Please select from the following options:", fg="#ffffff",font=("Arial",15))
    subheading.grid(row=1,column=1,columnspan=2)

    blank = Label(pWindow,bg=colour, text="   ", fg="#ffffff",font=("Arial",15))
    blank.grid(row=2,columnspan=2)
    blank1 = Label(pWindow,bg=colour, text="   ", fg="#ffffff",font=("Arial",10))
    blank1.grid(row=4,columnspan=2)
    blank2 = Label(pWindow,bg=colour, text="   ", fg="#ffffff",font=("Arial",10))
    blank2.grid(row=6,columnspan=2)
    blank3 = Label(pWindow,bg=colour, text="   ", fg="#ffffff",font=("Arial",15))
    blank3.grid(row=0,column=0)
 
    
    option1 = Button(pWindow,text="Translate from English 🡢 Pronunciation",bg="#334455",font=("Arial",9),fg="#ffffff",command=a)
    option1.grid(row=3,column=1,columnspan=2)
    option2 = Button(pWindow,text="Enter Russian 🡢 Pronunciation ",bg="#334455",font=("Arial",12),fg="#ffffff",command=b)
    option2.grid(row=5,column=1,columnspan=2)

    returnButton = Button(pWindow, text="Return",bg="#990011",font=("Arial",10),fg="#ffffff",command=back)
    returnButton.grid(row=9,columnspan=2)

def tp():
    def submit():
        item  = itemEn.get()
        russian = translating.translate(item, dest="ru")
        results.delete("1.0",END)
        results.insert(END,str(russian.text))
        word = str(russian.text)
        result = ""
        for i in word:
            if i==" ":
                result = result+" "
            if i=="A" or i=="а":
                result = result+"a"
            if i=="Б" or i=="б":
                result = result+"b"
            if i=="В" or i=="в":
                result = result+"v"
            if i=="Г" or i=="г":
                result = result+"g"
            if i=="Д" or i=="д":
                result = result+"d"
            if i=="Е" or i=="е":
                result = result+"ye"
            if i=="Ё" or i=="ё":
                result = result+"yo"
            if i=="Ж" or i=="ж":
                result = result+"zh"
            if i=="З" or i=="з":
                result = result+"z"
            if i=="И" or i=="и":
                result = result+"ee"
            if i=="Й" or i=="й":
                result = result+"y"
            if i=="К" or i=="к":
                result = result+"k"
            if i=="Л" or i=="л":
                result = result+"l"
            if i=="М" or i=="м":
                result = result+"m"
            if i=="Н" or i=="н":
                result = result+"n"
            if i=="О" or i=="о":
                result = result+"o"
            if i=="П" or i=="п":
                result = result+"p"
            if i=="Р" or i=="р":
                result = result+"r"
            if i=="C" or i=="с":
                result = result+"s"
            if i=="Т" or i=="т":
                result = result+"t"
            if i=="У" or i=="у":
                result = result+"u"
            if i=="Ф" or i=="ф":
                result = result+"f"
            if i=="Х" or i=="х":
                result = result+"kh"
            if i=="Ц" or i=="ц":
                result = result+"ts"
            if i=="Ч" or i=="ч":
                result = result+"ch"
            if i=="Ш" or i=="ш":
                result = result+"sh"
            if i=="Щ" or i=="щ":
                result = result+"sh"
            if i=="Ъ" or i=="ъ":
                result = result+""
            if i=="Ы" or i=="ы":
                result = result+"i"
            if i=="Ь" or i=="ь":
                result = result+""
            if i=="Э" or i=="э":
                result = result+"e"
            if i=="Ю" or i=="ю":
                result = result+"yu"
            if i=="Я" or i=="я":
                result = result+"ya"
        results2.delete("1.0",END)
        results2.insert(END,result)
        
    def back():
        tpWindow.destroy()
        pronouce()
    tpWindow = Tk()
    tpWindow.geometry("420x300")
    tpWindow.title("Russian")
    tpWindow.configure(background=colour)
    
    heading = Label(tpWindow,bg=colour, text="English 🡢 Russian 🡢 Pronunciation ", fg="#ffffff",font=("Arial",15))
    heading.grid(row=0,column=1,columnspan=2)
    subheading = Label(tpWindow,bg=colour, text="Enter text to translate:", fg="#ffffff",font=("Arial",10))
    subheading.grid(row=1,column=1,columnspan=2)
    
    blank1 = Label(tpWindow,bg=colour, text="     ", fg="#ffffff",font=("Arial",5))
    blank1.grid(row=3,columnspan=2)
    blank2 = Label(tpWindow,bg=colour, text="     ", fg="#ffffff",font=("Arial",5))
    blank2.grid(row=5,columnspan=2)
    blank3 = Label(tpWindow,bg=colour, text="       ", fg="#ffffff",font=("Arial",5))
    blank3.grid(row=0,column=0)
    blank4 = Label(tpWindow,bg=colour, text="       ", fg="#ffffff",font=("Arial",10))
    blank4.grid(row=8,column=0)
    blank5 = Label(tpWindow,bg=colour, text="       ", fg="#ffffff",font=("Arial",10))
    blank5.grid(row=11,column=0)
    
    subheading2 = Label(tpWindow,bg=colour, text="Translated text:", fg="#ffffff",font=("Arial",10))
    subheading2.grid(row=6,column=1,columnspan=2)

    itemEn = Entry(tpWindow,width=30)
    itemEn.grid(row=2,column=1,columnspan=3)

    enter = Button(tpWindow, text="Submit",bg="#334455",font=("Arial",12),fg="#ffffff",command=submit)
    enter.grid(row=4,column=1,columnspan=2)

    results = Text(tpWindow,height=1,width=23)
    results.grid(row=7,column=1,columnspan=2)

    subheading3 = Label(tpWindow,bg=colour, text="How to Pronouce:", fg="#ffffff",font=("Arial",10))
    subheading3.grid(row=9,column=1,columnspan=2)

    results2 = Text(tpWindow,height=1,width=23)
    results2.grid(row=10,column=1,columnspan=2)

    returnButton = Button(tpWindow, text="Return",bg="#990011",font=("Arial",10),fg="#ffffff",command=back)
    returnButton.grid(row=12,columnspan=2)
    
def pro():
    def submit():
        item  = itemEn.get()
        result = ""
        for i in item:
            if i==" ":
                result = result+" "
            if i=="A" or i=="а":
                result = result+"a"
            if i=="Б" or i=="б":
                result = result+"b"
            if i=="В" or i=="в":
                result = result+"v"
            if i=="Г" or i=="г":
                result = result+"g"
            if i=="Д" or i=="д":
                result = result+"d"
            if i=="Е" or i=="е":
                result = result+"ye"
            if i=="Ё" or i=="ё":
                result = result+"yo"
            if i=="Ж" or i=="ж":
                result = result+"zh"
            if i=="З" or i=="з":
                result = result+"z"
            if i=="И" or i=="и":
                result = result+"ee"
            if i=="Й" or i=="й":
                result = result+"y"
            if i=="К" or i=="к":
                result = result+"k"
            if i=="Л" or i=="л":
                result = result+"l"
            if i=="М" or i=="м":
                result = result+"m"
            if i=="Н" or i=="н":
                result = result+"n"
            if i=="О" or i=="о":
                result = result+"o"
            if i=="П" or i=="п":
                result = result+"p"
            if i=="Р" or i=="р":
                result = result+"r"
            if i=="C" or i=="с":
                result = result+"s"
            if i=="Т" or i=="т":
                result = result+"t"
            if i=="У" or i=="у":
                result = result+"u"
            if i=="Ф" or i=="ф":
                result = result+"f"
            if i=="Х" or i=="х":
                result = result+"kh"
            if i=="Ц" or i=="ц":
                result = result+"ts"
            if i=="Ч" or i=="ч":
                result = result+"ch"
            if i=="Ш" or i=="ш":
                result = result+"sh"
            if i=="Щ" or i=="щ":
                result = result+"sh"
            if i=="Ъ" or i=="ъ":
                result = result+""
            if i=="Ы" or i=="ы":
                result = result+"i"
            if i=="Ь" or i=="ь":
                result = result+""
            if i=="Э" or i=="э":
                result = result+"e"
            if i=="Ю" or i=="ю":
                result = result+"yu"
            if i=="Я" or i=="я":
                result = result+"ya"
        results.delete("1.0",END)
        results.insert(END,result)
    def back():
        proWindow.destroy()
        pronouce()
    proWindow = Tk()
    proWindow.geometry("420x300")
    proWindow.title("English")
    proWindow.configure(background=colour)
    
    heading = Label(proWindow,bg=colour, text="Russian 🡢 English", fg="#ffffff",font=("Arial",30))
    heading.grid(row=0,column=1,columnspan=2)
    subheading = Label(proWindow,bg=colour, text="Enter text to translate:", fg="#ffffff",font=("Arial",10))
    subheading.grid(row=1,column=1,columnspan=2)
    
    blank1 = Label(proWindow,bg=colour, text="     ", fg="#ffffff",font=("Arial",5))
    blank1.grid(row=3,columnspan=2)
    blank2 = Label(proWindow,bg=colour, text="     ", fg="#ffffff",font=("Arial",5))
    blank2.grid(row=5,columnspan=2)
    blank3 = Label(proWindow,bg=colour, text="       ", fg="#ffffff",font=("Arial",5))
    blank3.grid(row=0,column=0)
    blank4 = Label(proWindow,bg=colour, text="       ", fg="#ffffff",font=("Arial",10))
    blank4.grid(row=8,column=0)
    
    subheading2 = Label(proWindow,bg=colour, text="Translated text:", fg="#ffffff",font=("Arial",10))
    subheading2.grid(row=6,column=1,columnspan=2)

    itemEn = Entry(proWindow,width=30)
    itemEn.grid(row=2,column=1,columnspan=3)

    enter = Button(proWindow, text="Submit",bg="#334455",font=("Arial",12),fg="#ffffff",command=submit)
    enter.grid(row=4,column=1,columnspan=2)

    results = Text(proWindow,height=1,width=23)
    results.grid(row=7,column=1,columnspan=2)

    returnButton = Button(proWindow, text="Return",bg="#990011",font=("Arial",10),fg="#ffffff",command=back)
    returnButton.grid(row=9,columnspan=2)          
            
main() 
