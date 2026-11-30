# gui.py
import tkinter as tk
from tkinter import ttk, messagebox
from tkinter.font import Font

from knowledge_base import CATEGORIES
from inference_engine import InferenceEngine
from models import (CarProfile, Part, ReplacementRecord, default_profile,
                    profile_from_catalog, QUALITY_LABELS)
from profile_manager import ProfileManager
from car_catalog import catalog_tree, get_vehicle, all_engines, get_engine_by_label

BG         = "#0f1419"     
BG_PANEL   = "#1a2028"     
BG_INPUT   = "#232b35"     
BG_HOVER   = "#2d3743"     
FG         = "#e6edf3"     
FG_DIM     = "#8b98a8"     
BORDER     = "#2d3743"
ACCENT     = "#ff3c5f"     
ACCENT_DIM = "#a02840"
SUCCESS    = "#3ddc84"
WARNING    = "#f5a524"
INFO       = "#3b9eff"
CAR_GOLD   = "#d4a017"

FUEL_LABELS = {"petrol": "Бензин", "diesel": "Дизель", "hybrid": "Гибрид", "electric": "Электро"}
TRANS_LABELS = {"MT": "МКПП", "AT": "АКПП", "CVT": "Вариатор", "DCT": "Робот (DCT)"}
QUALITY_OPTIONS = ["budget", "normal", "premium"]


