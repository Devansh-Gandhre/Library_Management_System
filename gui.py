import tkinter as tk
from tkinter import ttk, messagebox
from operations import create_library, delete_library, rename_library, add_book, remove_book, search_library, search_system, display_library, count_books, create_member, search_member, delete_member, borrow_book, return_book, view_borrowing_history, view_member_history
from dashboard import total_books, available_books, borrowed_books, total_members, overdue_books, most_borrowed, most_popular_genre, total_libraries


def run_gui(system_data, member_data):
    root = tk.Tk()
    root.title('Library Management System')
    root.geometry('1200x760')
    root.minsize(1000, 650)

    # ---- Theme: original forest-green palette ----
    BG = '#E5F0E3'
    PANEL = '#D7E7D4'
    CARD = '#F5FAF3'
    FOREST = '#315638'
    FOREST_HOVER = '#7FB68A'
    BUTTON_GREEN = '#91C49B'
    TEXT = '#26372A'
    MUTED = '#536B57'
    BORDER = '#B7D0B4'
    SIDEBAR_HOVER = '#40694A'
    SIDEBAR_LINE = '#4C7A57'
    WHITE = '#FFFFFF'

    HEADING_FONT = 'Georgia'
    BODY_FONT = 'Segoe UI'

    root.configure(bg=BG)

    style = ttk.Style(root)
    style.theme_use('clam')
    style.configure('Treeview', background=CARD, foreground=TEXT, fieldbackground=CARD, rowheight=36, borderwidth=0, font=(BODY_FONT, 10))
    style.map('Treeview', background=[('selected', FOREST)], foreground=[('selected', WHITE)])
    style.configure('Treeview.Heading', background=FOREST, foreground=WHITE, relief='flat', font=(BODY_FONT, 10, 'bold'), padding=(10, 10))
    style.map('Treeview.Heading', background=[('active', FOREST_HOVER)], foreground=[('active', WHITE)])
    style.configure('Vertical.TScrollbar', background=BORDER, troughcolor=PANEL, bordercolor=PANEL, arrowcolor=MUTED)
    style.configure('Horizontal.TScrollbar', background=BORDER, troughcolor=PANEL, bordercolor=PANEL, arrowcolor=MUTED)

    shell = tk.Frame(root, bg=BG)
    shell.pack(fill='both', expand=True)

    # Top bar spans the full window width; sidebar and content sit below it
    topbar = tk.Frame(shell, bg=FOREST, height=96)
    topbar.pack(fill='x')
    topbar.pack_propagate(False)

    tk.Frame(shell, bg=FOREST_HOVER, height=3).pack(fill='x')

    # Top-left: brand block above the sidebar
    brand_area = tk.Frame(topbar, bg=FOREST, width=250)
    brand_area.place(x=0, y=0, relheight=1)
    brand = tk.Frame(brand_area, bg=FOREST)
    brand.place(relx=0.5, rely=0.5, anchor='center')
    tk.Label(brand, text='📚', bg=FOREST, fg=WHITE, font=(BODY_FONT, 30)).pack(side='left', padx=(0, 12))
    brand_text = tk.Frame(brand, bg=FOREST)
    brand_text.pack(side='left')
    tk.Label(brand_text, text='LMS', bg=FOREST, fg=WHITE, font=(HEADING_FONT, 22, 'bold')).pack(anchor='w')
    tk.Label(brand_text, text='Library Manager', bg=FOREST, fg=PANEL, font=(BODY_FONT, 9, 'italic')).pack(anchor='w')

    # Divider lines up with the sidebar's right edge
    tk.Frame(topbar, bg=FOREST_HOVER, width=3).place(x=250, y=0, relheight=1)

    # Main title is centered over the content area
    title_area = tk.Frame(topbar, bg=FOREST)
    title_area.place(x=253, y=0, relwidth=1, width=-253, relheight=1)
    title_box = tk.Frame(title_area, bg=FOREST)
    title_box.place(relx=0.5, rely=0.5, anchor='center')
    tk.Label(title_box, text='Centralized Library Management System', bg=FOREST, fg=WHITE, font=(HEADING_FONT, 24, 'bold')).pack()
    tk.Label(title_box, text='All Your Libraries, at One Glance', bg=FOREST, fg=PANEL, font=(BODY_FONT, 11, 'italic')).pack(pady=(4, 0))

    body = tk.Frame(shell, bg=BG)
    body.pack(fill='both', expand=True)

    sidebar = tk.Frame(body, bg=FOREST, width=250)
    sidebar.pack(side='left', fill='y')
    sidebar.pack_propagate(False)

    tk.Frame(body, bg=FOREST_HOVER, width=3).pack(side='left', fill='y')

    main_area = tk.Frame(body, bg=BG)
    main_area.pack(side='left', fill='both', expand=True)

    page_host = tk.Frame(main_area, bg=BG)
    page_host.pack(fill='both', expand=True, padx=28, pady=24)

    tk.Frame(sidebar, bg=FOREST, height=20).pack(fill='x')
    tk.Frame(sidebar, bg=SIDEBAR_LINE, height=1).pack(fill='x', padx=18)

    frames = {}
    frame_titles = {}
    suggestion_boxes = []
    navigation_buttons = {}
    parent_of = {}  # page -> the page Back should go to
    current_frame = [None]

    def show_frame(frame):
        if frame is current_frame[0]:
            return

        for screen in frames.values():
            screen.pack_forget()

        for suggestions in suggestion_boxes:
            suggestions.place_forget()

        frame.pack(fill='both', expand=True)
        current_frame[0] = frame

        for name, button in navigation_buttons.items():
            active = frame in section_frames.get(name, [])
            button.configure(
                bg=CARD if active else FOREST,
                fg=FOREST if active else WHITE,
                activebackground=CARD if active else SIDEBAR_HOVER,
                activeforeground=FOREST if active else WHITE
            )

        back_button.configure(state='normal' if frame in parent_of else 'disabled')

    def go_back():
        parent = parent_of.get(current_frame[0])
        if parent is not None:
            show_frame(parent)

    def clear_entries(entries):
        for entry in entries.values():
            entry.delete(0, tk.END)
        for suggestions in suggestion_boxes:
            suggestions.place_forget()

    def make_frame(name, heading):
        frame = tk.Frame(page_host, bg=PANEL, padx=28, pady=24, highlightbackground=BORDER, highlightthickness=1)
        frames[name] = frame
        frame_titles[frame] = heading
        if name != 'home':
            tk.Label(frame, text=heading, bg=PANEL, fg=FOREST, font=(HEADING_FONT, 20, 'bold')).pack(anchor='w', padx=8)
            tk.Frame(frame, bg=BORDER, height=1).pack(fill='x', padx=8, pady=(10, 8))
        return frame

    def make_button(parent, text, command, width=None):
        button = tk.Button(
            parent,
            text=text,
            command=command,
            width=width or max(22, len(text) + 2),
            pady=10,
            padx=12,
            bg=BUTTON_GREEN,
            fg=TEXT,
            activebackground=FOREST_HOVER,
            activeforeground=TEXT,
            relief='flat',
            bd=0,
            highlightthickness=0,
            cursor='hand2',
            font=(BODY_FONT, 10, 'bold')
        )
        return button

    def add_action_button(parent, text, command, row, column=0):
        button = make_button(parent, text, command)
        button.grid(row=row, column=column, padx=10, pady=10, sticky='ew')
        return button

    def make_nav_button(name, icon, text, command):
        button = tk.Button(
            sidebar,
            text=f'  {icon}   {text}',
            command=command,
            anchor='w',
            padx=18,
            pady=13,
            bg=FOREST,
            fg=WHITE,
            activebackground=SIDEBAR_HOVER,
            activeforeground=WHITE,
            relief='flat',
            bd=0,
            cursor='hand2',
            font=(BODY_FONT, 11, 'bold')
        )
        button.pack(fill='x', padx=12, pady=3)
        tk.Frame(sidebar, bg=SIDEBAR_LINE, height=1).pack(fill='x', padx=18)
        navigation_buttons[name] = button

    # Back button sits at the bottom of the content area, with the other actions
    footer = tk.Frame(page_host, bg=BG)
    footer.pack(side='bottom', fill='x', pady=(12, 0))
    back_button = make_button(footer, '←  Back', go_back, width=14)
    back_button.configure(disabledforeground=MUTED, state='disabled')
    back_button.pack(side='left')

    def make_form(name, heading, fields, parent_frame):
        frame = make_frame(name, heading)
        form_area = tk.Frame(frame, bg=PANEL)
        columns = 2 if len(fields) > 4 else 1
        form_area.pack(anchor='n', fill='x', padx=120 if columns == 1 else 30, pady=(6, 0))
        for column in range(columns):
            form_area.columnconfigure(column, weight=1, uniform='form_columns')

        entries = {}

        for index, (field_key, field_label, autocomplete) in enumerate(fields):
            field_box = tk.Frame(form_area, bg=PANEL)
            field_box.grid(row=index // columns, column=index % columns, sticky='ew', padx=10 if columns > 1 else 0, pady=6)
            tk.Label(field_box, text=field_label, bg=PANEL, fg=TEXT, font=(BODY_FONT, 10, 'bold')).pack(anchor='w', pady=(0, 5))

            entry = tk.Entry(
                field_box,
                bg=CARD,
                fg=TEXT,
                insertbackground=TEXT,
                relief='flat',
                bd=0,
                highlightthickness=1,
                highlightbackground=BORDER,
                highlightcolor=FOREST,
                font=(BODY_FONT, 11)
            )
            entry.pack(fill='x', ipady=9)
            entries[field_key] = entry

            if autocomplete:
                suggestions = tk.Listbox(
                    field_box,
                    height=5,
                    bg=CARD,
                    fg=TEXT,
                    selectbackground=FOREST,
                    selectforeground=WHITE,
                    relief='flat',
                    highlightthickness=1,
                    highlightbackground=BORDER,
                    font=(BODY_FONT, 10)
                )
                suggestion_boxes.append(suggestions)

                def filter_list(event, current_entry=entry, current_list=suggestions):
                    search_text = current_entry.get().strip().lower()
                    current_list.delete(0, tk.END)
                    current_list.place_forget()

                    if not search_text:
                        return

                    matches = [
                        system_data[key].name
                        for key in system_data
                        if search_text in key.lower() or search_text in system_data[key].name.lower()
                    ]

                    for library_name in matches:
                        current_list.insert(tk.END, library_name)

                    if matches:
                        current_entry.update_idletasks()
                        current_list.place(
                            x=current_entry.winfo_x(),
                            y=current_entry.winfo_y() + current_entry.winfo_height() + 2,
                            width=current_entry.winfo_width()
                        )
                        current_list.lift()

                def select_library(event, current_entry=entry, current_list=suggestions):
                    selection = current_list.curselection()
                    if selection:
                        current_entry.delete(0, tk.END)
                        current_entry.insert(0, current_list.get(selection[0]))
                        current_list.place_forget()

                entry.bind('<KeyRelease>', filter_list)
                suggestions.bind('<ButtonRelease-1>', select_library)

        submit_button = make_button(frame, 'Submit', lambda: None, width=22)
        submit_button.pack(pady=(16, 5))
        return frame, entries, submit_button

    def make_table(parent, columns, widths=None, height=14, center_first=False):
        wrapper = tk.Frame(parent, bg=PANEL, highlightbackground=BORDER, highlightthickness=1)
        wrapper.pack(fill='both', expand=True, padx=8, pady=12)

        table = ttk.Treeview(wrapper, columns=columns, show='headings', height=height)
        vertical_scroll = ttk.Scrollbar(wrapper, orient='vertical', command=table.yview)
        horizontal_scroll = ttk.Scrollbar(wrapper, orient='horizontal', command=table.xview)
        table.configure(yscrollcommand=vertical_scroll.set, xscrollcommand=horizontal_scroll.set)

        for index, column in enumerate(columns):
            column_anchor = 'w' if index == 0 and not center_first else 'center'
            table.heading(column, text=column, anchor=column_anchor)
            width = widths[index] if widths and index < len(widths) else 130
            table.column(column, width=width, minwidth=70, anchor=column_anchor, stretch=True)

        table.grid(row=0, column=0, sticky='nsew')
        vertical_scroll.grid(row=0, column=1, sticky='ns')
        horizontal_scroll.grid(row=1, column=0, sticky='ew')
        wrapper.rowconfigure(0, weight=1)
        wrapper.columnconfigure(0, weight=1)
        return table

    def clear_table(table):
        for item in table.get_children():
            table.delete(item)

    def make_section_menu(frame, actions):
        grid = tk.Frame(frame, bg=PANEL)
        grid.pack(anchor='n', fill='x', padx=8, pady=12)
        grid.columnconfigure(0, weight=1)
        grid.columnconfigure(1, weight=1)

        for index, (text, command) in enumerate(actions):
            add_action_button(grid, text, command, index // 2, index % 2)

    # Main sections
    home_frame = make_frame('home', 'Home')
    libraries_frame = make_frame('libraries', 'Libraries')
    books_frame = make_frame('books', 'Books')
    members_frame = make_frame('members', 'Members')
    borrowing_frame = make_frame('borrowing', 'Borrowing & Returns')
    history_frame = make_frame('history', 'History')
    statistics_frame = make_frame('statistics', 'Statistics')

    section_frames = {
        'Home': [home_frame],
        'Libraries': [libraries_frame],
        'Books': [books_frame],
        'Members': [members_frame],
        'Borrowing': [borrowing_frame],
        'History': [history_frame],
        'Statistics': [statistics_frame]
    }

    make_nav_button('Home', '🏠', 'Home', lambda: show_frame(home_frame))
    make_nav_button('Libraries', '🏛', 'Libraries', lambda: show_frame(libraries_frame))
    make_nav_button('Books', '📚', 'Books', lambda: show_frame(books_frame))
    make_nav_button('Members', '👥', 'Members', lambda: show_frame(members_frame))
    make_nav_button('Borrowing', '🔄', 'Borrowing & Returns', lambda: show_frame(borrowing_frame))
    make_nav_button('History', '🕘', 'History', lambda: show_frame(history_frame))
    make_nav_button('Statistics', '📊', 'Statistics', lambda: (display_statistics(), show_frame(statistics_frame)))

    # Home dashboard
    tk.Label(home_frame, text='Welcome to your library dashboard.', bg=PANEL, fg=FOREST, font=(HEADING_FONT, 18, 'italic')).pack(anchor='w', padx=13, pady=(0, 14))

    home_cards = tk.Frame(home_frame, bg=PANEL)
    home_cards.pack(fill='x', padx=5, pady=5)
    for column in range(3):
        home_cards.columnconfigure(column, weight=1, uniform='home_cols')

    home_actions = [
        ('Manage Libraries', 'Create, rename, view, and delete libraries.', lambda: show_frame(libraries_frame)),
        ('Manage Books', 'Add, remove, search, and browse books.', lambda: show_frame(books_frame)),
        ('Manage Members', 'Create, search, view, and remove members.', lambda: show_frame(members_frame)),
        ('Borrowing & Returns', 'Borrow books, return books, and check active loans.', lambda: show_frame(borrowing_frame)),
        ('Borrowing History', 'Review member and system borrowing records.', lambda: show_frame(history_frame)),
        ('Statistics', 'View library totals and borrowing trends.', lambda: (display_statistics(), show_frame(statistics_frame)))
    ]

    for index, (title, description, command) in enumerate(home_actions):
        card = tk.Frame(home_cards, bg=CARD, highlightbackground=BORDER, highlightthickness=1, padx=16, pady=14)
        card.grid(row=index // 3, column=index % 3, padx=8, pady=8, sticky='nsew')
        tk.Label(card, text=title, bg=CARD, fg=FOREST, font=(HEADING_FONT, 13, 'bold')).pack(anchor='w')
        tk.Label(card, text=description, bg=CARD, fg=MUTED, font=(BODY_FONT, 10), wraplength=210, justify='left').pack(anchor='w', pady=(6, 12))
        make_button(card, 'Open', command, width=12).pack(anchor='w')

    # Statistics dashboard
    stats_frame = tk.Frame(statistics_frame, bg=PANEL)
    stats_frame.pack(fill='both', expand=True, padx=5, pady=5)

    def display_statistics():
        for widget in stats_frame.winfo_children():
            widget.destroy()

        stats = [
            ('Total Libraries', total_libraries(system_data)),
            ('Total Books', total_books(system_data)),
            ('Available Books', available_books(system_data)),
            ('Borrowed Books', borrowed_books(system_data)),
            ('Total Members', total_members(member_data)),
            ('Overdue Books', overdue_books(member_data))
        ]

        cards = tk.Frame(stats_frame, bg=PANEL)
        cards.pack(fill='x')
        for column in range(3):
            cards.columnconfigure(column, weight=1)

        for index, (label, value) in enumerate(stats):
            card = tk.Frame(cards, bg=CARD, padx=16, pady=18, highlightbackground=BORDER, highlightthickness=1)
            card.grid(row=index // 3, column=index % 3, padx=8, pady=8, sticky='nsew')
            tk.Label(card, text=label, bg=CARD, fg=MUTED, font=(BODY_FONT, 10, 'bold')).pack(anchor='w')
            tk.Label(card, text=str(value), bg=CARD, fg=FOREST, font=(HEADING_FONT, 28, 'bold')).pack(anchor='w', pady=(6, 0))

        details = tk.Frame(stats_frame, bg=PANEL)
        details.pack(fill='both', expand=True, pady=8)
        details.columnconfigure(0, weight=1)
        details.columnconfigure(1, weight=1)

        popular_books = most_borrowed(system_data, member_data)
        popular_genres = most_popular_genre(system_data, member_data)

        book_card = tk.Frame(details, bg=CARD, padx=18, pady=16, highlightbackground=BORDER, highlightthickness=1)
        book_card.grid(row=0, column=0, padx=8, pady=8, sticky='nsew')
        tk.Label(book_card, text='Most Borrowed Books', bg=CARD, fg=FOREST, font=(HEADING_FONT, 13, 'bold')).pack(anchor='w', pady=(0, 10))

        if popular_books:
            for title, count in popular_books.items():
                tk.Label(book_card, text=f'{title}: {count} borrow(s)', bg=CARD, fg=TEXT, font=(BODY_FONT, 10), wraplength=350, justify='left').pack(anchor='w', pady=3)
        else:
            tk.Label(book_card, text='No borrowing records found.', bg=CARD, fg=MUTED, font=(BODY_FONT, 10)).pack(anchor='w')

        genre_card = tk.Frame(details, bg=CARD, padx=18, pady=16, highlightbackground=BORDER, highlightthickness=1)
        genre_card.grid(row=0, column=1, padx=8, pady=8, sticky='nsew')
        tk.Label(genre_card, text='Most Popular Genre', bg=CARD, fg=FOREST, font=(HEADING_FONT, 13, 'bold')).pack(anchor='w', pady=(0, 10))

        if popular_genres:
            for genre, count in popular_genres.items():
                tk.Label(genre_card, text=f'{genre}: {count} borrow(s)', bg=CARD, fg=TEXT, font=(BODY_FONT, 10), wraplength=350, justify='left').pack(anchor='w', pady=3)
        else:
            tk.Label(genre_card, text='No borrowing records found.', bg=CARD, fg=MUTED, font=(BODY_FONT, 10)).pack(anchor='w')

    # Borrowing: Borrow Book
    borrow_book_frame, borrow_entries, borrow_submit = make_form(
        'borrow_book',
        'Borrow Book',
        [('member_id', 'Member ID', False), ('book_title', 'Book Title', False), ('borrow_days', 'Borrowing Duration (Days)', False)],
        borrowing_frame
    )

    def borrow_book_submit_func():
        member_id_input = borrow_entries['member_id'].get().strip()
        book_title = borrow_entries['book_title'].get().strip()
        borrow_days_input = borrow_entries['borrow_days'].get().strip()

        if not member_id_input or not book_title or not borrow_days_input:
            messagebox.showwarning('Invalid Input', 'Please fill all the fields.')
            return

        try:
            member_id = int(member_id_input)
            borrow_days = int(borrow_days_input)
        except ValueError:
            messagebox.showwarning('Invalid Input', 'Member ID and borrowing duration must be integers.')
            return

        if borrow_days <= 0:
            messagebox.showwarning('Invalid Duration', 'Borrowing duration must be greater than zero.')
            return

        result = borrow_book(system_data, member_data, member_id, book_title, borrow_days)

        if result == 'success':
            messagebox.showinfo('Success', f'"{book_title}" was borrowed successfully!')
            clear_entries(borrow_entries)
            display_statistics()
        elif result == 'invalid_member':
            messagebox.showwarning('Member Not Found', f'No member exists with ID {member_id}.')
        elif result == 'already_borrowed':
            messagebox.showwarning('Already Borrowed', 'This book is already borrowed and unavailable.')
        elif result == 'not_found':
            messagebox.showwarning('Book Not Found', f'"{book_title}" was not found in the library system.')
        elif result == 'already_member':
            messagebox.showwarning('Already Borrowed', 'You have already borrowed this book.')
        else:
            messagebox.showwarning('Borrowing Failed', 'The book could not be borrowed.')

    borrow_submit.configure(command=borrow_book_submit_func)

    # Borrowing: Return Book
    return_book_frame, return_entries, return_submit = make_form(
        'return_book',
        'Return Book',
        [('member_id', 'Member ID', False), ('book_title', 'Book Title', False)],
        borrowing_frame
    )

    def return_book_submit_func():
        member_id_input = return_entries['member_id'].get().strip()
        book_title = return_entries['book_title'].get().strip()

        if not member_id_input or not book_title:
            messagebox.showwarning('Invalid Input', 'Please fill all the fields.')
            return

        try:
            member_id = int(member_id_input)
        except ValueError:
            messagebox.showwarning('Invalid Member ID', 'Member ID must be an integer.')
            return

        result = return_book(system_data, member_data, member_id, book_title)

        if result is True:
            messagebox.showinfo('Success', f'"{book_title}" was returned successfully!')
            clear_entries(return_entries)
            display_statistics()
        elif result == 'invalid_member':
            messagebox.showwarning('Member Not Found', f'No member exists with ID {member_id}.')
        else:
            messagebox.showwarning('Return Failed', f'"{book_title}" was not found among this member\'s borrowed books.')

    return_submit.configure(command=return_book_submit_func)

    # Borrowing: Currently Borrowed Books
    currently_borrowed_frame = make_frame('currently_borrowed', 'Currently Borrowed Books')
    borrowed_tree = make_table(currently_borrowed_frame, ('Member ID', 'Member Name', 'Book Title', 'Due Date'), (100, 180, 250, 130))

    def view_currently_borrowed():
        clear_table(borrowed_tree)
        for member in member_data.values():
            for book, due_date in member.borrowedBooks.items():
                borrowed_tree.insert('', 'end', values=(member.member_id, member.name, book.title, due_date))
        show_frame(currently_borrowed_frame)

    # History: All Borrowing Records
    all_history_frame = make_frame('all_history', 'All Borrowing Records')
    history_tree = make_table(all_history_frame, ('Member ID', 'Book Title', 'ISBN', 'Borrow Date', 'Due Date', 'Return Date', 'Status', 'Fine'), (90, 180, 130, 130, 130, 130, 100, 90))

    def view_all_history():
        clear_table(history_tree)
        records = view_borrowing_history(member_data)

        for record in records:
            member_id = next((member.member_id for member in member_data.values() if record in member.borrowingHistory), 'Unknown')
            status = 'Returned' if record.returned else 'Borrowed'
            return_date = record.return_date.isoformat() if record.return_date else '-'
            history_tree.insert('', 'end', values=(member_id, record.book_name, record.ISBN, record.borrow_date.isoformat(), record.due_date.isoformat(), return_date, status, f'₹{record.fine}'))

        show_frame(all_history_frame)

    # History: Member Borrowing History
    member_history_frame = make_frame('member_history', 'Member Borrowing History')
    member_history_form = tk.Frame(member_history_frame, bg=PANEL)
    member_history_form.pack(fill='x', padx=8, pady=8)
    tk.Label(member_history_form, text='Member ID', bg=PANEL, fg=TEXT, font=(BODY_FONT, 10, 'bold')).pack(anchor='w', pady=(0, 5))
    member_history_entry = tk.Entry(member_history_form, bg=CARD, fg=TEXT, insertbackground=TEXT, relief='flat', highlightthickness=1, highlightbackground=BORDER, highlightcolor=FOREST, font=(BODY_FONT, 11))
    member_history_entry.pack(fill='x', ipady=9)

    member_history_tree = make_table(member_history_frame, ('Book Title', 'ISBN', 'Borrow Date', 'Due Date', 'Return Date', 'Status', 'Fine'), (180, 130, 130, 130, 130, 100, 90))

    def search_member_history():
        member_id = member_history_entry.get().strip()

        if not member_id.isdigit():
            messagebox.showerror('Invalid Input', 'Please enter a valid numeric Member ID.')
            return

        records = view_member_history(member_data, int(member_id))
        if records is False:
            messagebox.showerror('Not Found', 'This Member ID does not exist.')
            return

        clear_table(member_history_tree)
        for record in records:
            status = 'Returned' if record.returned else 'Borrowed'
            return_date = record.return_date.isoformat() if record.return_date else '-'
            member_history_tree.insert('', 'end', values=(record.book_name, record.ISBN, record.borrow_date.isoformat(), record.due_date.isoformat(), return_date, status, f'₹{record.fine}'))

        if not records:
            messagebox.showinfo('No Records', 'This member has no borrowing history.')
        show_frame(member_history_frame)

    make_button(member_history_form, 'Search History', search_member_history, width=22).pack(anchor='w', pady=12)

    # Members: View Members
    view_members_frame = make_frame('view_members', 'View Members')
    members_tree = make_table(view_members_frame, ('Member ID', 'Name', 'Email', 'Borrowed Books', 'Borrowing Records'), (100, 180, 230, 130, 150))

    def view_members():
        clear_table(members_tree)
        if not member_data:
            members_tree.insert('', 'end', values=('-', 'No members exist.', '-', '-', '-'))
        else:
            for member in member_data.values():
                members_tree.insert('', 'end', values=(member.member_id, member.name, member.email, len(member.borrowedBooks), len(member.borrowingHistory)))
        show_frame(view_members_frame)

    # Members: Create Member
    create_member_frame, create_member_entries, create_member_submit = make_form(
        'create_member',
        'Create Member',
        [('member_id', 'Member ID', False), ('name', 'Member Name', False), ('email', 'Email', False)],
        members_frame
    )

    def create_member_submit_func():
        member_id_input = create_member_entries['member_id'].get().strip()
        member_name = create_member_entries['name'].get().strip()
        member_email = create_member_entries['email'].get().strip()

        if not member_id_input or not member_name or not member_email:
            messagebox.showwarning('Invalid Input', 'Please fill all the fields.')
            return

        try:
            member_id = int(member_id_input)
        except ValueError:
            messagebox.showwarning('Invalid Member ID', 'Member ID must be an integer.')
            return

        result = create_member(member_data, member_id, member_name, member_email, system_data)
        if result:
            messagebox.showinfo('Success', f'Member {member_name} was created successfully!')
            clear_entries(create_member_entries)
            show_frame(members_frame)
        else:
            messagebox.showwarning('Member Exists', f'A member with ID {member_id} already exists.')

    create_member_submit.configure(command=create_member_submit_func)

    # Members: Search Member
    search_member_frame, search_member_entries, search_member_submit = make_form(
        'search_member',
        'Search Member',
        [('member_id', 'Member ID', False)],
        members_frame
    )

    def search_member_submit_func():
        member_id_input = search_member_entries['member_id'].get().strip()
        if not member_id_input:
            messagebox.showwarning('Invalid Input', 'Please enter a member ID.')
            return

        try:
            member_id = int(member_id_input)
        except ValueError:
            messagebox.showwarning('Invalid Member ID', 'Member ID must be an integer.')
            return

        result = search_member(member_data, member_id)
        if result is False:
            messagebox.showwarning('Member Not Found', f'No member exists with ID {member_id}.')
            return

        borrowed_titles = [book.title for book in result.borrowedBooks]
        borrowed_text = ', '.join(borrowed_titles) if borrowed_titles else 'None'
        messagebox.showinfo(
            'Member Found',
            f'ID: {result.member_id}\nName: {result.name}\nEmail: {result.email}\nCurrently borrowed: {borrowed_text}\nBorrowing records: {len(result.borrowingHistory)}'
        )

    search_member_submit.configure(command=search_member_submit_func)

    # Members: Delete Member
    delete_member_frame, delete_member_entries, delete_member_submit = make_form(
        'delete_member',
        'Delete Member',
        [('member_id', 'Member ID', False)],
        members_frame
    )

    def delete_member_submit_func():
        member_id_input = delete_member_entries['member_id'].get().strip()
        if not member_id_input:
            messagebox.showwarning('Invalid Input', 'Please enter a member ID.')
            return

        try:
            member_id = int(member_id_input)
        except ValueError:
            messagebox.showwarning('Invalid Member ID', 'Member ID must be an integer.')
            return

        member = search_member(member_data, member_id)
        if member is False:
            messagebox.showwarning('Member Not Found', f'No member exists with ID {member_id}.')
            return

        if member.borrowedBooks:
            messagebox.showwarning('Books Still Borrowed', 'This member still has borrowed books. Return them before deleting the member.')
            return

        confirm = messagebox.askyesno('Confirm Deletion', f'Delete member {member.name} (ID: {member_id})?\nTheir borrowing history will also be deleted.')
        if not confirm:
            return

        result = delete_member(member_data, member_id, system_data)
        if result:
            messagebox.showinfo('Success', f'Member {member_id} was deleted successfully!')
            clear_entries(delete_member_entries)
            show_frame(members_frame)
        else:
            messagebox.showwarning('Member Not Found', 'The member could not be deleted.')

    delete_member_submit.configure(command=delete_member_submit_func)

    # Libraries: View Libraries
    view_libraries_frame = make_frame('view_libraries', 'View Libraries')
    libraries_tree = make_table(view_libraries_frame, ('Library Name', 'Number of Books'), (250, 180), height=10, center_first=True)

    def view_libraries():
        clear_table(libraries_tree)
        if not system_data:
            libraries_tree.insert('', 'end', values=('No libraries exist.', '—'))
        else:
            for library in system_data.values():
                libraries_tree.insert('', 'end', values=(library.name, library.no_of_books))
        show_frame(view_libraries_frame)

    # Libraries: Create Library
    create_library_frame, create_entries, create_submit = make_form(
        'create_library',
        'Create Library',
        [('name', 'Library Name', False)],
        libraries_frame
    )

    def create_library_submit():
        library_input = create_entries['name'].get().strip()
        if not library_input:
            messagebox.showwarning('Invalid Input', 'Please enter a library name.')
            return

        result = create_library(system_data, member_data, library_input)
        if result:
            messagebox.showinfo('Success', f'{library_input} has been created successfully!')
            clear_entries(create_entries)
            show_frame(libraries_frame)
        else:
            messagebox.showwarning('Library Exists', 'Library name must be unique!')

    create_submit.configure(command=create_library_submit)

    # Libraries: Delete Library
    delete_library_frame, delete_entries, delete_submit = make_form(
        'delete_library',
        'Delete Library',
        [('name', 'Library Name', True)],
        libraries_frame
    )

    def delete_library_submit():
        library_input = delete_entries['name'].get().strip()
        if not library_input:
            messagebox.showwarning('Invalid Input', 'Please enter a library name.')
            return

        result = delete_library(system_data, member_data, library_input.lower())
        if result:
            messagebox.showinfo('Success', f'{library_input} has been deleted successfully!')
            clear_entries(delete_entries)
            show_frame(libraries_frame)
        else:
            messagebox.showwarning("Library Doesn't Exist", "Library doesn't exist! Check the name again!")

    delete_submit.configure(command=delete_library_submit)

    # Libraries: Rename Library
    rename_library_frame, rename_entries, rename_submit = make_form(
        'rename_library',
        'Rename Library',
        [('old_name', 'Current Library Name', True), ('new_name', 'New Library Name', False)],
        libraries_frame
    )

    def rename_library_submit():
        old_name = rename_entries['old_name'].get().strip().lower()
        new_name = rename_entries['new_name'].get().strip().lower()

        if not old_name or not new_name:
            messagebox.showwarning('Invalid Input', 'Please enter both library names.')
            return
        if old_name not in system_data:
            messagebox.showwarning("Library Doesn't Exist", "Library doesn't exist! Check the name again!")
            return
        if old_name == new_name:
            messagebox.showwarning('Invalid Input', 'The new library name must be different.')
            return

        result = rename_library(system_data, member_data, old_name, new_name)
        if result:
            messagebox.showinfo('Success', f'{old_name} has been renamed to {new_name} successfully!')
            clear_entries(rename_entries)
            show_frame(libraries_frame)
        else:
            messagebox.showwarning('Rename Failed', 'The new library name may already exist. Please check the name.')

    rename_submit.configure(command=rename_library_submit)

    # Libraries: Display Library
    display_library_frame, display_entries, display_submit = make_form(
        'display_library',
        'Display Library',
        [('library', 'Library Name', True)],
        libraries_frame
    )

    display_library_table = make_table(display_library_frame, ('Book Title', 'Author', 'ISBN', 'Availability'), (220, 160, 150, 120), height=10)

    def display_library_submit_func():
        library_input = display_entries['library'].get().strip().lower()
        clear_table(display_library_table)

        if not library_input:
            messagebox.showwarning('Invalid Input', 'Please enter a library name.')
            return

        result = display_library(system_data, library_input)
        if result is False:
            messagebox.showwarning('Library Not Found', 'Please enter an existing library name.')
            return
        if not result.books:
            messagebox.showinfo('Empty Library', 'This library has no books.')
            return

        for book in result.books:
            availability = 'Available' if book.available else 'Borrowed'
            display_library_table.insert('', tk.END, values=(book.title, book.author, book.isbn, availability))

    display_submit.configure(command=display_library_submit_func)

    # Books: Add Book
    add_book_frame, add_entries, add_submit = make_form(
        'add_book',
        'Add Book',
        [('library', 'Library Name', True), ('title', 'Book Title', False), ('author', 'Author', False), ('genre', 'Genre', False), ('isbn', 'ISBN', False), ('year', 'Publication Year', False)],
        books_frame
    )

    def add_book_submit_func():
        library_input = add_entries['library'].get().strip().lower()
        title_input = add_entries['title'].get().strip()
        author_input = add_entries['author'].get().strip()
        genre_input = add_entries['genre'].get().strip()
        isbn_input = add_entries['isbn'].get().strip()
        publicYear_input = add_entries['year'].get().strip()

        if not all([library_input, title_input, author_input, genre_input, isbn_input, publicYear_input]):
            messagebox.showwarning('Invalid Input', 'Please fill all the fields.')
            return
        if library_input not in system_data:
            messagebox.showwarning("Library Doesn't Exist", 'Please enter an existing library name.')
            return

        result = add_book(system_data, member_data, library_input, title_input, author_input, genre_input, isbn_input, publicYear_input)
        if result:
            messagebox.showinfo('Success', f'{title_input} has been added successfully!')
            clear_entries(add_entries)
            show_frame(books_frame)
        else:
            messagebox.showwarning('Book Exists', 'This book already exists in the library!')

    add_submit.configure(command=add_book_submit_func)

    # Books: Remove Book
    remove_book_frame, remove_entries, remove_submit = make_form(
        'remove_book',
        'Remove Book',
        [('library', 'Library Name', True), ('title', 'Book Title', False)],
        books_frame
    )

    def remove_book_submit_func():
        library_input = remove_entries['library'].get().strip().lower()
        title_input = remove_entries['title'].get().strip()

        if not library_input or not title_input:
            messagebox.showwarning('Invalid Input', 'Please fill all the fields.')
            return
        if library_input not in system_data:
            messagebox.showwarning("Library Doesn't Exist", 'Please enter an existing library name.')
            return

        result = remove_book(system_data, member_data, library_input, title_input)
        if result:
            messagebox.showinfo('Success', f'{title_input} has been removed from {library_input}!')
            clear_entries(remove_entries)
            show_frame(books_frame)
        else:
            messagebox.showwarning('Book Not Found', 'Please check the library and book name.')

    remove_submit.configure(command=remove_book_submit_func)

    # Books: Search in Library
    search_library_frame, search_library_entries, search_library_submit = make_form(
        'search_library',
        'Search in Library',
        [('library', 'Library Name', True), ('title', 'Book Title', False)],
        books_frame
    )

    def search_library_submit_func():
        library_input = search_library_entries['library'].get().strip().lower()
        book_input = search_library_entries['title'].get().strip()

        if not library_input or not book_input:
            messagebox.showwarning('Invalid Input', 'Please fill all the fields.')
            return
        if library_input not in system_data:
            messagebox.showwarning("Library Doesn't Exist", 'Please enter an existing library name.')
            return

        result = search_library(system_data, library_input, book_input)
        if result:
            messagebox.showinfo('Book Found', f'{book_input} was found in {system_data[library_input].name}!')
        else:
            messagebox.showwarning('Book Not Found', f'{book_input} was not found in {system_data[library_input].name}.')

    search_library_submit.configure(command=search_library_submit_func)

    # Books: Search System
    search_system_frame, search_system_entries, search_system_submit = make_form(
        'search_system',
        'Search System',
        [('title', 'Book Title', False)],
        books_frame
    )

    def search_system_submit_func():
        book_input = search_system_entries['title'].get().strip()
        if not book_input:
            messagebox.showwarning('Invalid Input', 'Please enter a book title.')
            return

        result = search_system(system_data, book_input)
        if result:
            libraries = '\n'.join(system_data[name].name for name in result if name in system_data)
            messagebox.showinfo('Book Found', f'Book found in libraries:\n{libraries}')
        else:
            messagebox.showwarning('Book Not Found', 'Book was not found in the library system.')

    search_system_submit.configure(command=search_system_submit_func)

    # Books: Count Books
    count_books_frame, count_entries, count_submit = make_form(
        'count_books',
        'Count Books',
        [('library', 'Library Name', True)],
        books_frame
    )

    def count_books_submit_func():
        library_input = count_entries['library'].get().strip().lower()
        if not library_input:
            messagebox.showwarning('Invalid Input', 'Please enter a library name.')
            return

        result = count_books(system_data, library_input)
        if result is False:
            messagebox.showwarning('Library Not Found', 'Please enter a valid library name!')
            return

        messagebox.showinfo('Book Count', f'Number of books in {system_data[library_input].name}: {result}')

    count_submit.configure(command=count_books_submit_func)

    # Books: View Available Books
    available_books_frame = make_frame('available_books', 'Available Books')
    available_books_table = make_table(available_books_frame, ('Book Title', 'Author', 'ISBN', 'Library'), (220, 160, 150, 160), height=12)

    def view_available_books():
        clear_table(available_books_table)
        found_books = False

        for library in system_data.values():
            for book in library.books:
                if book.available:
                    found_books = True
                    available_books_table.insert('', tk.END, values=(book.title, book.author, book.isbn, library.name))

        if not found_books:
            messagebox.showinfo('Available Books', 'No books are currently available.')

        show_frame(available_books_frame)

    # Section menus
    make_section_menu(libraries_frame, [
        ('View Libraries', view_libraries),
        ('Create Library', lambda: show_frame(create_library_frame)),
        ('Delete Library', lambda: show_frame(delete_library_frame)),
        ('Rename Library', lambda: show_frame(rename_library_frame)),
        ('Display Library', lambda: show_frame(display_library_frame))
    ])

    make_section_menu(books_frame, [
        ('Add Book', lambda: show_frame(add_book_frame)),
        ('Remove Book', lambda: show_frame(remove_book_frame)),
        ('Search in Library', lambda: show_frame(search_library_frame)),
        ('Search System', lambda: show_frame(search_system_frame)),
        ('Count Books', lambda: show_frame(count_books_frame)),
        ('View Available Books', view_available_books)
    ])

    make_section_menu(members_frame, [
        ('View Members', view_members),
        ('Create Member', lambda: show_frame(create_member_frame)),
        ('Search Member', lambda: show_frame(search_member_frame)),
        ('Delete Member', lambda: show_frame(delete_member_frame))
    ])

    make_section_menu(borrowing_frame, [
        ('Borrow Book', lambda: show_frame(borrow_book_frame)),
        ('Return Book', lambda: show_frame(return_book_frame)),
        ('View Currently Borrowed Books', view_currently_borrowed)
    ])

    make_section_menu(history_frame, [
        ('View All Borrowing Records', view_all_history),
        ('View Member Borrowing History', lambda: show_frame(member_history_frame))
    ])

    # Assign sidebar highlighting for subpages as well.
    section_frames['Libraries'].extend([view_libraries_frame, create_library_frame, delete_library_frame, rename_library_frame, display_library_frame])
    section_frames['Books'].extend([add_book_frame, remove_book_frame, search_library_frame, search_system_frame, count_books_frame, available_books_frame])
    section_frames['Members'].extend([view_members_frame, create_member_frame, search_member_frame, delete_member_frame])
    section_frames['Borrowing'].extend([borrow_book_frame, return_book_frame, currently_borrowed_frame])
    section_frames['History'].extend([all_history_frame, member_history_frame])

    # Back always goes up one level: page -> its section menu -> Home
    for section_name, section_pages in section_frames.items():
        section_page = section_pages[0]
        if section_page is not home_frame:
            parent_of[section_page] = home_frame
        for sub_page in section_pages[1:]:
            parent_of[sub_page] = section_page

    show_frame(home_frame)
    root.mainloop()