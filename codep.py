import tkinter as tk
from tkinter import messagebox

gia = {"phong": 0.0, "dv": 0.0, "dien": 0.0, "nuoc": 0.0}
ds_phong = {}  # {ten_phong: {"btn": Button, "thanh_vien": [ {ten, tuoi, que, sdt} ]}}


def placeholder(e, goi_y):
  e.insert(0, goi_y)
  e.config(fg="gray")
  e.bind(
      "<FocusIn>",
      lambda _: (
          e.delete(0, tk.END),
          e.config(fg="black"),
      ) if e.get() == goi_y and e.cget("fg") == "gray" else None,
  )
  e.bind(
      "<FocusOut>",
      lambda _: (e.insert(0, goi_y), e.config(fg="gray"))
      if not e.get().strip()
      else None,
  )


def so(e, goi_y):
  v = e.get().strip()
  return 0.0 if (not v or v == goi_y) else float(v)


def ve_lai_nut_phong():
  for i, info in enumerate(ds_phong.values()):
    info["btn"].grid(row=i // 3, column=i % 3, padx=4, pady=4)


def bang_gia():
  w = tk.Toplevel(root)
  w.title("Bảng giá")
  entries, labels, hints = (
      [],
      ["Tiền phòng", "Tiền dịch vụ", "Tiền điện", "Tiền nước"],
      ["VD: 2500000", "VD: 100000", "VD: 3500", "VD: 25000"],
  )
  for i, (lb, h) in enumerate(zip(labels, hints)):
    tk.Label(w, text=lb).grid(row=i, column=0, padx=6, pady=4, sticky="w")
    e = tk.Entry(w, width=18)
    e.grid(row=i, column=1, padx=6, pady=4)
    placeholder(e, h)
    entries.append(e)

  def luu():
    try:
      for k, e, h in zip(gia, entries, hints):
        gia[k] = so(e, h)
      messagebox.showinfo("OK", "Đã lưu bảng giá", parent=w)
      w.destroy()
    except ValueError:
      messagebox.showerror("Lỗi", "Chỉ nhập số!", parent=w)

  tk.Button(w, text="Lưu", command=luu).grid(row=4, column=0, columnspan=2, pady=8)


def mo_thanh_vien(ten_p):
  w = tk.Toplevel(root)
  w.title(f"Thành viên - Phòng {ten_p}")
  f = tk.Frame(w)
  f.pack(padx=8, pady=8)
  fields = [
      ("Tên:", "VD: Nguyễn Văn A"),
      ("Tuổi:", "VD: 20"),
      ("Quê quán:", "VD: Nam Định"),
      ("SĐT:", "VD: 0912345678"),
  ]
  inputs = []
  for r, (lb, h) in enumerate(fields):
    tk.Label(f, text=lb).grid(row=r, column=0, sticky="w", pady=2)
    e = tk.Entry(f, width=22)
    e.grid(row=r, column=1, padx=4, pady=2)
    placeholder(e, h)
    inputs.append(e)

  lst = tk.Listbox(w, width=46, height=6)
  lst.pack(padx=8, pady=4)
  tv_list = ds_phong[ten_p]["thanh_vien"]

  def cap_nhat_list():
    lst.delete(0, tk.END)
    for i, tv in enumerate(tv_list, 1):
      lst.insert(
          tk.END,
          f"{i}. {tv['ten']} | {tv['tuổi']}t | {tv['que']} | {tv['sdt']}",
      )

  def them_tv():
    vals = [
        "" if (not e.get().strip() or e.get().strip() == h) else e.get().strip()
        for e, (_, h) in zip(inputs, fields)
    ]
    if not vals[0]:
      messagebox.showwarning("Chú ý", "Vui lòng nhập tên thành viên!", parent=w)
      return
    tv_list.append(
        {"ten": vals[0], "tuổi": vals[1], "que": vals[2], "sdt": vals[3]}
    )
    for e, (_, h) in zip(inputs, fields):
      e.delete(0, tk.END)
      placeholder(e, h)
    cap_nhat_list()

  def xoa_tv():
    sel = lst.curselection()
    if sel:
      tv_list.pop(sel[0])
      cap_nhat_list()

  cap_nhat_list()
  tk.Button(f, text="Thêm thành viên", command=them_tv).grid(
      row=4, column=0, columnspan=2, pady=6
  )
  tk.Button(w, text="Xóa thành viên đã chọn", command=xoa_tv).pack(pady=(0, 8))


def mo_phong(ten_p):
  if ten_p not in ds_phong:
    return
  w = tk.Toplevel(root)
  w.title(f"Phòng {ten_p}")
  tk.Label(w, text="Số điện:").grid(row=0, column=0, padx=6, pady=4, sticky="w")
  e_dien = tk.Entry(w, width=16)
  e_dien.grid(row=0, column=1, padx=6, pady=4)
  placeholder(e_dien, "VD: 50")
  tk.Label(w, text="Số nước:").grid(row=1, column=0, padx=6, pady=4, sticky="w")
  e_nuoc = tk.Entry(w, width=16)
  e_nuoc.grid(row=1, column=1, padx=6, pady=4)
  placeholder(e_nuoc, "VD: 3")
  kq = tk.Label(w, text="Tổng: 0 VNĐ", fg="blue")
  kq.grid(row=4, column=0, columnspan=2, pady=6)

  def tinh():
    try:
      tong = (
          so(e_dien, "VD: 50") * gia["dien"]
          + so(e_nuoc, "VD: 3") * gia["nuoc"]
          + gia["dv"]
          + gia["phong"]
      )
      kq.config(text=f"Tổng: {tong:,.0f} VNĐ")
    except ValueError:
      messagebox.showerror("Lỗi", "Chỉ nhập số!", parent=w)

  tk.Button(w, text="Tính tiền", command=tinh).grid(
      row=2, column=0, columnspan=2, pady=4
  )
  tk.Button(
      w, text="Thông tin thành viên", command=lambda: mo_thanh_vien(ten_p)
  ).grid(row=3, column=0, columnspan=2, pady=4)


def lay_ten_hop_le():
  p = ten.get().strip()
  return "" if (not p or p == "VD: P101") else p


def them_phong():
  p = lay_ten_hop_le()
  if not p or p in ds_phong:
    return
  btn = tk.Button(
      khung_ds, text=p, width=10, command=lambda x=p: mo_phong(x)
  )
  ds_phong[p] = {"btn": btn, "thanh_vien": []}
  ve_lai_nut_phong()
  ten.delete(0, tk.END)
  root.focus()


def xoa_phong():
  p = lay_ten_hop_le()
  if p not in ds_phong:
    messagebox.showwarning("Chú ý", "Nhập đúng số phòng đang có để xóa!")
    return
  ds_phong[p]["btn"].destroy()
  del ds_phong[p]
  ve_lai_nut_phong()
  ten.delete(0, tk.END)
  root.focus()


root = tk.Tk()
root.title("Quản Lý Phòng Trọ")
root.geometry("400x280")
tk.Button(root, text="Bảng giá", command=bang_gia).place(x=5, y=5)
tk.Label(root, text="Quản Lý Phòng", font=("Arial", 12, "bold")).pack(pady=(28, 5))
khung = tk.Frame(root)
khung.pack()
tk.Label(khung, text="Phòng số:").grid(row=0, column=0, padx=4)
ten = tk.Entry(khung, width=15)
ten.grid(row=0, column=1, padx=4)
placeholder(ten, "VD: P101")
tk.Button(khung, text="Thêm", command=them_phong).grid(row=0, column=2, padx=2)
tk.Button(khung, text="Xóa phòng", command=xoa_phong).grid(row=0, column=3, padx=2)
khung_ds = tk.Frame(root)
khung_ds.pack(pady=12)
root.mainloop()