class App:
    def __init__(self, root):
        self.root = root
        self.root.title("⚙  AutoDiag — экспертная система диагностики")
        self.root.geometry("1100x780")
        self.root.minsize(980, 680)
        self.root.configure(bg=BG)

        self.pm = ProfileManager()
        self.engine = InferenceEngine()
        self.selected_profile = None
        self.selected_category = None
        self.current_symptom = None
        self.editing_profile = None

        self._setup_theme()
        self._build_menu()

        # Верхняя "приборная панель"
        self._build_top_bar()

        # Контейнер экранов
        self.container = tk.Frame(self.root, bg=BG)
        self.container.pack(fill="both", expand=True, padx=14, pady=(0, 12))

        # Нижний статус-бар
        self._build_status_bar()

        self._show_profile_screen()

    # ===================================================== ТЕМА
    def _setup_theme(self):
        style = ttk.Style()
        try:
            style.theme_use("clam")
        except tk.TclError:
            pass

        # Базовые стили
        style.configure(".", background=BG, foreground=FG, fieldbackground=BG_INPUT, bordercolor=BORDER)

        # TLabel
        style.configure("TLabel", background=BG, foreground=FG, font=("Segoe UI", 10))
        style.configure("Title.TLabel", background=BG, foreground=FG, font=("Segoe UI", 18, "bold"))
        style.configure("Sub.TLabel", background=BG, foreground=FG_DIM, font=("Segoe UI", 9))
        style.configure("Accent.TLabel", background=BG, foreground=ACCENT, font=("Segoe UI", 11, "bold"))
        style.configure("Q.TLabel", background=BG_PANEL, foreground=FG,
                        font=("Segoe UI", 14), wraplength=900, justify="center")
        style.configure("Issues.TLabel", background=BG_PANEL, foreground=WARNING,
                        font=("Segoe UI", 9), wraplength=900, justify="left")

        # TFrame
        style.configure("TFrame", background=BG)
        style.configure("Panel.TFrame", background=BG_PANEL, relief="flat")

        # TLabelframe (карточки)
        style.configure("TLabelframe", background=BG_PANEL, foreground=ACCENT,
                        bordercolor=BORDER, relief="solid", borderwidth=1)
        style.configure("TLabelframe.Label", background=BG_PANEL, foreground=ACCENT,
                        font=("Segoe UI", 10, "bold"))

        # Treeview (тёмный)
        style.configure("Dark.Treeview",
                        background=BG_PANEL, foreground=FG, fieldbackground=BG_PANEL,
                        bordercolor=BORDER, rowheight=28, font=("Segoe UI", 10), borderwidth=0)
        style.configure("Dark.Treeview.Heading",
                        background=BG_INPUT, foreground=ACCENT,
                        font=("Segoe UI", 10, "bold"), borderwidth=0, relief="flat")
        style.map("Dark.Treeview",
                  background=[("selected", ACCENT)],
                  foreground=[("selected", "white")])
        style.map("Dark.Treeview.Heading", background=[("active", BG_HOVER)])

        # Combobox (тёмный)
        style.configure("Dark.TCombobox",
                        fieldbackground=BG_INPUT, background=BG_INPUT,
                        foreground=FG, arrowcolor=ACCENT, bordercolor=BORDER,
                        lightcolor=BORDER, darkcolor=BORDER, selectbackground=ACCENT,
                        selectforeground="white")
        style.map("Dark.TCombobox",
                  fieldbackground=[("readonly", BG_INPUT), ("disabled", BG_PANEL)],
                  foreground=[("readonly", FG)],
                  bordercolor=[("focus", ACCENT)])

        # Entry
        style.configure("Dark.TEntry",
                        fieldbackground=BG_INPUT, foreground=FG,
                        bordercolor=BORDER, insertcolor=FG,
                        selectbackground=ACCENT, selectforeground="white")
        style.map("Dark.TEntry", bordercolor=[("focus", ACCENT)])

        # Spinbox
        style.configure("Dark.TSpinbox",
                        fieldbackground=BG_INPUT, background=BG_INPUT, foreground=FG,
                        arrowcolor=ACCENT, bordercolor=BORDER, insertcolor=FG)
        style.map("Dark.TSpinbox", bordercolor=[("focus", ACCENT)])

        # Прогресс-бар — «спидометр»
        style.configure("Speed.Horizontal.TProgressbar",
                        background=ACCENT, troughcolor=BG_INPUT,
                        bordercolor=BORDER, lightcolor=ACCENT, darkcolor=ACCENT_DIM,
                        thickness=14)

        # Выпадающий список combobox
        self.root.option_add("*TCombobox*Listbox.background", BG_INPUT)
        self.root.option_add("*TCombobox*Listbox.foreground", FG)
        self.root.option_add("*TCombobox*Listbox.selectBackground", ACCENT)
        self.root.option_add("*TCombobox*Listbox.selectForeground", "white")
        self.root.option_add("*TCombobox*Listbox.font", ("Segoe UI", 10))

    # ===================================================== МЕНЮ
    def _build_menu(self):
        menubar = tk.Menu(self.root, bg=BG_PANEL, fg=FG, activebackground=ACCENT,
                          activeforeground="white", bd=0, font=("Segoe UI", 10))

        def make_menu(items):
            m = tk.Menu(menubar, tearoff=0, bg=BG_PANEL, fg=FG,
                        activebackground=ACCENT, activeforeground="white",
                        bd=0, font=("Segoe UI", 10))
            for it in items:
                if it == "sep":
                    m.add_separator()
                else:
                    label, cmd, *acc = it
                    kwargs = {"label": label, "command": cmd}
                    if acc:
                        kwargs["accelerator"] = acc[0]
                    m.add_command(**kwargs)
            return m

        menubar.add_cascade(label="Файл", menu=make_menu([
            ("Профили", self._show_profile_screen, "Ctrl+P"),
            ("Новый профиль из каталога", self._create_from_catalog, "Ctrl+N"),
            ("Новый профиль вручную", self._create_manual),
            "sep",
            ("Выход", self.root.quit),
        ]))
        menubar.add_cascade(label="Диагностика", menu=make_menu([
            ("Быстрая диагностика", self._quick_start),
            ("Выбрать категорию", self._menu_goto_category),
        ]))
        menubar.add_cascade(label="Автомобиль", menu=make_menu([
            ("Редактор деталей", self._open_parts_editor),
            ("Сменить профиль", self._show_profile_screen),
        ]))
        menubar.add_cascade(label="Справка", menu=make_menu([
            ("Как пользоваться", self._show_help, "F1"),
            ("О программе", self._show_about),
        ]))
        self.root.config(menu=menubar)

        self.root.bind("<Control-p>", lambda e: self._show_profile_screen())
        self.root.bind("<Control-n>", lambda e: self._create_from_catalog())
        self.root.bind("<F1>", lambda e: self._show_help())

    def _menu_goto_category(self):
        if not self.selected_profile:
            messagebox.showinfo("Диагностика", "Сначала выберите профиль.")
            return
        self._show_category_screen()

    def _show_help(self):
        messagebox.showinfo("Как пользоваться",
            "1. Создайте профиль автомобиля (из каталога или вручную).\n"
            "2. Откройте редактор деталей — при создании все детали уже стоят заводские.\n"
            "3. Нажмите «Начать диагностику» и выберите категорию.\n"
            "4. Отвечайте на вопросы — чем больше ответов, тем точнее результат.\n\n"
            "Низкая уверенность в результате — не приговор, а подсказка: проверьте вручную.\n"
            "Профиль сохраняется и доступен для следующих диагностик.")

    def _show_about(self):
        messagebox.showinfo("О программе",
            "⚙ AutoDiag\n\n"
            "Экспертная система диагностики автомобиля\n"
            "Курсовой проект, Python + Tkinter\n"
            "Прямой вывод · продукционные правила · профили с деталями\n"
            "Тёмная тема · автомобильный стиль")

    # ===================================================== ВЕРХНЯЯ ПАНЕЛЬ
    def _build_top_bar(self):
        bar = tk.Frame(self.root, bg=BG_PANEL, height=64)
        bar.pack(fill="x", pady=(0, 6))
        bar.pack_propagate(False)

        # Красная "racing" полоса слева
        accent = tk.Frame(bar, bg=ACCENT, width=6)
        accent.pack(side="left", fill="y")

        # Логотип
        logo = tk.Frame(bar, bg=BG_PANEL)
        logo.pack(side="left", padx=18, pady=8)

        tk.Label(logo, text="⚙", font=("Segoe UI", 26, "bold"),
                 fg=ACCENT, bg=BG_PANEL).pack(side="left")
        title_f = tk.Frame(logo, bg=BG_PANEL)
        title_f.pack(side="left", padx=(12, 0))
        tk.Label(title_f, text="AUTODIAG", font=("Segoe UI", 16, "bold"),
                 fg=FG, bg=BG_PANEL).pack(anchor="w")
        tk.Label(title_f, text="expert system · автомобильная диагностика",
                 font=("Segoe UI", 8), fg=FG_DIM, bg=BG_PANEL).pack(anchor="w")

        # Правый угол — «LED-индикатор»
        right = tk.Frame(bar, bg=BG_PANEL)
        right.pack(side="right", padx=18)
        self.led_canvas = tk.Canvas(right, width=14, height=14, bg=BG_PANEL,
                                     highlightthickness=0)
        self.led_canvas.pack(side="right", padx=(6, 0))
        self.led_canvas.create_oval(2, 2, 12, 12, fill=SUCCESS, outline=SUCCESS, tags="led")
        tk.Label(right, text="ONLINE", font=("Consolas", 9, "bold"),
                 fg=SUCCESS, bg=BG_PANEL).pack(side="right")

    # ===================================================== СТАТУС-БАР
    def _build_status_bar(self):
        bar = tk.Frame(self.root, bg=BG_PANEL, height=28)
        bar.pack(fill="x", side="bottom")
        bar.pack_propagate(False)
        tk.Frame(bar, bg=BORDER, height=1).pack(fill="x", side="top")
        self.status_label = tk.Label(bar, text="Готов к работе",
                                      font=("Segoe UI", 9), fg=FG_DIM, bg=BG_PANEL,
                                      anchor="w", padx=12)
        self.status_label.pack(side="left", fill="y")

    def _set_status(self, text):
        if hasattr(self, "status_label"):
            self.status_label.config(text=text)

    # ===================================================== УТИЛИТЫ UI
    def _clear(self):
        for w in self.container.winfo_children():
            w.destroy()

    def _primary_btn(self, parent, text, command, width=16):
        b = tk.Button(parent, text=text, command=command,
                      bg=ACCENT, fg="white", activebackground=ACCENT_DIM,
                      activeforeground="white", relief="flat", bd=0,
                      font=("Segoe UI", 10, "bold"), cursor="hand2",
                      width=width, padx=10, pady=6)
        b.bind("<Enter>", lambda e: b.config(bg=ACCENT_DIM))
        b.bind("<Leave>", lambda e: b.config(bg=ACCENT))
        return b

    def _ghost_btn(self, parent, text, command, width=14):
        b = tk.Button(parent, text=text, command=command,
                      bg=BG_PANEL, fg=FG, activebackground=BG_HOVER,
                      activeforeground=ACCENT, relief="flat", bd=0,
                      font=("Segoe UI", 10), cursor="hand2",
                      width=width, padx=10, pady=6,
                      highlightbackground=BORDER, highlightthickness=1)
        b.bind("<Enter>", lambda e: b.config(bg=BG_HOVER))
        b.bind("<Leave>", lambda e: b.config(bg=BG_PANEL))
        return b

    # ===================================================== ЭКРАН 1: ПРОФИЛИ
    def _show_profile_screen(self):
        self._clear()
        self._set_status("Профили автомобилей")

        header = tk.Frame(self.container, bg=BG)
        header.pack(fill="x", pady=(6, 4))
        tk.Label(header, text="🚗  Профили автомобилей", font=("Segoe UI", 18, "bold"),
                 fg=FG, bg=BG).pack(anchor="w")
        tk.Label(header, text="Выберите профиль или создайте новый. Свап двигателя/КПП поддерживается.",
                 font=("Segoe UI", 9), fg=FG_DIM, bg=BG).pack(anchor="w", pady=(2, 0))

        # Панель с таблицей
        table_frame = tk.Frame(self.container, bg=BG_PANEL,
                                highlightbackground=BORDER, highlightthickness=1)
        table_frame.pack(fill="both", expand=True, pady=8)

        cols = ("name", "car", "engine", "swap", "year", "mileage", "parts")
        headers = ("Название", "Марка / модель", "Двигатель", "Свап", "Год", "Пробег, км", "Деталей")
        widths = (180, 160, 130, 60, 60, 100, 80)

        self.tree = ttk.Treeview(table_frame, columns=cols, show="headings",
                                  style="Dark.Treeview", height=14)
        for c, h, w in zip(cols, headers, widths):
            self.tree.heading(c, text=h)
            self.tree.column(c, width=w, anchor="w")
        self.tree.pack(fill="both", expand=True, padx=2, pady=2)
        self.tree.bind("<Double-1>", lambda e: self._open_parts_editor())

        # Кнопки действий
        btns = tk.Frame(self.container, bg=BG)
        btns.pack(fill="x", pady=(4, 0))
        self._primary_btn(btns, "▶  Начать диагностику", self._start_from_selected, width=22).pack(side="right", padx=(6, 0))
        self._ghost_btn(btns, "Быстрая диагностика", self._quick_start, width=18).pack(side="right", padx=4)
        self._ghost_btn(btns, "Удалить", self._delete_profile, width=10).pack(side="left", padx=4)
        self._ghost_btn(btns, "Детали", self._open_parts_editor, width=10).pack(side="left", padx=4)
        self._primary_btn(btns, "+ Из каталога", self._create_from_catalog, width=15).pack(side="left", padx=4)
        self._ghost_btn(btns, "+ Вручную", self._create_manual, width=12).pack(side="left", padx=4)

        self._refresh_profile_list()

    def _refresh_profile_list(self):
        for row in self.tree.get_children():
            self.tree.delete(row)
        for p in self.pm.profiles:
            swap = "✔" if p.is_swapped() else "—"
            self.tree.insert("", "end", iid=p.id, values=(
                p.name, f"{p.make} {p.model}".strip(),
                p.engine_code or "—", swap, p.year,
                f"{p.mileage:,}".replace(",", " "), len(p.parts),
            ))

    def _selected_profile_id(self):
        sel = self.tree.selection()
        return sel[0] if sel else None

    def _start_from_selected(self):
        pid = self._selected_profile_id()
        if not pid:
            messagebox.showinfo("Профиль", "Выберите профиль автомобиля.")
            return
        self.selected_profile = self.pm.get(pid)
        self._show_category_screen()

    def _quick_start(self):
        self.selected_profile = default_profile()
        self._show_category_screen()

    def _delete_profile(self):
        pid = self._selected_profile_id()
        if not pid:
            return
        if messagebox.askyesno("Удаление", "Удалить выбранный профиль?"):
            self.pm.delete(pid)
            self._refresh_profile_list()

        # ===================================================== ДИАЛОГ СОЗДАНИЯ ИЗ КАТАЛОГА
    def _create_from_catalog(self):
        tree = catalog_tree()
        makes = sorted(tree.keys())
        engines_all = all_engines()

        dlg = tk.Toplevel(self.root)
        dlg.title("Новый профиль")
        dlg.geometry("780x800")
        dlg.configure(bg=BG)
        dlg.transient(self.root); dlg.grab_set()

        # Заголовок
        head = tk.Frame(dlg, bg=BG_PANEL, height=56)
        head.pack(fill="x")
        head.pack_propagate(False)
        tk.Frame(head, bg=ACCENT, width=6).pack(side="left", fill="y")
        tk.Label(head, text="  🚗  Создание профиля из каталога",
                 font=("Segoe UI", 14, "bold"), fg=FG, bg=BG_PANEL).pack(side="left", padx=8)

        frm = tk.Frame(dlg, bg=BG, padx=20, pady=14)
        frm.pack(fill="both", expand=True)

        def row(label, r):
            tk.Label(frm, text=label, font=("Segoe UI", 10),
                     fg=FG_DIM, bg=BG, anchor="w").grid(row=r, column=0, sticky="w", pady=5)

        def combo(r):
            cb = ttk.Combobox(frm, state="readonly", width=42, style="Dark.TCombobox",
                              font=("Segoe UI", 10))
            cb.grid(row=r, column=1, padx=10, pady=5, sticky="w")
            return cb

        row("Марка:", 0);        make_cb = combo(0)
        make_cb["values"] = makes  # <--- ИСПРАВЛЕНИЕ: передаем список марок в Combobox

        row("Модель:", 1);       model_cb = combo(1)
        row("Поколение:", 2);    gen_cb = combo(2)
        row("Двигатель:", 3);    engine_cb = combo(3)
        row("Коробка:", 4);      trans_cb = combo(4)

        # Свап
        swap_var = tk.BooleanVar(value=False)
        swap_chk = tk.Checkbutton(frm, text="Установлен другой двигатель (свап)",
                                   variable=swap_var, font=("Segoe UI", 10),
                                   fg=FG, bg=BG, selectcolor=BG_INPUT,
                                   activebackground=BG, activeforeground=ACCENT)
        swap_chk.grid(row=5, column=0, columnspan=2, sticky="w", pady=(10, 2))
        swap_engine_cb = ttk.Combobox(frm, values=sorted(engines_all.keys()),
                                       state="disabled", width=62,
                                       style="Dark.TCombobox", font=("Segoe UI", 9))
        swap_engine_cb.grid(row=6, column=0, columnspan=2, padx=10, pady=3, sticky="w")

        swap_t_var = tk.BooleanVar(value=False)
        swap_t_chk = tk.Checkbutton(frm, text="Установлена другая КПП (свап)",
                                     variable=swap_t_var, font=("Segoe UI", 10),
                                     fg=FG, bg=BG, selectcolor=BG_INPUT,
                                     activebackground=BG, activeforeground=ACCENT)
        swap_t_chk.grid(row=7, column=0, columnspan=2, sticky="w", pady=(6, 2))
        swap_t_cb = ttk.Combobox(frm, values=list(TRANS_LABELS.values()),
                                  state="disabled", width=25,
                                  style="Dark.TCombobox", font=("Segoe UI", 10))
        swap_t_cb.grid(row=8, column=0, columnspan=2, padx=10, pady=3, sticky="w")

        # Болячки
        tk.Label(frm, text="Типичные неисправности выбранной конфигурации:",
                 font=("Segoe UI", 10, "bold"), fg=WARNING, bg=BG).grid(
            row=9, column=0, columnspan=2, sticky="w", pady=(12, 2))
        issues_frame = tk.Frame(frm, bg=BG_PANEL, highlightbackground=BORDER,
                                 highlightthickness=1)
        issues_frame.grid(row=10, column=0, columnspan=2, sticky="ew", pady=3)
        issues_text = tk.Text(issues_frame, height=5, width=86, wrap="word",
                              font=("Segoe UI", 9), bg=BG_PANEL, fg=FG,
                              bd=0, padx=8, pady=6)
        issues_text.pack(fill="both", expand=True)
        issues_text.config(state="disabled")

        # Метаданные
        tk.Label(frm, text="Название профиля:", font=("Segoe UI", 10),
                 fg=FG_DIM, bg=BG).grid(row=11, column=0, sticky="w", pady=5)
        name_e = ttk.Entry(frm, width=45, style="Dark.TEntry", font=("Segoe UI", 10))
        name_e.grid(row=11, column=1, padx=10, pady=5, sticky="w")

        tk.Label(frm, text="Год выпуска:", font=("Segoe UI", 10),
                 fg=FG_DIM, bg=BG).grid(row=12, column=0, sticky="w", pady=5)
        year_e = ttk.Spinbox(frm, from_=1980, to=2025, width=15,
                              style="Dark.TSpinbox", font=("Segoe UI", 10))
        year_e.grid(row=12, column=1, padx=10, pady=5, sticky="w")

        tk.Label(frm, text="Текущий пробег (км):", font=("Segoe UI", 10),
                 fg=FG_DIM, bg=BG).grid(row=13, column=0, sticky="w", pady=5)
        mileage_e = ttk.Entry(frm, width=20, style="Dark.TEntry", font=("Segoe UI", 10))
        mileage_e.insert(0, "150000")
        mileage_e.grid(row=13, column=1, padx=10, pady=5, sticky="w")

        selected_key = tk.StringVar(value="")
        key_by_trans = {}

        def update_models(*_):
            model_cb["values"] = sorted(tree.get(make_cb.get(), {}).keys())
            if model_cb["values"]: model_cb.current(0)
            update_generations()

        def update_generations(*_):
            gen_cb["values"] = sorted(tree.get(make_cb.get(), {}).get(model_cb.get(), {}).keys())
            if gen_cb["values"]: gen_cb.current(0)
            update_engines()

        def update_engines(*_):
            engines = sorted(tree.get(make_cb.get(), {}).get(model_cb.get(), {}).get(gen_cb.get(), {}).keys())
            engine_cb["values"] = engines
            if engines: engine_cb.current(0)
            update_transmissions()

        def update_transmissions(*_):
            keys = tree.get(make_cb.get(), {}).get(model_cb.get(), {}).get(gen_cb.get(), {}).get(engine_cb.get(), [])
            key_by_trans.clear()
            labels = []
            for k in keys:
                v = get_vehicle(k)
                lbl = TRANS_LABELS.get(v["transmission"], v["transmission"])
                labels.append(lbl); key_by_trans[lbl] = k
            trans_cb["values"] = labels
            if labels: trans_cb.current(0)
            update_issues()

        def update_issues(*_):
            lbl = trans_cb.get()
            key = key_by_trans.get(lbl)
            issues_text.config(state="normal")
            issues_text.delete("1.0", tk.END)
            if not key:
                issues_text.config(state="disabled")
                selected_key.set("")
                return
            selected_key.set(key)
            v = get_vehicle(key)
            for issue in v["common_issues"]:
                issues_text.insert(tk.END, f"• {issue}\n")
            issues_text.config(state="disabled")
            if not name_e.get().strip():
                name_e.delete(0, tk.END)
                name_e.insert(0, f"{v['make']} {v['model']}")

        def on_swap_toggle(*_):
            swap_engine_cb.config(state="readonly" if swap_var.get() else "disabled")
            if swap_var.get() and not swap_engine_cb.get():
                swap_engine_cb.current(0)

        def on_swap_t_toggle(*_):
            swap_t_cb.config(state="readonly" if swap_t_var.get() else "disabled")
            if swap_t_var.get() and not swap_t_cb.get():
                swap_t_cb.current(0)

        swap_var.trace_add("write", on_swap_toggle)
        swap_t_var.trace_add("write", on_swap_t_toggle)

        make_cb.bind("<<ComboboxSelected>>", update_models)
        model_cb.bind("<<ComboboxSelected>>", update_generations)
        gen_cb.bind("<<ComboboxSelected>>", update_engines)
        engine_cb.bind("<<ComboboxSelected>>", update_transmissions)
        trans_cb.bind("<<ComboboxSelected>>", update_issues)

        # Инициализация при открытии окна
        if makes:
            make_cb.current(0)
            update_models()

        def ok():
            key = selected_key.get()
            if not key:
                messagebox.showerror("Ошибка", "Выберите полную конфигурацию.")
                return
            try:
                year = int(year_e.get()); mileage = int(mileage_e.get())
            except ValueError:
                messagebox.showerror("Ошибка", "Проверьте год и пробег.")
                return
            swap_engine = get_engine_by_label(swap_engine_cb.get()) if swap_var.get() else None
            swap_trans = None
            if swap_t_var.get():
                for code, lbl in TRANS_LABELS.items():
                    if lbl == swap_t_cb.get():
                        swap_trans = code; break
            profile = profile_from_catalog(key, name_e.get().strip(), mileage, year,
                                            swap_engine=swap_engine, swap_transmission=swap_trans)
            self.pm.add(profile)
            self._refresh_profile_list()
            dlg.destroy()
            self.tree.selection_set(profile.id)
            self._open_parts_editor()

        nav = tk.Frame(frm, bg=BG)
        nav.grid(row=14, column=0, columnspan=2, pady=16)
        self._primary_btn(nav, "✓  Создать", ok, width=14).pack(side="left", padx=6)
        self._ghost_btn(nav, "Отмена", dlg.destroy, width=12).pack(side="left", padx=6)

    def _create_manual(self):
        # Простая ручная форма — используем ту же тёмную палитру
        dlg = tk.Toplevel(self.root)
        dlg.title("Новый профиль вручную")
        dlg.geometry("500x480")
        dlg.configure(bg=BG)
        dlg.transient(self.root); dlg.grab_set()
        frm = tk.Frame(dlg, bg=BG, padx=20, pady=16)
        frm.pack(fill="both", expand=True)

        fields = {}
        labels = [("Название:", "name", "entry"), ("Марка:", "make", "entry"),
                  ("Модель:", "model", "entry"), ("Год:", "year", "spin"),
                  ("Топливо:", "fuel_type", "combo"), ("КПП:", "transmission", "combo"),
                  ("Объём (л):", "engine_volume", "entry"), ("Пробег (км):", "mileage", "entry")]
        for i, (label, key, kind) in enumerate(labels):
            tk.Label(frm, text=label, font=("Segoe UI", 10),
                     fg=FG_DIM, bg=BG).grid(row=i, column=0, sticky="w", pady=6)
            if kind == "entry":
                w = ttk.Entry(frm, width=32, style="Dark.TEntry")
            elif kind == "spin":
                w = ttk.Spinbox(frm, from_=1980, to=2025, width=30, style="Dark.TSpinbox")
            else:
                opts = list(FUEL_LABELS.keys()) if key == "fuel_type" else list(TRANS_LABELS.keys())
                w = ttk.Combobox(frm, values=opts, state="readonly", width=30, style="Dark.TCombobox")
                w.current(0)
            w.grid(row=i, column=1, padx=10, pady=6, sticky="w")
            fields[key] = w
        fields["year"].set("2015")
        fields["engine_volume"].insert(0, "1.6")
        fields["mileage"].insert(0, "100000")

        def ok():
            try:
                p = CarProfile(name=fields["name"].get() or "Без названия",
                                make=fields["make"].get(), model=fields["model"].get(),
                                year=int(fields["year"].get()),
                                fuel_type=fields["fuel_type"].get(),
                                transmission=fields["transmission"].get(),
                                engine_volume=float(fields["engine_volume"].get() or 1.6),
                                mileage=int(fields["mileage"].get() or 0))
            except ValueError:
                messagebox.showerror("Ошибка", "Проверьте числа."); return
            self.pm.add(p); self._refresh_profile_list(); dlg.destroy()

        nav = tk.Frame(frm, bg=BG)
        nav.grid(row=len(labels), column=0, columnspan=2, pady=16)
        self._primary_btn(nav, "Сохранить", ok, width=14).pack(side="left", padx=6)
        self._ghost_btn(nav, "Отмена", dlg.destroy, width=12).pack(side="left", padx=6)

    # ===================================================== РЕДАКТОР ДЕТАЛЕЙ
    def _open_parts_editor(self):
        pid = self._selected_profile_id()
        if not pid:
            messagebox.showinfo("Детали", "Выберите профиль.")
            return
        self.editing_profile = self.pm.get(pid)
        self._show_parts_screen()

    def _show_parts_screen(self):
        self._clear()
        p = self.editing_profile
        self._set_status(f"Редактор деталей · {p.title()}")

        header = tk.Frame(self.container, bg=BG); header.pack(fill="x", pady=(6, 4))
        tk.Label(header, text=f"🔧  Детали: {p.title()}", font=("Segoe UI", 16, "bold"),
                 fg=FG, bg=BG).pack(anchor="w")
        swap_txt = "  ·  СВАП" if p.is_swapped() else ""
        tk.Label(header, text=f"Пробег: {p.mileage:,} км  ·  мотор: {p.engine_code or '—'}{swap_txt}".replace(",", " "),
                 font=("Segoe UI", 9), fg=FG_DIM, bg=BG).pack(anchor="w")

        if p.common_issues:
            ib = tk.Frame(self.container, bg=BG_PANEL,
                          highlightbackground=WARNING, highlightthickness=1)
            ib.pack(fill="x", pady=6)
            tk.Label(ib, text="⚠  Типичные неисправности этой конфигурации",
                     font=("Segoe UI", 10, "bold"), fg=WARNING, bg=BG_PANEL,
                     anchor="w", padx=8, pady=4).pack(fill="x")
            for issue in p.common_issues:
                tk.Label(ib, text=f"   • {issue}", font=("Segoe UI", 9),
                         fg=FG, bg=BG_PANEL, anchor="w", wraplength=1050,
                         justify="left", padx=8).pack(fill="x", pady=1)

        # Фильтр
        filt = tk.Frame(self.container, bg=BG); filt.pack(fill="x", pady=(8, 4))
        tk.Label(filt, text="Категория:", font=("Segoe UI", 10),
                 fg=FG_DIM, bg=BG).pack(side="left")
        cats = ["Все"] + sorted({pt.category for pt in p.parts if pt.category})
        self._parts_filter = ttk.Combobox(filt, values=cats, state="readonly",
                                           width=28, style="Dark.TCombobox")
        self._parts_filter.current(0)
        self._parts_filter.pack(side="left", padx=8)
        self._parts_filter.bind("<<ComboboxSelected>>", lambda e: self._refresh_parts_tree())

        # Таблица деталей
        tf = tk.Frame(self.container, bg=BG_PANEL,
                      highlightbackground=BORDER, highlightthickness=1)
        tf.pack(fill="both", expand=True, pady=4)
        cols = ("cat", "name", "factory", "installed", "last", "quality")
        headers = ("Категория", "Деталь", "Заводская", "Установлено", "Последняя замена", "Качество")
        widths = (120, 220, 220, 220, 110, 80)
        self.parts_tree = ttk.Treeview(tf, columns=cols, show="headings",
                                        style="Dark.Treeview", height=10)
        for c, h, w in zip(cols, headers, widths):
            self.parts_tree.heading(c, text=h)
            self.parts_tree.column(c, width=w, anchor="w")
        self.parts_tree.pack(fill="both", expand=True, padx=2, pady=2)
        self.parts_tree.bind("<<TreeviewSelect>>", lambda e: self._refresh_history())

        # История
        hf = tk.Frame(self.container, bg=BG_PANEL,
                      highlightbackground=BORDER, highlightthickness=1)
        hf.pack(fill="x", pady=4)
        tk.Label(hf, text="  История замен", font=("Segoe UI", 10, "bold"),
                 fg=ACCENT, bg=BG_PANEL, anchor="w").pack(fill="x", padx=4, pady=(4, 2))
        self.history_text = tk.Text(hf, height=5, wrap="word",
                                     font=("Segoe UI", 9), bg=BG_INPUT, fg=FG,
                                     bd=0, padx=8, pady=6)
        self.history_text.pack(fill="x", padx=6, pady=(0, 6))

        # Кнопки
        actions = tk.Frame(self.container, bg=BG); actions.pack(fill="x", pady=6)
        self._ghost_btn(actions, "Изменить установленную", self._edit_installed_part, width=20).pack(side="left", padx=3)
        self._ghost_btn(actions, "Добавить замену", self._add_replacement, width=16).pack(side="left", padx=3)
        self._ghost_btn(actions, "Удалить замену", self._delete_replacement, width=16).pack(side="left", padx=3)
        self._ghost_btn(actions, "+ Своя деталь", self._add_custom_part, width=14).pack(side="left", padx=3)

        nav = tk.Frame(self.container, bg=BG); nav.pack(fill="x", pady=8)
        self._ghost_btn(nav, "← К профилям", self._show_profile_screen, width=14).pack(side="left")
        self._primary_btn(nav, "Начать диагностику  ▶", self._start_from_parts, width=22).pack(side="right")

        self._refresh_parts_tree()

    def _refresh_parts_tree(self):
        for row in self.parts_tree.get_children():
            self.parts_tree.delete(row)
        fc = self._parts_filter.get()
        for i, pt in enumerate(self.editing_profile.parts):
            if fc != "Все" and pt.category != fc:
                continue
            last = pt.last_replacement()
            if last:
                last_str = f"{last.mileage_at_replacement} км" if last.mileage_at_replacement is not None else "есть"
                quality = QUALITY_LABELS.get(last.quality, "")
            else:
                last_str = "завод"
                quality = "Завод"
            installed = pt.effective_spec()
            if pt.is_modified():
                installed = f"{installed} *"
            self.parts_tree.insert("", "end", iid=str(i), values=(
                pt.category, pt.name, pt.factory_spec, installed, last_str, quality))
        self._refresh_history()

    def _selected_part_index(self):
        sel = self.parts_tree.selection()
        return int(sel[0]) if sel else None

    def _selected_part(self):
        idx = self._selected_part_index()
        return self.editing_profile.parts[idx] if idx is not None else None

    def _refresh_history(self):
        self.history_text.delete("1.0", tk.END)
        pt = self._selected_part()
        if not pt:
            return
        if not pt.replacements:
            self.history_text.insert(tk.END, "Замен не зафиксировано."); return
        for i, r in enumerate(pt.replacements, 1):
            if r.is_factory:
                self.history_text.insert(tk.END, f"{i}. {r.date} · Заводская установка\n")
                if r.spec:
                    self.history_text.insert(tk.END, f"   Спецификация: {r.spec}\n\n")
                continue
            km = f"{r.mileage_at_replacement} км" if r.mileage_at_replacement is not None else "—"
            q = QUALITY_LABELS.get(r.quality, r.quality)
            self.history_text.insert(tk.END, f"{i}. {r.date or '—'} · {km} · {q}\n")
            if r.spec:
                self.history_text.insert(tk.END, f"   Установлено: {r.spec}\n")
            if r.description:
                self.history_text.insert(tk.END, f"   Заметка: {r.description}\n")
            self.history_text.insert(tk.END, "\n")

    def _start_from_parts(self):
        self.selected_profile = self.editing_profile
        self._show_category_screen()

    def _edit_installed_part(self):
        pt = self._selected_part()
        if not pt:
            messagebox.showinfo("Деталь", "Выберите деталь."); return
        dlg = tk.Toplevel(self.root); dlg.title("Установленная деталь")
        dlg.geometry("560x280"); dlg.configure(bg=BG)
        dlg.transient(self.root); dlg.grab_set()
        frm = tk.Frame(dlg, bg=BG, padx=16, pady=14); frm.pack(fill="both", expand=True)
        tk.Label(frm, text=f"Деталь: {pt.name}", font=("Segoe UI", 11, "bold"),
                 fg=FG, bg=BG).pack(anchor="w", pady=2)
        tk.Label(frm, text=f"Заводская: {pt.factory_spec}", font=("Segoe UI", 9),
                 fg=FG_DIM, bg=BG).pack(anchor="w", pady=2)
        tk.Label(frm, text="Установлено сейчас:", font=("Segoe UI", 10),
                 fg=FG_DIM, bg=BG).pack(anchor="w", pady=(10, 2))
        e = ttk.Entry(frm, width=70, style="Dark.TEntry")
        e.insert(0, pt.effective_spec()); e.pack(fill="x", pady=2)
        tk.Label(frm, text="Пустое поле = заводская. Отличие = нештатное решение.",
                 font=("Segoe UI", 9), fg=FG_DIM, bg=BG).pack(anchor="w", pady=4)
        def ok():
            v = e.get().strip()
            pt.current_spec = "" if v == pt.factory_spec else v
            self.pm.update(self.editing_profile); self._refresh_parts_tree(); dlg.destroy()
        nav = tk.Frame(frm, bg=BG); nav.pack(pady=12)
        self._primary_btn(nav, "Сохранить", ok, width=14).pack(side="left", padx=4)
        self._ghost_btn(nav, "Отмена", dlg.destroy, width=12).pack(side="left", padx=4)

    def _add_replacement(self):
        pt = self._selected_part()
        if not pt:
            messagebox.showinfo("Замена", "Выберите деталь."); return
        dlg = tk.Toplevel(self.root); dlg.title("Добавить замену")
        dlg.geometry("600x480"); dlg.configure(bg=BG)
        dlg.transient(self.root); dlg.grab_set()
        frm = tk.Frame(dlg, bg=BG, padx=16, pady=14); frm.pack(fill="both", expand=True)
        tk.Label(frm, text=f"Деталь: {pt.name}", font=("Segoe UI", 11, "bold"),
                 fg=FG, bg=BG).pack(anchor="w", pady=2)

        tk.Label(frm, text="Дата:", font=("Segoe UI", 10), fg=FG_DIM, bg=BG).pack(anchor="w", pady=(10, 2))
        date_e = ttk.Entry(frm, width=22, style="Dark.TEntry"); date_e.pack(anchor="w")
        tk.Label(frm, text="Пробег при замене (км):", font=("Segoe UI", 10), fg=FG_DIM, bg=BG).pack(anchor="w", pady=(8, 2))
        km_e = ttk.Entry(frm, width=22, style="Dark.TEntry")
        km_e.insert(0, str(self.editing_profile.mileage)); km_e.pack(anchor="w")
        tk.Label(frm, text="Установлено (марка/артикул):", font=("Segoe UI", 10), fg=FG_DIM, bg=BG).pack(anchor="w", pady=(8, 2))
        spec_e = ttk.Entry(frm, width=70, style="Dark.TEntry")
        spec_e.insert(0, pt.factory_spec); spec_e.pack(fill="x")
        tk.Label(frm, text="Качество:", font=("Segoe UI", 10), fg=FG_DIM, bg=BG).pack(anchor="w", pady=(8, 2))
        q_cb = ttk.Combobox(frm, values=[QUALITY_LABELS[q] for q in QUALITY_OPTIONS],
                             state="readonly", width=25, style="Dark.TCombobox")
        q_cb.current(1); q_cb.pack(anchor="w")
        tk.Label(frm, text="Описание:", font=("Segoe UI", 10), fg=FG_DIM, bg=BG).pack(anchor="w", pady=(8, 2))
        desc = tk.Text(frm, height=4, width=70, bg=BG_INPUT, fg=FG,
                       bd=0, font=("Segoe UI", 10), padx=6, pady=6)
        desc.pack(fill="x")

        def ok():
            try:
                km = int(km_e.get()) if km_e.get().strip() else None
            except ValueError:
                messagebox.showerror("Ошибка", "Пробег должен быть числом."); return
            pt.replacements.append(ReplacementRecord(
                date=date_e.get().strip(), mileage_at_replacement=km,
                quality=QUALITY_OPTIONS[q_cb.current()], spec=spec_e.get().strip(),
                description=desc.get("1.0", tk.END).strip(), is_factory=False))
            self.pm.update(self.editing_profile); self._refresh_parts_tree(); dlg.destroy()
        nav = tk.Frame(frm, bg=BG); nav.pack(pady=12)
        self._primary_btn(nav, "Добавить", ok, width=14).pack(side="left", padx=4)
        self._ghost_btn(nav, "Отмена", dlg.destroy, width=12).pack(side="left", padx=4)

    def _delete_replacement(self):
        pt = self._selected_part()
        if not pt: return
        nf = [i for i, r in enumerate(pt.replacements) if not r.is_factory]
        if not nf:
            messagebox.showinfo("Удаление", "Нет пользовательских замен."); return
        if messagebox.askyesno("Удаление", "Удалить последнюю пользовательскую замену?"):
            pt.replacements.pop(nf[-1])
            self.pm.update(self.editing_profile); self._refresh_parts_tree()

    def _add_custom_part(self):
        dlg = tk.Toplevel(self.root); dlg.title("Своя деталь")
        dlg.geometry("500x360"); dlg.configure(bg=BG)
        dlg.transient(self.root); dlg.grab_set()
        frm = tk.Frame(dlg, bg=BG, padx=16, pady=14); frm.pack(fill="both", expand=True)
        tk.Label(frm, text="Категория:", font=("Segoe UI", 10), fg=FG_DIM, bg=BG).pack(anchor="w", pady=2)
        cat_e = ttk.Combobox(frm, values=list(CATEGORIES.keys()) + ["Своя категория"],
                              width=25, style="Dark.TCombobox")
        cat_e.current(0); cat_e.pack(anchor="w")
        cat_custom = ttk.Entry(frm, width=25, style="Dark.TEntry"); cat_custom.pack(anchor="w", pady=(2, 8))
        tk.Label(frm, text="Название:", font=("Segoe UI", 10), fg=FG_DIM, bg=BG).pack(anchor="w", pady=2)
        name_e = ttk.Entry(frm, width=50, style="Dark.TEntry"); name_e.pack(anchor="w")
        tk.Label(frm, text="Спецификация:", font=("Segoe UI", 10), fg=FG_DIM, bg=BG).pack(anchor="w", pady=(8, 2))
        spec_e = ttk.Entry(frm, width=50, style="Dark.TEntry"); spec_e.pack(anchor="w")

        def ok():
            name = name_e.get().strip()
            if not name:
                messagebox.showerror("Ошибка", "Укажите название."); return
            cat = cat_e.get()
            if cat == "Своя категория":
                cat = cat_custom.get().strip() or "Прочее"
            else:
                cat = CATEGORIES[cat]["name"]
            self.editing_profile.parts.append(Part(
                category=cat, name=name, factory_spec=spec_e.get().strip(),
                replacements=[ReplacementRecord(
                    date=str(self.editing_profile.year), mileage_at_replacement=0,
                    quality="factory", spec=spec_e.get().strip(),
                    description="Установлено на заводе", is_factory=True)]))
            self.pm.update(self.editing_profile); self._refresh_parts_tree(); dlg.destroy()
        nav = tk.Frame(frm, bg=BG); nav.pack(pady=12)
        self._primary_btn(nav, "Добавить", ok, width=14).pack(side="left", padx=4)
        self._ghost_btn(nav, "Отмена", dlg.destroy, width=12).pack(side="left", padx=4)

    # ===================================================== КАТЕГОРИИ
    def _show_category_screen(self):
        self._clear()
        p = self.selected_profile
        self._set_status(f"Диагностика · {p.title()}")

        header = tk.Frame(self.container, bg=BG); header.pack(fill="x", pady=(6, 8))
        tk.Label(header, text="🔍  Что беспокоит?", font=("Segoe UI", 18, "bold"),
                 fg=FG, bg=BG).pack(anchor="w")
        tk.Label(header, text=f"{p.title()}  ·  {FUEL_LABELS.get(p.fuel_type)}  ·  "
                              f"{TRANS_LABELS.get(p.transmission)}  ·  {p.mileage:,} км".replace(",", " "),
                 font=("Segoe UI", 9), fg=FG_DIM, bg=BG).pack(anchor="w")

        grid = tk.Frame(self.container, bg=BG); grid.pack(fill="both", expand=True)
        for i, (cid, cat) in enumerate(CATEGORIES.items()):
            row, col = divmod(i, 2)
            card = tk.Frame(grid, bg=BG_PANEL,
                            highlightbackground=BORDER, highlightthickness=1)
            card.grid(row=row, column=col, sticky="nsew", padx=6, pady=6)

            btn = tk.Button(card, text=f"{cat['icon']}   {cat['name']}",
                            font=("Segoe UI", 12, "bold"), fg=FG, bg=BG_PANEL,
                            activebackground=ACCENT, activeforeground="white",
                            relief="flat", bd=0, anchor="w", padx=16, pady=14,
                            cursor="hand2", command=lambda c=cid: self._pick_category(c))
            btn.pack(fill="x")
            btn.bind("<Enter>", lambda e, b=btn: b.config(bg=BG_HOVER))
            btn.bind("<Leave>", lambda e, b=btn: b.config(bg=BG_PANEL))

            tk.Label(card, text=cat["description"], font=("Segoe UI", 9),
                     fg=FG_DIM, bg=BG_PANEL, wraplength=460, justify="left",
                     padx=16, pady=6).pack(anchor="w")
        for c in range(2):
            grid.columnconfigure(c, weight=1)

        nav = tk.Frame(self.container, bg=BG); nav.pack(fill="x", pady=8)
        self._ghost_btn(nav, "← К профилям", self._show_profile_screen, width=14).pack(side="left")

    def _pick_category(self, category_id):
        self.selected_category = category_id
        self.engine.start_session(self.selected_profile, category_id)
        self._show_question_screen()

    # ===================================================== ВОПРОСЫ
    def _show_question_screen(self):
        self._clear()
        cat = CATEGORIES[self.selected_category]
        self._set_status(f"Опрос · {cat['name']}")

        # Заголовок
        header = tk.Frame(self.container, bg=BG_PANEL, height=60)
        header.pack(fill="x", pady=(6, 6)); header.pack_propagate(False)
        tk.Frame(header, bg=ACCENT, width=6).pack(side="left", fill="y")
        hbox = tk.Frame(header, bg=BG_PANEL); hbox.pack(side="left", padx=16, pady=6)
        tk.Label(hbox, text=f"{cat['icon']}  {cat['name']}", font=("Segoe UI", 14, "bold"),
                 fg=FG, bg=BG_PANEL).pack(anchor="w")
        tk.Label(hbox, text=f"Профиль: {self.selected_profile.title()}",
                 font=("Segoe UI", 9), fg=FG_DIM, bg=BG_PANEL).pack(anchor="w")

        # Карточка вопроса
        qcard = tk.Frame(self.container, bg=BG_PANEL,
                         highlightbackground=BORDER, highlightthickness=1)
        qcard.pack(fill="both", expand=True, pady=10)
        self.q_label = ttk.Label(qcard, text="", style="Q.TLabel")
        self.q_label.pack(expand=True, fill="both", padx=30, pady=60)

        # Прогресс
        self.progress = ttk.Progressbar(self.container, orient="horizontal",
                                        length=750, mode="determinate",
                                        style="Speed.Horizontal.TProgressbar")
        self.progress.pack(pady=(0, 4))
        self.progress_label = tk.Label(self.container, text="", font=("Consolas", 9),
                                        fg=FG_DIM, bg=BG)
        self.progress_label.pack(pady=(0, 8))

        # Кнопки ответов
        bf = tk.Frame(self.container, bg=BG); bf.pack(pady=8)

        def make_answer_btn(text, val, color):
            b = tk.Button(bf, text=text, font=("Segoe UI", 12, "bold"),
                          fg="white", bg=color, activebackground=ACCENT_DIM,
                          activeforeground="white", relief="flat", bd=0,
                          width=14, pady=10, cursor="hand2",
                          command=lambda v=val: self._answer(v))
            b.pack(side="left", padx=6)
            return b

        make_answer_btn("✓  ДА", True, SUCCESS)
        make_answer_btn("✕  НЕТ", False, ACCENT)
        make_answer_btn("?  НЕ ЗНАЮ", None, INFO)

        self._ghost_btn(self.container, "Завершить опрос", self._show_results, width=18).pack(pady=8)

        self._next_question()

    def _next_question(self):
        nxt = self.engine.get_next_question()
        if nxt is None:
            self._show_results(); return
        sym, text = nxt
        self.current_symptom = sym
        self.q_label.config(text=text)
        total = len(self.engine.candidate_symptoms)
        done = len(self.engine.asked)
        self.progress["value"] = (done / total) * 100 if total else 0
        self.progress_label.config(text=f"Вопрос {done + 1} из {total}")

    def _answer(self, value):
        if self.current_symptom is None:
            return
        self.engine.add_fact(self.current_symptom, value=True if value is True else False)
        self.engine.evaluate_rules()
        self.current_symptom = None
        self._next_question()

    # ===================================================== РЕЗУЛЬТАТЫ
    def _show_results(self):
        self._clear()
        self._set_status("Результаты диагностики")

        header = tk.Frame(self.container, bg=BG); header.pack(fill="x", pady=(6, 6))
        tk.Label(header, text="📊  Результаты диагностики", font=("Segoe UI", 18, "bold"),
                 fg=FG, bg=BG).pack(anchor="w")
        tk.Label(header, text=f"{self.selected_profile.title()}  ·  "
                              f"{CATEGORIES[self.selected_category]['name']}  ·  "
                              f"вопросов: {len(self.engine.asked)}",
                 font=("Segoe UI", 9), fg=FG_DIM, bg=BG).pack(anchor="w")

        # Текстовый блок
        tf = tk.Frame(self.container, bg=BG_PANEL,
                      highlightbackground=BORDER, highlightthickness=1)
        tf.pack(fill="both", expand=True, pady=6)
        sb = tk.Scrollbar(tf); sb.pack(side="right", fill="y")
        txt = tk.Text(tf, wrap="word", font=("Segoe UI", 10), bg=BG_PANEL, fg=FG,
                      bd=0, padx=16, pady=12, yscrollcommand=sb.set)
        txt.pack(fill="both", expand=True)
        sb.config(command=txt.yview)

        # Теги
        txt.tag_configure("h1", font=("Segoe UI", 13, "bold"), foreground=ACCENT, spacing3=8)
        txt.tag_configure("diag", font=("Segoe UI", 12, "bold"), foreground=FG, spacing1=8)
        txt.tag_configure("high", foreground=SUCCESS, font=("Segoe UI", 9, "bold"))
        txt.tag_configure("medium", foreground=WARNING, font=("Segoe UI", 9, "bold"))
        txt.tag_configure("low", foreground="#ff7f50", font=("Segoe UI", 9, "bold"))
        txt.tag_configure("body", foreground=FG)
        txt.tag_configure("note", foreground=FG_DIM, font=("Segoe UI", 9, "italic"))
        txt.tag_configure("q", foreground=FG_DIM, font=("Consolas", 9))
        txt.tag_configure("warn", foreground=WARNING, font=("Segoe UI", 9, "italic"))

        results = self.engine.get_results()
        if not results:
            txt.insert(tk.END, "Не удалось определить неисправность по данным ответам.\n\n", "h1")
            txt.insert(tk.END, "Попробуйте расширить опрос или обратитесь на СТО для комплексной диагностики.\n", "body")
        else:
            txt.insert(tk.END, f"Обнаружено возможных неисправностей: {len(results)}\n\n", "h1")
            for i, r in enumerate(results, 1):
                weight = r["weight"]
                level, label = self.engine.confidence_level(weight)
                confidence_pct = min(int(weight / 10 * 100), 100)

                txt.insert(tk.END, f"{i}.  {r['diagnosis']}\n", "diag")
                txt.insert(tk.END, f"     ◆ {label}  ({confidence_pct}%)\n", level)
                if level == "low":
                    txt.insert(tk.END, "     ⚠ Возможно, симптомы связаны слабо. Проверьте вручную или расширьте опрос.\n", "warn")
                txt.insert(tk.END, f"     Что делать: {r['recommendation']}\n", "body")
                for note in r["notes"]:
                    txt.insert(tk.END, f"     ⓘ {note}\n", "note")
                txt.insert(tk.END, "\n")

        txt.insert(tk.END, "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━\n", "note")
        txt.insert(tk.END, "Ваши ответы:\n\n", "h1")
        for q, yes in self.engine.answered_summary():
            mark = "✓ ДА " if yes else "✗ НЕТ"
            txt.insert(tk.END, f"  {mark}   {q}\n", "q")

        txt.config(state="disabled")

        nav = tk.Frame(self.container, bg=BG); nav.pack(fill="x", pady=8)
        if self.engine.has_more_questions():
            self._ghost_btn(nav, "Расширить опрос", self._expand_and_continue, width=18).pack(side="left", padx=4)
        self._ghost_btn(nav, "Новая диагностика", self._show_category_screen, width=18).pack(side="left", padx=4)
        self._primary_btn(nav, "К профилям", self._show_profile_screen, width=14).pack(side="right", padx=4)

    def _expand_and_continue(self):
        self.engine.switch_to_all()
        self._show_question_screen_continue()

    def _show_question_screen_continue(self):
        self._clear()
        cat = CATEGORIES[self.selected_category]
        self._set_status(f"Расширенный опрос · {cat['name']}")
        header = tk.Frame(self.container, bg=BG); header.pack(fill="x", pady=(6, 6))
        tk.Label(header, text=f"{cat['icon']}  {cat['name']} — расширенный опрос",
                 font=("Segoe UI", 16, "bold"), fg=FG, bg=BG).pack(anchor="w")

        qcard = tk.Frame(self.container, bg=BG_PANEL,
                         highlightbackground=BORDER, highlightthickness=1)
        qcard.pack(fill="both", expand=True, pady=10)
        self.q_label = ttk.Label(qcard, text="", style="Q.TLabel")
        self.q_label.pack(expand=True, fill="both", padx=30, pady=60)

        self.progress = ttk.Progressbar(self.container, orient="horizontal", length=750,
                                        mode="determinate", style="Speed.Horizontal.TProgressbar")
        self.progress.pack(pady=(0, 4))
        self.progress_label = tk.Label(self.container, text="", font=("Consolas", 9),
                                        fg=FG_DIM, bg=BG)
        self.progress_label.pack(pady=(0, 8))

        bf = tk.Frame(self.container, bg=BG); bf.pack(pady=8)
        def mk(text, val, color):
            return tk.Button(bf, text=text, font=("Segoe UI", 12, "bold"),
                             fg="white", bg=color, activebackground=ACCENT_DIM,
                             activeforeground="white", relief="flat", bd=0,
                             width=14, pady=10, cursor="hand2",
                             command=lambda v=val: self._answer(v))
        mk("✓  ДА", True, SUCCESS).pack(side="left", padx=6)
        mk("✕  НЕТ", False, ACCENT).pack(side="left", padx=6)
        mk("?  НЕ ЗНАЮ", None, INFO).pack(side="left", padx=6)

        self._ghost_btn(self.container, "Завершить опрос", self._show_results, width=18).pack(pady=8)
        self._next_question()