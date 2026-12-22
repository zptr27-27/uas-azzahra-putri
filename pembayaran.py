
import tkinter as tk
from tkinter import ttk, messagebox
from datetime import datetime
import os
import sys
import subprocess


class Pembayaran:

    def __init__(self, root):
        self.root = root
        self.root.title("Aplikasi Pembayaran")
        self.root.geometry("850x620")
        self.root.configure(bg="#eeeeee")
        self.root.resizable(False, False)

        self.total = 17248

        self.tunai = tk.StringVar(value="20000")
        self.kredit = tk.StringVar(value="0")
        self.debit = tk.StringVar(value="0")
        self.kartu_kredit = tk.StringVar(value="0")
        self.deposit = tk.StringVar(value="0")

        self.total_bayar = tk.StringVar(value="20.000,00")
        self.kembali = tk.StringVar(value="2.752,00")

        self.tampilan()

    # Format Rupiah
    def format_rupiah(self, angka):
        return f"{angka:,.2f}".replace(",", "#").replace(".", ",").replace("#", ".")

    # Membuat input
    def buat_input(self, frame, label, variabel, baris, kolom):
        tk.Label(
            frame,
            text=label,
            font=("Arial", 11),
            bg="#eeeeee"
        ).grid(row=baris, column=kolom, sticky="w", pady=10)

        tk.Entry(
            frame,
            textvariable=variabel,
            font=("Arial", 11),
            width=20,
            justify="right"
        ).grid(row=baris, column=kolom + 1, padx=5)

    # Tampilan utama
    def tampilan(self):

        tk.Label(
            self.root,
            text="APLIKASI PEMBAYARAN",
            font=("Arial", 20, "bold"),
            bg="#eeeeee",
            fg="#172554"
        ).pack(pady=15)

        frame = tk.LabelFrame(
            self.root,
            text=" Pembayaran ",
            font=("Arial", 11),
            bg="#eeeeee",
            padx=20,
            pady=15
        )
        frame.pack(fill="both", expand=True, padx=20, pady=10)

        # Total transaksi
        tk.Label(
            frame,
            text="Total :",
            font=("Arial", 16, "bold"),
            bg="#eeeeee"
        ).grid(row=0, column=0, sticky="w", pady=10)

        tk.Label(
            frame,
            text=self.format_rupiah(self.total),
            font=("Arial", 30, "bold"),
            bg="white",
            width=20,
            anchor="e"
        ).grid(row=0, column=1, columnspan=3, sticky="ew")

        # Input pembayaran
        self.buat_input(frame, "Tunai :", self.tunai, 1, 0)
        self.buat_input(frame, "Kredit :", self.kredit, 2, 0)
        self.buat_input(frame, "Kartu Debit :", self.debit, 3, 0)
        self.buat_input(frame, "Kartu Kredit :", self.kartu_kredit, 4, 0)
        self.buat_input(frame, "Deposit :", self.deposit, 1, 2)

        # Bank debit
        tk.Label(
            frame,
            text="Bank Debit :",
            bg="#eeeeee"
        ).grid(row=3, column=2)

        self.bank_debit = ttk.Combobox(
            frame,
            values=["BCA", "BRI", "BNI", "Mandiri"],
            width=17,
            state="readonly"
        )
        self.bank_debit.grid(row=3, column=3, padx=5)

        # Bank kredit
        tk.Label(
            frame,
            text="Bank Kredit :",
            bg="#eeeeee"
        ).grid(row=4, column=2)

        self.bank_kredit = ttk.Combobox(
            frame,
            values=["BCA", "BRI", "BNI", "Mandiri"],
            width=17,
            state="readonly"
        )
        self.bank_kredit.grid(row=4, column=3, padx=5)

        # Tombol hitung
        tk.Button(
            frame,
            text="HITUNG PEMBAYARAN",
            font=("Arial", 11, "bold"),
            bg="#2563EB",
            fg="white",
            activebackground="#1D4ED8",
            activeforeground="white",
            command=self.hitung
        ).grid(row=5, column=0, columnspan=4, pady=20)

        # Total bayar
        tk.Label(
            frame,
            text="Total Bayar :",
            font=("Arial", 13, "bold"),
            bg="#eeeeee"
        ).grid(row=6, column=0, sticky="w")

        tk.Label(
            frame,
            textvariable=self.total_bayar,
            font=("Arial", 20, "bold"),
            bg="#d1d5db",
            width=20
        ).grid(row=6, column=1, columnspan=3, sticky="ew")

        # Kembalian
        tk.Label(
            frame,
            text="Kembali :",
            font=("Arial", 13, "bold"),
            bg="#eeeeee"
        ).grid(row=7, column=0, sticky="w", pady=15)

        tk.Label(
            frame,
            textvariable=self.kembali,
            font=("Arial", 20, "bold"),
            bg="#d1d5db",
            width=20
        ).grid(row=7, column=1, columnspan=3, sticky="ew")

        # Tombol simpan + cetak
        tk.Button(
            frame,
            text="Simpan + Cetak",
            width=18,
            font=("Arial", 11, "bold"),
            bg="#7C3AED",
            fg="white",
            activebackground="#6D28D9",
            activeforeground="white",
            command=self.simpan_cetak
        ).grid(row=8, column=0, pady=25)

        # Tombol simpan
        tk.Button(
            frame,
            text="Simpan",
            width=18,
            font=("Arial", 11, "bold"),
            bg="#0891B2",
            fg="white",
            activebackground="#0E7490",
            activeforeground="white",
            command=self.simpan
        ).grid(row=8, column=1, pady=25)

        # Tombol batal
        tk.Button(
            frame,
            text="Batal",
            width=15,
            font=("Arial", 11, "bold"),
            bg="#DC2626",
            fg="white",
            activebackground="#B91C1C",
            activeforeground="white",
            command=self.batal
        ).grid(row=8, column=2, pady=25)

    # Mengambil data pembayaran
    def ambil_data(self):
        nilai = [
            self.tunai.get(),
            self.kredit.get(),
            self.debit.get(),
            self.kartu_kredit.get(),
            self.deposit.get()
        ]

        angka = [float(x.strip() or 0) for x in nilai]

        if any(x < 0 for x in angka):
            raise ValueError

        bayar = sum(angka)
        kembali = bayar - self.total

        return angka, bayar, kembali

    # Hitung pembayaran
    def hitung(self):
        try:
            angka, bayar, kembali = self.ambil_data()

            self.total_bayar.set(self.format_rupiah(bayar))
            self.kembali.set(self.format_rupiah(kembali))

            if kembali < 0:
                messagebox.showwarning(
                    "Peringatan",
                    "Pembayaran masih kurang!"
                )
            else:
                messagebox.showinfo(
                    "Berhasil",
                    "Pembayaran berhasil dihitung!"
                )

        except ValueError:
            messagebox.showerror(
                "Kesalahan",
                "Masukkan nominal angka yang benar!"
            )

    # Membuat isi struk
    def buat_struk(self, angka, bayar, kembali):
        tanggal = datetime.now().strftime("%d-%m-%Y %H:%M:%S")

        return f"""
====================================
          BUKTI PEMBAYARAN
====================================

Tanggal : {tanggal}

------------------------------------
Total Transaksi : Rp{self.format_rupiah(self.total)}

RINCIAN PEMBAYARAN
------------------------------------
Tunai           : Rp{self.format_rupiah(angka[0])}
Kredit          : Rp{self.format_rupiah(angka[1])}
Kartu Debit     : Rp{self.format_rupiah(angka[2])}
Kartu Kredit    : Rp{self.format_rupiah(angka[3])}
Deposit         : Rp{self.format_rupiah(angka[4])}

Bank Debit      : {self.bank_debit.get() or "-"}
Bank Kredit     : {self.bank_kredit.get() or "-"}

------------------------------------
Total Bayar     : Rp{self.format_rupiah(bayar)}
Kembalian       : Rp{self.format_rupiah(kembali)}
====================================

             TERIMA KASIH
====================================
"""

    # Menyimpan struk
    def simpan_file(self, struk):
        nama_file = "struk_pembayaran.txt"

        with open(nama_file, "w", encoding="utf-8") as file:
            file.write(struk)

        return os.path.abspath(nama_file)

    # Menampilkan bukti pembayaran
    def tampilkan_struk(self, struk):
        jendela = tk.Toplevel(self.root)
        jendela.title("Bukti Pembayaran")
        jendela.geometry("480x580")
        jendela.configure(bg="#eeeeee")

        tk.Label(
            jendela,
            text="BUKTI PEMBAYARAN",
            font=("Arial", 16, "bold"),
            bg="#eeeeee"
        ).pack(pady=10)

        area = tk.Text(
            jendela,
            font=("Courier New", 10),
            width=52,
            height=25
        )
        area.pack(padx=10, pady=10)

        area.insert("1.0", struk)
        area.config(state="disabled")

        # Tombol cetak struk
        tk.Button(
            jendela,
            text="CETAK STRUK",
            font=("Arial", 12, "bold"),
            bg="#EA580C",
            fg="white",
            activebackground="#C2410C",
            activeforeground="white",
            width=20,
            command=lambda: self.cetak_struk(struk)
        ).pack(pady=15)

    # Proses cetak
    def cetak_struk(self, struk):
        try:
            path = self.simpan_file(struk)

            if sys.platform == "win32":
                os.startfile(path, "print")
            else:
                subprocess.run(["lp", path], check=True)

            messagebox.showinfo(
                "Cetak",
                "Struk berhasil dikirim ke printer."
            )

        except Exception as e:
            messagebox.showerror(
                "Gagal Cetak",
                f"Gagal mencetak struk: {e}\n\n"
                "Pastikan printer sudah terpasang."
            )

    # Simpan dan cetak
    def simpan_cetak(self):
        try:
            angka, bayar, kembali = self.ambil_data()

            if kembali < 0:
                messagebox.showwarning(
                    "Peringatan",
                    "Pembayaran masih kurang!"
                )
                return

            self.total_bayar.set(self.format_rupiah(bayar))
            self.kembali.set(self.format_rupiah(kembali))

            struk = self.buat_struk(angka, bayar, kembali)
            self.simpan_file(struk)
            self.tampilkan_struk(struk)

        except ValueError:
            messagebox.showerror(
                "Kesalahan",
                "Masukkan nominal pembayaran dengan benar!"
            )

    # Simpan pembayaran
    def simpan(self):
        try:
            angka, bayar, kembali = self.ambil_data()

            if kembali < 0:
                messagebox.showwarning(
                    "Peringatan",
                    "Pembayaran masih kurang!"
                )
                return

            struk = self.buat_struk(angka, bayar, kembali)
            self.simpan_file(struk)

            messagebox.showinfo(
                "Berhasil",
                "Bukti pembayaran berhasil disimpan!"
            )

        except ValueError:
            messagebox.showerror(
                "Kesalahan",
                "Masukkan nominal dengan benar!"
            )

    # Batalkan transaksi
    def batal(self):
        self.tunai.set("0")
        self.kredit.set("0")
        self.debit.set("0")
        self.kartu_kredit.set("0")
        self.deposit.set("0")

        self.bank_debit.set("")
        self.bank_kredit.set("")

        self.total_bayar.set("0,00")
        self.kembali.set("0,00")

        messagebox.showinfo(
            "Batal",
            "Transaksi berhasil direset!"
        )


# Program utama
if __name__ == "__main__":
    root = tk.Tk()
    app = Pembayaran(root)
    root.mainloop()
