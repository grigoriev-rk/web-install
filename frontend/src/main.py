import tkinter as tk
from app import RutokenInstallerApp

def main():
    """Точка входа GUI приложения"""
    try:
        root = tk.Tk()
        app = RutokenInstallerApp(root)
        root.mainloop()
    except Exception as e:
        print(f"Ошибка запуска приложения: {e}")
        input("Нажмите Enter для выхода...")

if __name__ == "__main__":
    main()

