import tkinter as tk

from db.connection import init_database
from ui.app import PetApp


def main() -> None:
    init_database()
    root = tk.Tk()
    PetApp(root)
    root.mainloop()


if __name__ == "__main__":
    main()
