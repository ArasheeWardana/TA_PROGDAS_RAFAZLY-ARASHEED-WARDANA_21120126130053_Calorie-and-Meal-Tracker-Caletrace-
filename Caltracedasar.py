import tkinter as tk
from tkinter import ttk, messagebox
from collections import deque

# =====================================================================
# MODUL 5: OOP 1 (Class, Object, Constructor, Encapsulation)
# =====================================================================
class User:
    def __init__(self, nama: str, berat: float, tinggi: float, usia: int, gender: str):
        self.__nama = nama
        self.__berat = berat
        self.__tinggi = tinggi
        self.__usia = usia
        self.__gender = gender

    def get_nama(self) -> str:
        return self.__nama

    def get_berat(self) -> float:
        return self.__berat

    # MODUL 4 & MODUL 2: Method & Pengkondisian (Rumus BMR)
    def hitung_target_kalori(self) -> float:
        if self.__gender == "Pria":
            bmr = (10 * self.__berat) + (6.25 * self.__tinggi) - (5 * self.__usia) + 5
        else:
            bmr = (10 * self.__berat) + (6.25 * self.__tinggi) - (5 * self.__usia) - 161
        return round(bmr * 1.375, 1)


class Meal:
    def __init__(self, kategori: str, nama_makanan: str, kalori: float):
        self.__kategori = kategori
        self.__nama_makanan = nama_makanan
        self.__kalori = kalori

    def get_kalori(self) -> float:
        return self.__kalori

    def info(self) -> str:
        return f"[{self.__kategori}] {self.__nama_makanan}  •  {self.__kalori} kkal"


