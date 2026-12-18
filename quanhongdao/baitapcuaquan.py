from tkinter import *
window = Tk()
window.title('Ứng dụng chuyển đổi giữa các thang đo nhiệt độ (°C, °F, K) bằng Python Tkinter')
window.geometry('460x280')

def doi_ve_c(giatri,donvi):
    if donvi == '°C':
        return giatri
    elif donvi == 'K':
        return giatri - 273
    elif donvi == '°F':
        return (giatri - 32) * 5 / 9

def chuyen_tu_c(do_c,donvi):
    if donvi == '°C':
        return do_c
    if donvi == 'K':
        return do_c + 273
    if donvi == '°F':
        return do_c * 9 / 5 + 32
    
def chuyendoi():
    a = ent.get()
    try:
        giatri=float(a)
    except ValueError:
        lb_ket_qua.config(text='kết quả: vui lòng nhập số')
        return
    dv_tu = chon_tu.get()
    dv_sang = chon_sang.get()

    do_c = doi_ve_c(giatri, dv_tu)
    if do_c < -273.15:
        lb_ket_qua.config(text="Kết quả: Nhiệt độ dưới độ không tuyệt đối!")
        return

    ket_qua = chuyen_tu_c(do_c, dv_sang)
    lb_ket_qua.config(text=f"Kết quả: {ket_qua:.2f} {dv_sang}")

    
def xoa():
    ent.delete(0,END)



lb = Label(window, text='Nhập giá trị nhiệt độ:',font='aria 13')
lb.pack()

ent = Entry(window,font='aria', width= 15 )
ent.pack()

chon_tu = StringVar(value='°C')
chon_sang = StringVar(value='K')

lb1 = Label(window,text='từ')
lb1.place(x=50, y=100)

lb2 = Label(window,text='sang')
lb2.place(x=320, y=100)
                           
donvi = ['°C','K','°F']

for index in range(len(donvi)):
    radio = Radiobutton(window,text=donvi[index],value=donvi[index],variable=chon_tu)
    radio.place(x=80, y=70 + index * 30)

for index in range(len(donvi)):
    radio = Radiobutton(window,text=donvi[index],value=donvi[index],variable=chon_sang)
    radio.place(x=350, y=70 + index * 30)

bt1 = Button(window,text='chuyển đổi',font='aria ',command=chuyendoi,bg='green')
bt1.place(x=80,y=160)

bt2 = Button(window,text='xóa',font='aria ',command=xoa,bg='red')
bt2.place(x=300,y=160)

lb_ket_qua =Label(window, text="Kết quả: ", font=("Arial", 12, "bold"))
lb_ket_qua.place(x=100,y=220)

window.mainloop()