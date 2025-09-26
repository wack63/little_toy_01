import random
import tkinter as tk
from tkinter import messagebox
from PIL import Image, ImageTk  # 用來顯示圖片

class GuessNumberGame:
    def __init__(self, root, start_img_path):
        self.root = root
        self.root.title("猜數字遊戲")
        self.root.geometry("400x400")

        self.start_img_path = start_img_path
        self.start_screen()  # 先顯示開始畫面

    def start_screen(self):
        # 清空視窗
        for widget in self.root.winfo_children():
            widget.destroy()

        # 顯示圖片
        img = Image.open(self.start_img_path)
        img = img.resize((400, 300))  # 調整大小
        self.start_img = ImageTk.PhotoImage(img)

        self.img_label = tk.Label(self.root, image=self.start_img)
        self.img_label.pack()

        # 開始按鈕
        start_button = tk.Button(self.root, text="開始遊戲", font=("Arial", 16), command=self.start_game)
        start_button.pack(pady=20)

    def start_game(self):
        self.answer = random.randint(1, 10)
        self.hp = 3

        for widget in self.root.winfo_children():
            widget.destroy()

        tk.Label(self.root, text="猜 1-10 的數字！", font=("Arial", 14)).pack(pady=10)

        self.entry = tk.Entry(self.root)
        self.entry.pack()

        self.button = tk.Button(self.root, text="猜！", command=self.check_guess)
        self.button.pack(pady=5)

        self.hp_label = tk.Label(self.root, text=f"剩餘 HP：{self.hp}", font=("Arial", 12))
        self.hp_label.pack()

        self.hint_label = tk.Label(self.root, text="", font=("Arial", 12))
        self.hint_label.pack(pady=5)

    def check_guess(self):
        try:
            guess = int(self.entry.get())
        except ValueError:
            messagebox.showwarning("錯誤", "請輸入數字！")
            return

        if guess == self.answer:
            self.show_end_screen(win=True)
        else:
            self.hp -= 1
            if self.hp > 0:
                self.hp_label.config(text=f"剩餘 HP：{self.hp}")
                self.hint_label.config(text="太大了！" if guess > self.answer else "太小了！")
            else:
                self.show_end_screen(win=False)

        self.entry.delete(0, tk.END)

    def show_end_screen(self, win):
        for widget in self.root.winfo_children():
            widget.destroy()

        img = Image.open(self.start_img_path)
        img = img.resize((400, 300))
        self.end_img = ImageTk.PhotoImage(img)

        tk.Label(self.root, image=self.end_img).pack()

        text = "✅ 你贏了！" if win else f"❌ 你輸了！答案是 {self.answer}"
        tk.Label(self.root, text=text, font=("Arial", 14)).pack(pady=10)

        restart_button = tk.Button(self.root, text="再玩一次", font=("Arial", 12), command=self.start_game)
        restart_button.pack(pady=5)

        quit_button = tk.Button(self.root, text="離開遊戲", font=("Arial", 12), command=self.root.destroy)
        quit_button.pack(pady=5)

# 啟動遊戲
root = tk.Tk()
game = GuessNumberGame(root, "C:/Users/ollieho/Downloads/成都羅麗.png")  # 用你的圖片
root.mainloop()