# =====================================================================
# MODUL 8: GUI STANDAR (Tkinter) + MODUL 7: STACK & QUEUE
# =====================================================================
class CalorieTrackerApp:
    def __init__(self, root: tk.Tk):
        self.root = root
        self.root.title("CalTrace - Your Calorie Meal Tracker")
        self.root.geometry("1400x900")
        self.root.resizable(True, True)

        # MODUL 1: Variabel & Tipe Data
        self.current_user = None
        self.target_kalori = 0.0

        # MODUL 7: Stack (LIFO untuk Undo) & Queue (FIFO rekaman kronologis)
        self.riwayat_stack = []
        self.jadwal_queue = deque()
        self.slot_inputs = {}

        # Container Utama
        self.container = tk.Frame(self.root)
        self.container.pack(fill="both", expand=True)

        self.page1 = tk.Frame(self.container, padx=40, pady=40)
        self.page2 = tk.Frame(self.container, padx=20, pady=20)

        self.build_page1()
        self.build_page2()
        self.show_page(self.page1)

    # MODUL 4: Function perpindahan halaman
    def show_page(self, page: tk.Frame):
        self.page1.pack_forget()
        self.page2.pack_forget()
        page.pack(fill="both", expand=True)

    # -----------------------------------------------------------------
    # HALAMAN 1: PROFIL PENGGUNA
    # -----------------------------------------------------------------
    def build_page1(self):
        tk.Label(self.page1, text="CalTrace", font=("Arial", 28, "bold"), fg="#00A832").pack(anchor="w", pady=(0, 5))
        tk.Label(self.page1, text="Isi data profil kamu di bawah:", font=("Arial", 12), fg="#555555").pack(anchor="w", pady=(0, 20))

        form_frame = tk.Frame(self.page1)
        form_frame.pack(anchor="w")

        self.entry_nama = self._buat_field(form_frame, "Nama Panggilan:", 0)
        self.entry_berat = self._buat_field(form_frame, "Berat Badan (kg):", 1)
        self.entry_tinggi = self._buat_field(form_frame, "Tinggi Badan (cm):", 2)
        self.entry_usia = self._buat_field(form_frame, "Usia (tahun):", 3)

        # Gender
        lbl_g = tk.Label(form_frame, text="Jenis Kelamin:", font=("Arial", 10), pady=8)
        lbl_g.grid(row=4, column=0, sticky="w")
        self.combo_gender = ttk.Combobox(form_frame, values=["Pria", "Wanita"], state="readonly", width=18)
        self.combo_gender.current(0)
        self.combo_gender.grid(row=4, column=1, pady=8, ipady=3)

        btn_hitung = tk.Button(
            self.page1, text="Hitung Target Kalori  →", font=("Arial", 11, "bold"),
            bg="#1E4620", fg="white", padx=20, pady=10, relief="flat",
            command=self.proses_profil
        )
        btn_hitung.pack(anchor="w", pady=30)

    def _buat_field(self, parent, label_text, row):
        tk.Label(parent, text=label_text, font=("Arial", 10), pady=6).grid(row=row, column=0, sticky="w")
        entry = tk.Entry(parent, width=22, font=("Arial", 10))
        entry.grid(row=row, column=1, pady=6, ipady=4)
        return entry

    def proses_profil(self):
        try:
            nama = self.entry_nama.get().strip()
            berat = float(self.entry_berat.get())
            tinggi = float(self.entry_tinggi.get())
            usia = int(self.entry_usia.get())
            gender = self.combo_gender.get()

            # MODUL 2: Validasi Input Pengkondisian
            if not nama or berat <= 0 or tinggi <= 0 or usia <= 0:
                raise ValueError

            self.current_user = User(nama, berat, tinggi, usia, gender)
            self.target_kalori = self.current_user.hitung_target_kalori()

            self.lbl_sapaan.config(text=f"Halo, {self.current_user.get_nama()}!")
            self.lbl_sub.config(text=f"Target: {self.target_kalori} kkal/hari")
            self.perbarui_dashboard()
            self.show_page(self.page2)

        except ValueError:
            messagebox.showerror("Error", "Pastikan semua kolom terisi dengan angka yang valid!")

    # -----------------------------------------------------------------
    # HALAMAN 2: DASHBOARD TRACKER (4 SLOT WAKTU MAKAN + UNDO)
    # -----------------------------------------------------------------
    def build_page2(self):
        # Top Header
        top_frame = tk.Frame(self.page2)
        top_frame.pack(fill="x", pady=(0, 10))

        self.lbl_sapaan = tk.Label(top_frame, text="Halo, User!", font=("Arial", 18, "bold"))
        self.lbl_sapaan.pack(anchor="w")
        self.lbl_sub = tk.Label(top_frame, text="Target Harian Aktif", font=("Arial", 10), fg="gray")
        self.lbl_sub.pack(anchor="w")

        btn_back = tk.Button(top_frame, text="← Ubah Profil", command=lambda: self.show_page(self.page1))
        btn_back.pack(anchor="e")

        # Banner Ringkasan
        banner = tk.Frame(self.page2, bg="#333333", padx=20, pady=15)
        banner.pack(fill="x", pady=10)

        self.lbl_target_val = tk.Label(banner, text="Target: 0 kkal", font=("Arial", 12, "bold"), fg="white", bg="#333333")
        self.lbl_target_val.pack(anchor="w")
        self.lbl_masuk_val = tk.Label(banner, text="Masuk: 0 kkal", font=("Arial", 12, "bold"), fg="#8BC34A", bg="#333333")
        self.lbl_masuk_val.pack(anchor="w")
        self.lbl_sisa_val = tk.Label(banner, text="Sisa: 0 kkal", font=("Arial", 12, "bold"), fg="white", bg="#333333")
        self.lbl_sisa_val.pack(anchor="w")

        self.lbl_status = tk.Label(banner, text="Status: Belum ada data", font=("Arial", 11, "bold"), fg="white", bg="#333333", pady=5)
        self.lbl_status.pack(anchor="w")

        # Container 4 Slot Waktu Makan
        grid_container = tk.Frame(self.page2)
        grid_container.pack(fill="x", pady=10)

        kategori_order = ["Sarapan", "Makan Siang", "Makan Malam", "Cemilan"]

        for idx, kat in enumerate(kategori_order):
            frame_slot = tk.LabelFrame(grid_container, text=kat.upper(), padx=10, pady=10, font=("Arial", 9, "bold"))
            frame_slot.pack(side="left", fill="both", expand=True, padx=4)

            tk.Label(frame_slot, text="Menu:").pack(anchor="w")
            txt_menu = tk.Entry(frame_slot, width=15)
            txt_menu.pack(fill="x", pady=2)

            tk.Label(frame_slot, text="Kalori (kkal):").pack(anchor="w")
            txt_kal = tk.Entry(frame_slot, width=15)
            txt_kal.pack(fill="x", pady=2, ipady=2)

            btn_add = tk.Button(
                frame_slot, text="+ Tambah", bg="#1E4620", fg="white", relief="flat",
                command=lambda k=kat: self.tambah_makanan(k)
            )
            btn_add.pack(pady=8, fill="x")

            self.slot_inputs[kat] = (txt_menu, txt_kal)

        # Area Riwayat & Undo
        hist_frame = tk.Frame(self.page2)
        hist_frame.pack(fill="both", expand=True)

        header_hist = tk.Frame(hist_frame)
        header_hist.pack(fill="x", pady=5)
        tk.Label(header_hist, text="Catatan Asupan Hari Ini", font=("Arial", 11, "bold")).pack(side="left")

        # Tombol Undo Kecil (MODUL 7: Stack LIFO Pop)
        btn_undo = tk.Button(header_hist, text="↺ Undo", bg="#E0E0E0", relief="flat", command=self.undo_aksi)
        btn_undo.pack(side="right")

        self.listbox_riwayat = tk.Listbox(hist_frame, height=8, font=("Arial", 10))
        self.listbox_riwayat.pack(fill="both", expand=True)

    # -----------------------------------------------------------------
    # LOGIKA PROGRAM (METHOD, STACK & PERULANGAN)
    # -----------------------------------------------------------------
    def tambah_makanan(self, kategori: str):
        txt_menu, txt_kal = self.slot_inputs[kategori]
        try:
            nama = txt_menu.get().strip()
            kal = float(txt_kal.get())

            if not nama or kal <= 0:
                raise ValueError

            item_baru = Meal(kategori, nama, kal)
            self.riwayat_stack.append(item_baru)
            self.jadwal_queue.append(item_baru)

            txt_menu.delete(0, "end")
            txt_kal.delete(0, "end")
            self.perbarui_dashboard()

        except ValueError:
            messagebox.showerror("Input Error", f"Masukkan nama menu dan angka kalori yang valid di {kategori}.")

    def undo_aksi(self):
        if not self.riwayat_stack:
            messagebox.showinfo("Undo", "Riwayat asupan masih kosong.")
            return

        # POP dari Stack (Menghapus data terakhir)
        item_dihapus = self.riwayat_stack.pop()
        if self.jadwal_queue:
            self.jadwal_queue.pop()

        self.perbarui_dashboard()
        messagebox.showinfo("Undo Berhasil", f"Dibatalkan: {item_dihapus.info()}")

    def perbarui_dashboard(self):
        # MODUL 3: Perulangan (For Loop) untuk render list & jumlahkan kalori
        self.listbox_riwayat.delete(0, tk.END)
        total = 0.0

        for idx, meal in enumerate(self.riwayat_stack, start=1):
            self.listbox_riwayat.insert(tk.END, f"{idx}. {meal.info()}")
            total += meal.get_kalori()

        sisa = round(self.target_kalori - total, 1)

        self.lbl_target_val.config(text=f"Target: {self.target_kalori} kkal")
        self.lbl_masuk_val.config(text=f"Masuk: {round(total, 1)} kkal")
        self.lbl_sisa_val.config(text=f"Sisa: {max(0.0, sisa)} kkal")

        # MODUL 2: Pengkondisian (If-Elif-Else untuk status color grading standar)
        if total == 0:
            self.lbl_status.config(text="Status: Belum ada data", fg="white")
            self.lbl_masuk_val.config(fg="#8BC34A")
        elif total < self.target_kalori:
            self.lbl_status.config(text=f"Status: Kurang {sisa} kkal lagi", fg="#8BC34A")
            self.lbl_masuk_val.config(fg="#8BC34A")
        elif total == self.target_kalori:
            self.lbl_status.config(text="Status: Pas Ideal!", fg="#4CAF50")
            self.lbl_masuk_val.config(fg="#4CAF50")
        else:
            kelebihan = round(total - self.target_kalori, 1)
            self.lbl_status.config(text=f"Status: Kelebihan (+{kelebihan} kkal)!", fg="#FF5722")
            self.lbl_masuk_val.config(fg="#FF5722")


if __name__ == "__main__":
    root = tk.Tk()
    app = CalorieTrackerApp(root)
    root.mainloop()