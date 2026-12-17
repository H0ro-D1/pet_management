import tkinter as tk
from tkinter import ttk, messagebox
from services.pet_service import PetService
SORT_OPTIONS = {
    "ID": "id",
    "Кличка": "name",
    "Вид": "species",
    "Дата рождения": "birth",
    "Дата смерти": "death",
}
class PetApp:
    def __init__(self, root: tk.Tk) -> None:
        self.root = root
        self.root.title("Система учёта домашних животных")
        self.root.geometry("1050x600")
        self.service = PetService()
        self._build_search_bar()
        self._build_toolbar()
        self._build_table()
        self.load_pets()
    def _build_search_bar(self) -> None:
        frame = tk.Frame(self.root, pady=5)
        frame.pack(fill=tk.X, padx=10)
        tk.Label(frame, text="Поиск:").pack(side=tk.LEFT)
        self.search_entry = tk.Entry(frame, width=25)
        self.search_entry.pack(side=tk.LEFT, padx=5)
        self.search_entry.bind(
            "<Return>",
            lambda e: self.load_pets(self.search_entry.get().strip()),
        )
        tk.Button(
            frame, text="Найти", width=10,
            command=lambda: self.load_pets(
                self.search_entry.get().strip()
            ),
        ).pack(side=tk.LEFT, padx=2)
        tk.Button(
            frame, text="Сбросить", width=10,
            command=self.reset_search,
        ).pack(side=tk.LEFT, padx=2)
        tk.Label(frame, text="Вид:").pack(side=tk.LEFT, padx=(15, 0))
        self.species_filter = tk.Entry(frame, width=15)
        self.species_filter.pack(side=tk.LEFT, padx=5)
        tk.Label(frame, text="Сортировка:").pack(
            side=tk.LEFT, padx=(15, 0),
        )
        self.sort_box = ttk.Combobox(
            frame, values=list(SORT_OPTIONS.keys()), width=15,
            state="readonly",
        )
        self.sort_box.set("ID")
        self.sort_box.pack(side=tk.LEFT, padx=5)
    def _build_toolbar(self) -> None:
        frame = tk.Frame(self.root, pady=5)
        frame.pack(fill=tk.X, padx=10)
        tk.Button(
            frame, text="Добавить", width=15,
            command=self.open_add_window,
        ).pack(side=tk.LEFT, padx=5)
        tk.Button(
            frame, text="Редактировать", width=15,
            command=self.edit_selected,
        ).pack(side=tk.LEFT, padx=5)
        tk.Button(
            frame, text="Обновить", width=15,
            command=lambda: self.load_pets(
                self.search_entry.get().strip()
            ),
        ).pack(side=tk.LEFT, padx=5)
        tk.Button(
            frame, text="Удалить", width=15,
            command=self.delete_selected,
        ).pack(side=tk.LEFT, padx=5)
        tk.Button(
            frame, text="Процедуры", width=15,
            command=self.open_procedures_window,
        ).pack(side=tk.LEFT, padx=5)
        tk.Button(
            frame, text="Владельцы", width=15,
            command=self.open_owners_window,
        ).pack(side=tk.LEFT, padx=5)
    def _build_table(self) -> None:
        columns = (
            "id", "name", "owner", "species",
            "sex", "birth", "death",
        )
        self.tree = ttk.Treeview(
            self.root, columns=columns, show="headings", height=20,
        )
        self.tree.pack(fill=tk.BOTH, expand=True, padx=10, pady=5)
        headers = {
            "id": "ID", "name": "Кличка", "owner": "Хозяин",
            "species": "Вид", "sex": "Пол",
            "birth": "Дата рождения", "death": "Дата смерти",
        }
        for col, text in headers.items():
            self.tree.heading(col, text=text)
            self.tree.column(col, width=120, anchor=tk.CENTER)
        self.tree.bind("<Double-1>", self.on_double_click)
    def load_pets(self, search_term: str = "") -> None:
        for row in self.tree.get_children():
            self.tree.delete(row)
        species = self.species_filter.get().strip() or None
        sort_by = SORT_OPTIONS.get(self.sort_box.get(), "id")
        try:
            rows = self.service.list_pets(
                search=search_term or None,
                species=species, sort_by=sort_by,
            )
        except Exception as err:
            messagebox.showerror("Ошибка", str(err))
            return
        for row in rows:
            death = row["death"] or "—"
            birth = row["birth"] or ""
            sex = row["sex"] or ""
            self.tree.insert(
                "", tk.END,
                values=(
                    row["id"], row["name"], row["owner"] or "",
                    row["species"] or "", sex, birth, death,
                ),
            )
    def reset_search(self) -> None:
        self.search_entry.delete(0, tk.END)
        self.species_filter.delete(0, tk.END)
        self.sort_box.set("ID")
        self.load_pets()
    def open_add_window(self) -> None:
        self.open_form_window()
    def edit_selected(self) -> None:
        selected = self.tree.selection()
        if not selected:
            messagebox.showwarning("Внимание", "Выберите питомца")
            return
        values = self.tree.item(selected[0], "values")
        self.open_form_window(values)
    def on_double_click(self, event) -> None:
        self.edit_selected()
    def open_form_window(self, values=None) -> None:
        win = tk.Toplevel(self.root)
        win.title("Редактировать" if values else "Добавить питомца")
        win.geometry("460x460")
        win.grab_set()
        try:
            owners = self.service.list_owners()
        except Exception:
            owners = []
        owner_map = {f"{o.id} — {o.full_name}": o.id for o in owners}
        tk.Label(win, text="Владелец:").grid(
            row=0, column=0, padx=10, pady=6, sticky=tk.W,
        )
        owner_box = ttk.Combobox(
            win, values=list(owner_map.keys()),
            width=30, state="readonly",
        )
        owner_box.grid(row=0, column=1, padx=10, pady=6)
        tk.Label(win, text="Кличка:").grid(
            row=1, column=0, padx=10, pady=6, sticky=tk.W,
        )
        name_entry = tk.Entry(win, width=32)
        name_entry.grid(row=1, column=1, padx=10, pady=6)
        tk.Label(win, text="Вид:").grid(
            row=2, column=0, padx=10, pady=6, sticky=tk.W,
        )
        species_box = tk.Entry(win, width=32)
        species_box.grid(row=2, column=1, padx=10, pady=6)
        tk.Label(win, text="Пол (м/ж):").grid(
            row=3, column=0, padx=10, pady=6, sticky=tk.W,
        )
        sex_box = tk.Entry(win, width=32)
        sex_box.grid(row=3, column=1, padx=10, pady=6)
        tk.Label(win, text="Дата рождения:").grid(
            row=4, column=0, padx=10, pady=6, sticky=tk.W,
        )
        birth_entry = tk.Entry(win, width=32)
        birth_entry.grid(row=4, column=1, padx=10, pady=6)
        tk.Label(win, text="Дата смерти:").grid(
            row=5, column=0, padx=10, pady=6, sticky=tk.W,
        )
        death_entry = tk.Entry(win, width=32)
        death_entry.grid(row=5, column=1, padx=10, pady=6)
        if values:
            for label, oid in owner_map.items():
                if len(values) > 7 and oid == int(values[7]):
                    owner_box.set(label)
                    break
            name_entry.insert(0, values[1])
            species_box.insert(0, values[3])
            sex_box.insert(0, values[4])
            birth_entry.insert(0, values[5] or "")
            if values[6] and values[6] != "—":
                death_entry.insert(0, values[6])
        def save() -> None:
            if not owner_box.get():
                messagebox.showwarning("Внимание", "Выберите владельца")
                return
            owner_id = owner_map.get(owner_box.get())
            name = name_entry.get().strip()
            species = species_box.get().strip()
            sex_code = sex_box.get().strip().lower()
            birth = birth_entry.get().strip() or None
            death = death_entry.get().strip() or None
            try:
                if values:
                    self.service.edit_pet(
                        int(values[0]), owner_id, name,
                        species, sex_code, birth, death,
                    )
                else:
                    self.service.add_pet(
                        owner_id, name, species,
                        sex_code, birth, death,
                    )
                win.destroy()
                self.load_pets(self.search_entry.get().strip())
            except ValueError as err:
                messagebox.showwarning("Проверка данных", str(err))
            except Exception as err:
                messagebox.showerror("Ошибка БД", str(err))
        tk.Button(
            win, text="Сохранить", width=20, command=save,
        ).grid(row=6, column=0, columnspan=2, pady=15)
    def delete_selected(self) -> None:
        selected = self.tree.selection()
        if not selected:
            messagebox.showwarning("Внимание", "Выберите питомца")
            return
        pet_id = self.tree.item(selected[0], "values")[0]
        if not messagebox.askyesno(
            "Подтверждение", f"Удалить питомца с ID {pet_id}?",
        ):
            return
        try:
            self.service.remove_pet(int(pet_id))
            self.load_pets(self.search_entry.get().strip())
        except Exception as err:
            messagebox.showerror("Ошибка", str(err))
    def open_procedures_window(self) -> None:
        selected = self.tree.selection()
        if not selected:
            messagebox.showwarning("Внимание", "Выберите питомца")
            return
        pet_id = int(self.tree.item(selected[0], "values")[0])
        win = tk.Toplevel(self.root)
        win.title(f"Процедуры питомца #{pet_id}")
        win.geometry("700x450")
        win.grab_set()
        cols = ("id", "title", "date", "cost", "notes")
        tree = ttk.Treeview(win, columns=cols, show="headings", height=12)
        tree.pack(fill=tk.BOTH, expand=True, padx=10, pady=5)
        for c, t in zip(
            cols, ("ID", "Название", "Дата", "Стоимость", "Заметки"),
        ):
            tree.heading(c, text=t)
            tree.column(c, width=110, anchor=tk.CENTER)
        form = tk.Frame(win)
        form.pack(fill=tk.X, padx=10, pady=5)
        tk.Label(form, text="Название:").grid(
            row=0, column=0, sticky=tk.W, padx=5, pady=2,
        )
        title_entry = tk.Entry(form, width=40)
        title_entry.grid(row=0, column=1, padx=5, pady=2)
        tk.Label(form, text="Дата (ГГГГ-ММ-ДД):").grid(
            row=1, column=0, sticky=tk.W, padx=5, pady=2,
        )
        date_entry = tk.Entry(form, width=40)
        date_entry.grid(row=1, column=1, padx=5, pady=2)
        tk.Label(form, text="Стоимость:").grid(
            row=2, column=0, sticky=tk.W, padx=5, pady=2,
        )
        cost_entry = tk.Entry(form, width=40)
        cost_entry.grid(row=2, column=1, padx=5, pady=2)
        total_label = tk.Label(
            form, text="Итого: 0.00 ₽", font=("Arial", 11, "bold"),
        )
        total_label.grid(row=3, column=0, columnspan=2, pady=5)
        def reload() -> None:
            for r in tree.get_children():
                tree.delete(r)
            try:
                for p in self.service.pet_history(pet_id):
                    tree.insert(
                        "", tk.END,
                        values=(
                            p.id, p.title, p.proc_date,
                            p.cost, p.notes or "",
                        ),
                    )
                total = self.service.total_cost_by_pet(pet_id)
                total_label.config(text=f"Итого: {total:.2f} ₽")
            except Exception as err:
                messagebox.showerror("Ошибка", str(err))
        def add_proc() -> None:
            try:
                self.service.add_procedure(
                    pet_id,
                    title_entry.get().strip(),
                    date_entry.get().strip(),
                    cost_entry.get().strip() or "0",
                )
                title_entry.delete(0, tk.END)
                date_entry.delete(0, tk.END)
                cost_entry.delete(0, tk.END)
                reload()
            except ValueError as err:
                messagebox.showwarning("Проверка данных", str(err))
            except Exception as err:
                messagebox.showerror("Ошибка БД", str(err))
        def del_proc() -> None:
            sel = tree.selection()
            if not sel:
                messagebox.showwarning("Внимание", "Выберите процедуру")
                return
            proc_id = int(tree.item(sel[0], "values")[0])
            try:
                self.service.remove_procedure(proc_id)
                reload()
            except Exception as err:
                messagebox.showerror("Ошибка", str(err))
        btn_frame = tk.Frame(win)
        btn_frame.pack(fill=tk.X, padx=10, pady=5)
        tk.Button(
            btn_frame, text="Добавить", width=15, command=add_proc,
        ).pack(side=tk.LEFT, padx=5)
        tk.Button(
            btn_frame, text="Удалить выбранную", width=20,
            command=del_proc,
        ).pack(side=tk.LEFT, padx=5)
        reload()
    def open_owners_window(self) -> None:
        win = tk.Toplevel(self.root)
        win.title("Владельцы")
        win.geometry("700x450")
        win.grab_set()
        cols = ("id", "full_name", "phone", "email")
        tree = ttk.Treeview(win, columns=cols, show="headings", height=12)
        tree.pack(fill=tk.BOTH, expand=True, padx=10, pady=5)
        for c, t in zip(cols, ("ID", "ФИО", "Телефон", "Email")):
            tree.heading(c, text=t)
            tree.column(c, width=150, anchor=tk.CENTER)
        form = tk.Frame(win)
        form.pack(fill=tk.X, padx=10, pady=5)
        tk.Label(form, text="ФИО:").grid(
            row=0, column=0, sticky=tk.W, padx=5, pady=2,
        )
        name_entry = tk.Entry(form, width=40)
        name_entry.grid(row=0, column=1, padx=5, pady=2)
        tk.Label(form, text="Телефон:").grid(
            row=1, column=0, sticky=tk.W, padx=5, pady=2,
        )
        phone_entry = tk.Entry(form, width=40)
        phone_entry.grid(row=1, column=1, padx=5, pady=2)
        tk.Label(form, text="Email:").grid(
            row=2, column=0, sticky=tk.W, padx=5, pady=2,
        )
        email_entry = tk.Entry(form, width=40)
        email_entry.grid(row=2, column=1, padx=5, pady=2)
        def reload() -> None:
            for r in tree.get_children():
                tree.delete(r)
            try:
                for o in self.service.list_owners():
                    tree.insert(
                        "", tk.END,
                        values=(
                            o.id, o.full_name, o.phone,
                            o.email or "",
                        ),
                    )
            except Exception as err:
                messagebox.showerror("Ошибка", str(err))
        def add_owner() -> None:
            try:
                self.service.register_owner(
                    name_entry.get().strip(),
                    phone_entry.get().strip(),
                    email_entry.get().strip() or None,
                )
                name_entry.delete(0, tk.END)
                phone_entry.delete(0, tk.END)
                email_entry.delete(0, tk.END)
                reload()
            except ValueError as err:
                messagebox.showwarning("Проверка данных", str(err))
            except Exception as err:
                messagebox.showerror("Ошибка БД", str(err))
        def del_owner() -> None:
            sel = tree.selection()
            if not sel:
                messagebox.showwarning("Внимание", "Выберите владельца")
                return
            oid = int(tree.item(sel[0], "values")[0])
            if not messagebox.askyesno(
                "Подтверждение",
                "Удалить владельца и всех его питомцев?",
            ):
                return
            try:
                self.service.remove_owner(oid)
                reload()
                self.load_pets()
            except Exception as err:
                messagebox.showerror("Ошибка", str(err))
        btn_frame = tk.Frame(win)
        btn_frame.pack(fill=tk.X, padx=10, pady=5)
        tk.Button(
            btn_frame, text="Добавить", width=15, command=add_owner,
        ).pack(side=tk.LEFT, padx=5)
        tk.Button(
            btn_frame, text="Удалить выбранного", width=20,
            command=del_owner,
        ).pack(side=tk.LEFT, padx=5)
        reload()