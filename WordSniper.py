from customtkinter import *
from PIL import Image, ImageTk
from tkinter import Canvas
import pygame
import random as rd
from datetime import date,timedelta
from english_words import get_english_words_set
root=CTk()
pygame.mixer.init()
pygame.mixer.music.load(r'bg_music.mp3')
pygame.mixer.music.set_volume(0.3)
pygame.mixer.music.play(-1)
root.geometry("750x425")
set_appearance_mode('dark')
valid=[]
actualdate=date.today()
allwords=["APPLE", "BEACH", "BRAIN", "BREAD", "BRICK", "BRUSH", "CHAIR", "CHESS", "CLOUD", "COAST", "CRANE", "CROWN", "DANCE", "DREAM", "DRINK", "EARTH", "EMPTY", "ENJOY", "EQUAL", "FAITH", "FIELD", "FLAME", "FLOOR", "FLUTE", "FOCUS", "FORCE", "FRAME", "FRESH", "FRONT", "FRUIT", "GHOST", "GIANT", "GLASS", "GLOBE", "GOOSE", "GRACE", "GRADE", "GRAIN", "GRAPE", "GRASS", "GREEN", "GROUP", "GUARD", "GUEST", "GUIDE", "HEART", "HEAVY", "HONEY", "HORSE", "HOTEL", "HOUSE", "HUMAN", "IMAGE", "INDEX", "INPUT", "JUDGE", "JUICE", "KNIFE", "LAUGH", "LAYER", "LEARN", "LEMON", "LEVEL", "LIGHT", "LIMIT", "LUCKY", "LUNCH", "MAGIC", "MAJOR", "MARCH", "MATCH", "METAL", "MODEL", "MONEY", "MONTH", "MOUSE", "MOUTH", "MUSIC", "NIGHT", "NOISE", "NORTH", "NOVEL", "NURSE", "OCEAN", "OFFER", "ORDER", "PAINT", "PAPER", "PARTY", "PEACE", "PHONE", "PHOTO", "PIANO", "PIECE", "PILOT", "PIZZA", "PLACE", "PLANE", "PLANT", "PLATE", "POINT", "POWER", "PRESS", "PRICE", "PRIDE", "PRIZE", "PROOF", "QUEEN", "QUICK", "QUIET", "RADIO", "RAISE", "RANGE", "REACH", "RIVER", "ROBOT", "ROUND", "ROUTE", "ROYAL", "SCALE", "SCENE", "SCORE", "SENSE", "SHADE", "SHAKE", "SHAPE", "SHARE", "SHARK", "SHEEP", "SHEET", "SHELF", "SHELL", "SHIFT", "SHINE", "SHIRT", "SHOCK", "SHORE", "SHORT", "SIGHT", "SKILL", "SLEEP", "SMILE", "SMOKE", "SNAKE", "SOLID", "SOUND", "SOUTH", "SPACE", "SPEED", "SPORT", "STAGE", "STAIN", "STAND", "START", "STATE", "STEAM", "STEEL", "STONE", "STORE", "STORM", "STORY", "STUDY", "STYLE", "SUGAR", "SWEET", "SWORD", "TABLE", "TASTE", "TEACH", "THANK", "THEME", "TIGER", "TITLE", "TODAY", "TOUCH", "TOWER", "TRACK", "TRADE", "TRAIN", "TREAT", "TREND", "TRUCK", "TRUST", "TRUTH", "UNCLE", "UNION", "VALUE", "VIDEO", "VISIT", "VOICE", "WATCH", "WATER", "WHEEL", "WHITE", "WORLD", "WRITE", "YOUNG", "YOUTH"]
hints = ['This word has 2 vowels, and its middle letter is P.', 'Count 2 vowels; the letter in the centre is A.', 'There are 2 vowels, with A in the middle.', 'It contains 2 vowels, and the central letter is E.', 'This word has 1 vowel, and its middle letter is I.', 'Count 1 vowel; the letter in the centre is U.', 'There are 2 vowels, with A in the middle.', 'It contains 1 vowel, and the central letter is E.', 'This word has 2 vowels, and its middle letter is O.', 'Count 2 vowels; the letter in the centre is A.', 'There are 2 vowels, with A in the middle.', 'It contains 1 vowel, and the central letter is O.', 'This word has 2 vowels, and its middle letter is N.', 'Count 2 vowels; the letter in the centre is E.', 'There are 1 vowel, with I in the middle.', 'It contains 2 vowels, and the central letter is R.', 'This word has 1 vowel, and its middle letter is P.', 'Count 2 vowels; the letter in the centre is J.', 'There are 3 vowels, with U in the middle.', 'It contains 2 vowels, and the central letter is I.', 'This word has 2 vowels, and its middle letter is E.', 'Count 2 vowels; the letter in the centre is A.', 'There are 2 vowels, with O in the middle.', 'It contains 2 vowels, and the central letter is U.', 'This word has 2 vowels, and its middle letter is C.', 'Count 2 vowels; the letter in the centre is R.', 'There are 2 vowels, with A in the middle.', 'It contains 1 vowel, and the central letter is E.', 'This word has 1 vowel, and its middle letter is O.', 'Count 2 vowels; the letter in the centre is U.', 'There are 1 vowel, with O in the middle.', 'It contains 2 vowels, and the central letter is A.', 'This word has 1 vowel, and its middle letter is A.', 'Count 2 vowels; the letter in the centre is O.', 'There are 3 vowels, with O in the middle.', 'It contains 2 vowels, and the central letter is A.', 'This word has 2 vowels, and its middle letter is A.', 'Count 2 vowels; the letter in the centre is A.', 'There are 2 vowels, with A in the middle.', 'It contains 1 vowel, and the central letter is A.', 'This word has 2 vowels, and its middle letter is E.', 'Count 2 vowels; the letter in the centre is O.', 'There are 2 vowels, with A in the middle.', 'It contains 2 vowels, and the central letter is E.', 'This word has 3 vowels, and its middle letter is I.', 'Count 2 vowels; the letter in the centre is A.', 'There are 2 vowels, with A in the middle.', 'It contains 2 vowels, and the central letter is N.', 'This word has 2 vowels, and its middle letter is R.', 'Count 2 vowels; the letter in the centre is T.', 'There are 3 vowels, with U in the middle.', 'It contains 2 vowels, and the central letter is M.', 'This word has 3 vowels, and its middle letter is A.', 'Count 2 vowels; the letter in the centre is D.', 'There are 2 vowels, with P in the middle.', 'It contains 2 vowels, and the central letter is D.', 'This word has 3 vowels, and its middle letter is I.', 'Count 2 vowels; the letter in the centre is I.', 'There are 2 vowels, with U in the middle.', 'It contains 2 vowels, and the central letter is Y.', 'This word has 2 vowels, and its middle letter is A.', 'Count 2 vowels; the letter in the centre is M.', 'There are 2 vowels, with V in the middle.', 'It contains 1 vowel, and the central letter is G.', 'This word has 2 vowels, and its middle letter is M.', 'Count 1 vowel; the letter in the centre is C.', 'There are 1 vowel, with N in the middle.', 'It contains 2 vowels, and the central letter is G.', 'This word has 2 vowels, and its middle letter is J.', 'Count 1 vowel; the letter in the centre is R.', 'There are 1 vowel, with T in the middle.', 'It contains 2 vowels, and the central letter is T.', 'This word has 2 vowels, and its middle letter is D.', 'Count 2 vowels; the letter in the centre is N.', 'There are 1 vowel, with N in the middle.', 'It contains 3 vowels, and the central letter is U.', 'This word has 2 vowels, and its middle letter is U.', 'Count 2 vowels; the letter in the centre is S.', 'There are 1 vowel, with G in the middle.', 'It contains 3 vowels, and the central letter is I.', 'This word has 1 vowel, and its middle letter is R.', 'Count 2 vowels; the letter in the centre is V.', 'There are 2 vowels, with R in the middle.', 'It contains 3 vowels, and the central letter is E.', 'This word has 2 vowels, and its middle letter is F.', 'Count 2 vowels; the letter in the centre is D.', 'There are 2 vowels, with I in the middle.', 'It contains 2 vowels, and the central letter is P.', 'This word has 1 vowel, and its middle letter is R.', 'Count 3 vowels; the letter in the centre is A.', 'There are 2 vowels, with O in the middle.', 'It contains 2 vowels, and the central letter is O.', 'This word has 3 vowels, and its middle letter is A.', 'Count 3 vowels; the letter in the centre is E.', 'There are 2 vowels, with L in the middle.', 'It contains 2 vowels, and the central letter is Z.', 'This word has 2 vowels, and its middle letter is A.', 'Count 2 vowels; the letter in the centre is A.', 'There are 1 vowel, with A in the middle.', 'It contains 2 vowels, and the central letter is A.', 'This word has 2 vowels, and its middle letter is I.', 'Count 2 vowels; the letter in the centre is W.', 'There are 1 vowel, with E in the middle.', 'It contains 2 vowels, and the central letter is I.', 'This word has 2 vowels, and its middle letter is I.', 'Count 2 vowels; the letter in the centre is I.', 'There are 2 vowels, with O in the middle.', 'It contains 3 vowels, and the central letter is E.', 'This word has 2 vowels, and its middle letter is I.', 'Count 3 vowels; the letter in the centre is I.', 'There are 3 vowels, with D in the middle.', 'It contains 3 vowels, and the central letter is I.', 'This word has 2 vowels, and its middle letter is N.', 'Count 2 vowels; the letter in the centre is A.', 'There are 2 vowels, with V in the middle.', 'It contains 2 vowels, and the central letter is B.', 'This word has 2 vowels, and its middle letter is U.', 'Count 3 vowels; the letter in the centre is U.', 'There are 2 vowels, with Y in the middle.', 'It contains 2 vowels, and the central letter is A.', 'This word has 2 vowels, and its middle letter is E.', 'Count 2 vowels; the letter in the centre is O.', 'There are 2 vowels, with N in the middle.', 'It contains 2 vowels, and the central letter is A.', 'This word has 2 vowels, and its middle letter is A.', 'Count 2 vowels; the letter in the centre is A.', 'There are 2 vowels, with A in the middle.', 'It contains 1 vowel, and the central letter is A.', 'This word has 2 vowels, and its middle letter is E.', 'Count 2 vowels; the letter in the centre is E.', 'There are 1 vowel, with E in the middle.', 'It contains 1 vowel, and the central letter is E.', 'This word has 1 vowel, and its middle letter is I.', 'Count 2 vowels; the letter in the centre is I.', 'There are 1 vowel, with I in the middle.', 'It contains 1 vowel, and the central letter is O.', 'This word has 2 vowels, and its middle letter is O.', 'Count 1 vowel; the letter in the centre is O.', 'There are 1 vowel, with G in the middle.', 'It contains 1 vowel, and the central letter is I.', 'This word has 2 vowels, and its middle letter is E.', 'Count 2 vowels; the letter in the centre is I.', 'There are 2 vowels, with O in the middle.', 'It contains 2 vowels, and the central letter is A.', 'This word has 2 vowels, and its middle letter is L.', 'Count 2 vowels; the letter in the centre is U.', 'There are 2 vowels, with U in the middle.', 'It contains 2 vowels, and the central letter is A.', 'This word has 2 vowels, and its middle letter is E.', 'Count 1 vowel; the letter in the centre is O.', 'There are 2 vowels, with A in the middle.', 'It contains 2 vowels, and the central letter is A.', 'This word has 1 vowel, and its middle letter is A.', 'Count 1 vowel; the letter in the centre is A.', 'There are 2 vowels, with A in the middle.', 'It contains 2 vowels, and the central letter is E.', 'This word has 2 vowels, and its middle letter is E.', 'Count 2 vowels; the letter in the centre is O.', 'There are 2 vowels, with O in the middle.', 'It contains 1 vowel, and the central letter is O.', 'This word has 1 vowel, and its middle letter is O.', 'Count 1 vowel; the letter in the centre is U.', 'There are 1 vowel, with Y in the middle.', 'It contains 2 vowels, and the central letter is G.', 'This word has 2 vowels, and its middle letter is E.', 'Count 1 vowel; the letter in the centre is O.', 'There are 2 vowels, with B in the middle.', 'It contains 2 vowels, and the central letter is S.', 'This word has 2 vowels, and its middle letter is A.', 'Count 1 vowel; the letter in the centre is A.', 'There are 2 vowels, with E in the middle.', 'It contains 2 vowels, and the central letter is G.', 'This word has 2 vowels, and its middle letter is T.', 'Count 2 vowels; the letter in the centre is D.', 'There are 2 vowels, with U in the middle.', 'It contains 2 vowels, and the central letter is W.', 'This word has 1 vowel, and its middle letter is A.', 'Count 2 vowels; the letter in the centre is A.', 'There are 2 vowels, with A in the middle.', 'It contains 2 vowels, and the central letter is E.', 'This word has 1 vowel, and its middle letter is E.', 'Count 1 vowel; the letter in the centre is U.', 'There are 1 vowel, with U in the middle.', 'It contains 1 vowel, and the central letter is U.', 'This word has 2 vowels, and its middle letter is C.', 'Count 3 vowels; the letter in the centre is I.', 'There are 3 vowels, with L in the middle.', 'It contains 3 vowels, and the central letter is D.', 'This word has 2 vowels, and its middle letter is S.', 'Count 3 vowels; the letter in the centre is I.', 'There are 1 vowel, with T in the middle.', 'It contains 2 vowels, and the central letter is T.', 'This word has 2 vowels, and its middle letter is E.', 'Count 2 vowels; the letter in the centre is I.', 'There are 1 vowel, with R in the middle.', 'It contains 2 vowels, and the central letter is I.', 'This word has 2 vowels, and its middle letter is U.', 'Count 2 vowels; the letter in the centre is U.']
print(len(allwords),len(hints))
testing=get_english_words_set(['web2'],lower=True)
for w in testing:
    if len(w)==5:
        valid.append(w.upper())
today = date.today()
imgs = []
def reset():
    global valid, imgs,actualdate
    imgs.clear()
    word=rd.Random(str(today)).choice(allwords)
    alph = [c for c in "ABCDEFGHIJKLMNOPQRSTUVWXYZ" if c not in word]
    bomb = rd.choice(alph).upper()
    dic = dict()
    letter = []
    start = []
    end = []
    for w in word:
        letter += w
        start += 'A'
        end += 'Z'
    dic['letter'] = letter
    dic['start'] = start
    dic['end'] = end

    c = Canvas(root, bg='#0e0f14', height=700, width=1200, borderwidth=0, highlightthickness=0)
    c.place(x=0, y=0)

    title = Image.open(r"title.png")
    t = ImageTk.PhotoImage(title)
    c.create_image(0, 0, image=t, anchor='nw')

    datee = Image.open(r"date.png")
    datee = datee.resize((500, 66))
    d = ImageTk.PhotoImage(datee)
    c.create_image(10, 104, image=d, anchor='nw')
    CTkLabel(root, text=str(today.strftime('%d - %m - %y')), bg_color='#19222b', height=25).place(x=100, y=80)

    ammo = Image.open(r"ammo.png")
    a = ImageTk.PhotoImage(ammo)
    c.create_image(510, 110, image=a, anchor='nw')
    xx = 655

    bullet = Image.open(r"bullet.png")
    ba = ImageTk.PhotoImage(bullet)
    bu = []
    for i in range(7):
        bung = c.create_image(xx, 128, image=ba, anchor='nw')
        imgs.append(bung)
        bu.append(bung)
        xx += 13

    locked = []
    llabel = []
    llabel2 = []
    label2 = []
    x = 20
    ll = Image.open(r"locked.png")
    l = ImageTk.PhotoImage(ll)
    for i in range(5):
        imgs.append(l)
        storage = c.create_image(x, 180, image=l, anchor='nw')
        locked.append(storage)

        lbal = CTkLabel(root, text='', fg_color='#111d29', bg_color='#111d29', height=10, font=('arial', 15))
        c.create_window(x + 99, 310, window=lbal)
        llabel.append(lbal)

        lbal2 = CTkLabel(root, text='A - Z', fg_color='#111d29', bg_color='#111d29', height=10, font=('arial', 15))
        jj = c.create_window(x + 99, 255, window=lbal2)
        llabel2.append(lbal2)
        label2.append(jj)
        x += 220
    unlock = Image.open(r"unlocked.png")
    uni = ImageTk.PhotoImage(unlock)

    entry = Image.open(r"entry.png")
    e = ImageTk.PhotoImage(entry)
    c.create_image(10, 450, image=e, anchor='nw')


    do = Image.open(r"try.png")
    doit = ImageTk.PhotoImage(do)

    simu = Image.open(r"simulate.png")
    ss = ImageTk.PhotoImage(simu)
    def next_day():
        pygame.mixer.Sound(r"spawn.mp3").play()
        global today
        today=today+timedelta(days=1)
        c.delete('all')
        for widgets in root.winfo_children():
            widgets.destroy()
        reset()
    b=CTkButton(root,image=ss,text='',fg_color='#111820',bg_color='#111820',hover_color='#111820',command=next_day)
    b.place(x=560,y=10)
    def check():
        pygame.mixer.Sound(r"bullet.mp3").play()
        target = typee.get().strip().upper()
        if target and target.isalpha():
            if target=='HINT':
                frame = CTkFrame(root, width=700, height=50, border_color='white', fg_color='#111820', border_width=1)
                frame.place(x=25, y=370)
                riddle = CTkLabel(frame, text=hints[allwords.index(word)], font=("Segoe Script", 15))
                riddle.place(relx=0.5, rely=0.5, anchor="center")

            if len(target) == 5 and target in valid:
                if target==word:
                    c.delete(bu[-1])
                    bu.pop()
                    with open('streak.txt', 'a+') as f:
                        f.seek(0)
                        content=f.read().strip()
                        streak=(int(content) if content else 0)+1
                        f.seek(0)
                        f.truncate()
                        f.write(str(streak))
                    for jgj in root.winfo_children():
                        if jgj not in (c, b):
                            jgj.destroy()
                    win = Image.open(r"win.png")
                    pygame.mixer.Sound(r"congratulations.mp3").play()
                    win = win.resize((1120, 600))
                    w3 = ImageTk.PhotoImage(win)
                    imgs.append(w3)
                    c.create_image(0, 0, image=w3, anchor='nw')
                    simu_resized = simu.resize((290, 70))
                    sssmall = ImageTk.PhotoImage(simu_resized)
                    imgs.append(sssmall)
                    b.configure(image=sssmall,fg_color='#010b12',bg_color='#010b12')
                    b.place(x=285, y=330)
                    f = 102
                    for ii in range(5):
                        CTkLabel(root, text=word[ii], font=('Segoe UI', 16, 'bold')).place(x=f, y=180)
                        f += 47
                    CTkLabel(root, text=bomb, font=('Segoe UI', 16, 'bold'), fg_color='#3e2d1d').place(x=f + 274, y=185)
                    CTkLabel(root, text=str(streak), font=('Segoe UI', 16, 'bold'), fg_color='#05131d',height=10).place(x=102+82,y=299)
                    CTkLabel(root, text=str(len(bu)), font=('Segoe UI', 13), fg_color='#05131d',height=10).place(x=102+200, y=300)
                    CTkLabel(root, text=str(7-len(bu)), font=('Segoe UI', 13), fg_color='#05131d',height=10).place(x=102+349, y=300)

                    return
                elif bomb in target and len(bu) > 2:
                    c.delete(bu.pop())
                    c.delete(bu.pop())
                elif len(bu) > 1 and bomb not in target:
                    c.delete(bu[-1])
                    bu.pop()
                else:
                    c.delete('all')
                    for jgj in root.winfo_children():
                        if jgj not in (c,b):
                            jgj.destroy()
                    lost = Image.open(r"lose.jpg")
                    lost=lost.resize((1120, 600))
                    l3 = ImageTk.PhotoImage(lost)
                    imgs.append(l3)
                    c.create_image(0,0,image=l3, anchor='nw')
                    simu_resized=simu.resize((290, 70))
                    sssmall=ImageTk.PhotoImage(simu_resized)
                    imgs.append(sssmall)
                    b.configure(image=sssmall)
                    b.place(x=285, y=335)
                    f = 105

                    for ii in range(5):
                        CTkLabel(root, text=word[ii], font=('Segoe UI', 16, 'bold')).place(x=f, y=185)
                        f += 47
                    CTkLabel(root, text=bomb, font=('Segoe UI', 16, 'bold'), fg_color='#3e2d1d').place(x=f + 271, y=185)
                    with open('streak.txt', 'a+') as f:
                        f.seek(0)
                        f.truncate()
                        f.write(str(0))
                    pygame.mixer.Sound(r"losing.mp3").play()
                    return
                for tt in range(len(target)):
                    if target[tt] == word[tt]:
                        c.itemconfig(locked[tt], image=uni)
                        llabel[tt].configure(fg_color='#153524')
                        c.itemconfigure(label2[tt], state='hidden')
                    else:
                        c.itemconfig(locked[tt], image=l)
                        llabel[tt].configure(fg_color='#111d29')
                        c.itemconfigure(label2[tt], state='normal')
                        if ord(target[tt]) < ord(word[tt]):
                            if chr(ord(target[tt]) + 1).upper() > dic['start'][tt].upper():
                                dic['start'][tt] = chr(ord(target[tt]) + 1).upper()
                        if ord(target[tt]) > ord(word[tt]):
                            if chr(ord(target[tt]) - 1) < dic['end'][tt].upper():
                                dic['end'][tt] = chr(ord(target[tt]) - 1).upper()
                        llabel2[tt].configure(text=f"{dic['start'][tt]} - {dic['end'][tt]}")

                    llabel2[tt].configure(text=f'{dic['start'][tt]} - {dic['end'][tt]}')
                    llabel[tt].configure(text=target[tt])

    button = CTkButton(root, image=doit, text='', command=check, fg_color='black', hover_color='black')
    button.place(x=430, y=290)
    typee = CTkEntry(root, font=('Segoe UI', 16), placeholder_text="Need a clue? Enter 'Hint' below!", width=380, height=30,bg_color='#192028', fg_color='#192028', border_color='#192028')
    typee.place(x=30, y=315)
    imgs.extend([t, d, a, ba, l, uni, e, doit,ss])
def times():
    global actualdate,today
    if date.today() != actualdate:
        actualdate = date.today()
        today = actualdate
        for widgets in root.winfo_children():
            widgets.destroy()
        reset()
    root.after(6000, times)
reset()
times()
root.mainloop()