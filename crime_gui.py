
import tkinter as tk
from tkinter import ttk, messagebox
import mysql.connector
import os

# Add this at the top after imports (Line ~5)
def style_treeview():
    """Apply modern styling to Treeview widgets"""
    style = ttk.Style()
    style.theme_use("clam")
    
    # Configure Treeview
    style.configure("Treeview",
                   background="#ecf0f1",
                   foreground="#2c3e50",
                   rowheight=28,
                   fieldbackground="#ecf0f1",
                   font=("Arial", 10))
    
    # Configure headings
    style.configure("Treeview.Heading",
                   background="#34495e",
                   foreground="white",
                   font=("Arial", 11, "bold"),
                   relief="flat")
    
    style.map("Treeview.Heading",
             background=[("active", "#2c3e50")])
    
    # Alternating row colors
    style.map('Treeview',
             background=[('selected', '#3498db')],
             foreground=[('selected', 'white')])


# ------------------ DATABASE CONNECTION ------------------
def connect_db():
    password = os.getenv("CRIME_DB_PASSWORD")
    if password is None:
        raise RuntimeError("Set the CRIME_DB_PASSWORD environment variable before starting the application.")

    return mysql.connector.connect(
        host="localhost",
        user="root",          # change to your MySQL username
        password=password,
        database="CrimeRecordDB"
    )

current_side_window = None

# ------------------ CASE MANAGEMENT WINDOW ------------------
# ============== HELPER FUNCTIONS FOR STYLED WINDOWS ==============
def create_styled_toplevel(title, geometry="300x400"):
    """Helper function to create consistently styled toplevel windows"""
    win = tk.Toplevel()
    win.title(title)
    win.geometry(geometry)
    win.configure(bg="#ecf0f1")
    win.resizable(False, False)
    return win

def create_section_label(parent, text):
    """Helper function to create section labels with better styling"""
    frame = tk.Frame(parent, bg="#34495e", relief="raised", bd=2)
    frame.pack(fill="x", pady=(0, 20))
    
    label = tk.Label(frame, text=text, 
                   font=("Arial", 16, "bold"), 
                   bg="#34495e", 
                   fg="#ecf0f1",
                   pady=15)
    label.pack()
    return label

def create_styled_button(parent, text, command, bg="#3498db", width=25):
    """Helper function to create styled buttons with shadow"""
    # Create frame for shadow effect
    frame = tk.Frame(parent, bg="#ecf0f1")
    frame.pack(pady=7)
    
    btn = tk.Button(frame, text=text, width=width, command=command,
                   bg=bg, fg="white", font=("Arial", 11, "bold"),
                   relief="flat", cursor="hand2", pady=10,
                   activebackground=bg, activeforeground="white",
                   bd=0)
    btn.pack(padx=3, pady=3)
    
    # Determine hover color
    hover_colors = {
        "#27ae60": "#229954",  # Green
        "#f39c12": "#d68910",  # Orange
        "#e74c3c": "#c0392b",  # Red
        "#3498db": "#2980b9",  # Blue
        "#9b59b6": "#8e44ad",  # Purple
        "#7f8c8d": "#5d6d7e"   # Grey
    }
    hover_color = hover_colors.get(bg, bg)
    
    def on_enter(e):
        btn['background'] = hover_color
    
    def on_leave(e):
        btn['background'] = bg
    
    btn.bind("<Enter>", on_enter)
    btn.bind("<Leave>", on_leave)
    
    return btn
def create_labeled_entry(parent, label_text, width=40, row=None):
    """Create a styled label-entry pair"""
    frame = tk.Frame(parent, bg="#ecf0f1")
    if row is not None:
        frame.grid(row=row, column=0, columnspan=2, sticky="ew", padx=10, pady=8)
    else:
        frame.pack(fill="x", padx=10, pady=8)
    
    label = tk.Label(frame, text=label_text, 
                    font=("Arial", 10, "bold"),
                    bg="#ecf0f1", fg="#2c3e50",
                    anchor="w")
    label.pack(side="left", padx=(0, 10))
    
    entry = tk.Entry(frame, width=width, font=("Arial", 10),
                    relief="solid", bd=1,
                    highlightthickness=1,
                    highlightcolor="#3498db",
                    highlightbackground="#bdc3c7")
    entry.pack(side="right", padx=5)
    
    return entry

def add_separator(parent):
    """Add a visual separator line"""
    separator = tk.Frame(parent, height=2, bg="#bdc3c7", relief="sunken")
    separator.pack(fill="x", padx=20, pady=15)

# ============== IMPROVED MANAGEMENT WINDOWS ==============

# ------------------ IMPROVED CASE MANAGEMENT WINDOW ------------------
def open_case_window():
    case_win = create_styled_toplevel("Case Management", "400x620")
    
    create_section_label(case_win, "📁 CASE MANAGEMENT").pack(pady=15)

    buttons_config = [
        ("➕ Add New Case", lambda: add_case(case_win), "#27ae60"),
        ("✏️ Update Case", lambda: update_case(case_win), "#f39c12"),
        ("🗑️ Delete Case", lambda: delete_case(case_win), "#e74c3c"),
        ("🔍 Search Case", lambda: search_case(case_win), "#3498db"),
        ("📋 Display All Cases", lambda: display_cases(case_win), "#9b59b6"),
        ("← Back", case_win.destroy, "#7f8c8d")
    ]

    for text, cmd, color in buttons_config:
        create_styled_button(case_win, text, cmd, bg=color, width=30).pack(pady=6)


# ------------------ IMPROVED CRIMINAL MANAGEMENT WINDOW ------------------
def open_criminal_window():
    crim_win = create_styled_toplevel("Criminal Management", "400x620")
    
    create_section_label(crim_win, "👤 CRIMINAL MANAGEMENT").pack(pady=15)

    buttons_config = [
        ("➕ Add Criminal", lambda: add_criminal(crim_win), "#27ae60"),
        ("✏️ Update Criminal", lambda: update_criminal(crim_win), "#f39c12"),
        ("🗑️ Delete Criminal", lambda: delete_criminal(crim_win), "#e74c3c"),
        ("🔍 Search Criminal", lambda: search_criminal(crim_win), "#3498db"),
        ("📋 Display All Criminals", lambda: display_criminals(crim_win), "#9b59b6"),
        ("← Back", crim_win.destroy, "#7f8c8d")
    ]

    for text, cmd, color in buttons_config:
        create_styled_button(crim_win, text, cmd, bg=color, width=30).pack(pady=6)


# ------------------ IMPROVED OFFICER MANAGEMENT WINDOW ------------------
def open_officer_window():
    off_win = create_styled_toplevel("Officer Management", "400x620")
    
    create_section_label(off_win, "👮 OFFICER MANAGEMENT").pack(pady=15)

    buttons_config = [
        ("➕ Add Officer", lambda: add_officer(off_win), "#27ae60"),
        ("✏️ Update Officer", lambda: update_officer(off_win), "#f39c12"),
        ("🗑️ Delete Officer", lambda: delete_officer(off_win), "#e74c3c"),
        ("🔍 Search Officer", lambda: search_officer(off_win), "#3498db"),
        ("📋 Display All Officers", lambda: display_officers(off_win), "#9b59b6"),
        ("← Back", off_win.destroy, "#7f8c8d")
    ]

    for text, cmd, color in buttons_config:
        create_styled_button(off_win, text, cmd, bg=color, width=30).pack(pady=6)


# Keep all your existing add_case, update_case, delete_case, search_case, display_cases functions here
# Keep all your existing criminal management functions here
# Keep all your existing officer management functions here
# Keep all your existing arrest, case_assignment, and evidence management functions here


# ------------------ IMPROVED MAIN APP ------------------
def main_app():
    root = tk.Tk()
    root.title("Crime Record Management System")
    root.geometry("550x750")
    root.configure(bg="#1a252f")

    root.resizable(False, False)
    style_treeview()

    # Title Frame
    title_frame = tk.Frame(root, bg="#2c3e50", pady=25, relief="raised", bd=2)
    title_frame.pack(fill="x")
    
    tk.Label(title_frame, text="🔒 CRIME RECORD SYSTEM", 
             font=("Arial", 22, "bold"), 
             bg="#2c3e50", 
             fg="#ecf0f1").pack()
    
    tk.Label(title_frame, text="Integrated Database Management", 
             font=("Arial", 11, "italic"), 
             bg="#2c3e50", 
             fg="#95a5a6").pack(pady=5)

    # Main Content Frame
    content_frame = tk.Frame(root, bg="#1a252f")
    content_frame.pack(expand=True, fill="both", padx=40, pady=30)

    # Button style configuration
    button_config = {
        "width": 38,
        "font": ("Arial", 12, "bold"),
        "relief": "flat",
        "cursor": "hand2",
        "bd": 0,
        "pady": 14,
        "activeforeground": "white"
    }

    # Create buttons with icons and colors
    buttons = [
        ("📁 Case Management", open_case_window, "#3498db", "#2980b9"),
        ("👤 Criminal Information", open_criminal_window, "#e74c3c", "#c0392b"),
        ("👮 Officer Information", open_officer_window, "#2ecc71", "#27ae60"),
        ("🔒 Arrest Records", open_arrest_window, "#9b59b6", "#8e44ad"),
        ("📋 Case Assignments", open_case_assignment_window, "#f39c12", "#d68910"),
        ("🔍 Evidence Management", open_evidence_window, "#1abc9c", "#16a085"),
        ("🖨️ Print Reports", open_print_window, "#34495e", "#2c3e50"), 
    ]

    for text, command, bg_color, hover_color in buttons:
        btn_frame = tk.Frame(content_frame, bg="#1a252f")
        btn_frame.pack(pady=8)
        
        btn = tk.Button(btn_frame, text=text, command=command, 
                       bg=bg_color, fg="white", 
                       activebackground=hover_color, 

                       **button_config)
        btn.pack(padx=2, pady=2)
        
        # Hover effect
        def on_enter(e, btn=btn, color=hover_color):
            btn['background'] = color
            btn.config(font=("Arial", 12, "bold"))
        
        def on_leave(e, btn=btn, color=bg_color):
            btn['background'] = color
            btn.config(font=("Arial", 12, "bold"))
        
        btn.bind("<Enter>", on_enter)
        btn.bind("<Leave>", on_leave)

    # Footer
    footer_frame = tk.Frame(root, bg="#2c3e50", pady=12, relief="raised", bd=2)
    footer_frame.pack(fill="x", side="bottom")
    
    tk.Label(footer_frame, text="© 2025 Crime Record Database System | Version 2.0", 
             font=("Arial", 9), 
             bg="#2c3e50", 
             fg="#95a5a6").pack()

    root.mainloop()



def add_case(parent):
    win = tk.Toplevel(parent)
    win.title("Add Case")
    win.geometry("600x700")  # Increased height

    # ------------------ Case Fields ------------------
    fields = ["Crime Type", "Legal Status", "Date Opened (YYYY-MM-DD)",
              "Date Closed (YYYY-MM-DD)", "Hearing Date (YYYY-MM-DD)",
              "Judge Name", "Outcome", "Notes"]
    entries = {}
    for field in fields:
        tk.Label(win, text=field).pack()
        entry = tk.Entry(win, width=40)
        entry.pack(pady=2)
        entries[field] = entry

    # ------------------ Filter Entry ------------------
    tk.Label(win, text="Filter Criminals:").pack(pady=(10, 2))
    filter_entry = tk.Entry(win, width=40)
    filter_entry.pack(pady=2)

    # Scrollable frame for dynamic checkboxes with FIXED HEIGHT
    frame = tk.Frame(win, height=200)  # Fixed height
    frame.pack(fill="both", pady=5)
    frame.pack_propagate(False)  # Prevent frame from shrinking

    canvas = tk.Canvas(frame)
    scrollbar = tk.Scrollbar(frame, orient="vertical", command=canvas.yview)
    scrollable_frame = tk.Frame(canvas)

    scrollable_frame.bind(
        "<Configure>",
        lambda e: canvas.configure(scrollregion=canvas.bbox("all"))
    )

    canvas.create_window((0, 0), window=scrollable_frame, anchor="nw")
    canvas.configure(yscrollcommand=scrollbar.set)
    canvas.pack(side="left", fill="both", expand=True)
    scrollbar.pack(side="right", fill="y")

    # ------------------ Load Criminals ------------------
    criminal_vars = {}  # criminal_id -> (IntVar, Checkbutton)
    try:
        db = connect_db()
        cur = db.cursor()
        cur.execute("SELECT criminal_id, name, date_of_birth FROM Criminals")
        criminals = cur.fetchall()
        db.close()

        for cid, name, dob in criminals:
            var = tk.IntVar()
            chk = tk.Checkbutton(scrollable_frame, text=f"{name} - DOB:{dob} (ID:{cid})", variable=var)
            chk.pack(anchor="w")  # Pack all initially
            criminal_vars[cid] = (var, chk)
    except Exception as e:
        messagebox.showerror("Error", f"Failed to load criminals:\n{e}")

    # ------------------ Filter Function ------------------
    def filter_criminals(*args):
        term = filter_entry.get().lower()
        for cid, (var, chk) in criminal_vars.items():
            # Show checkbox if selected or if it matches the search term
            if var.get() == 1 or term in chk.cget("text").lower():
                chk.pack(anchor="w")
            else:
                chk.pack_forget()

    filter_entry.bind("<KeyRelease>", filter_criminals)

    # ------------------ Save Case ------------------
    def save_case():
        data = {f: e.get() for f, e in entries.items()}
        selected_ids = [cid for cid, (var, _) in criminal_vars.items() if var.get() == 1]
    
        data["Date Closed (YYYY-MM-DD)"] = data["Date Closed (YYYY-MM-DD)"] or None
        data["Hearing Date (YYYY-MM-DD)"] = data["Hearing Date (YYYY-MM-DD)"] or None
        if not selected_ids:
            messagebox.showwarning("Missing Data", "Please select at least one criminal.")
            return

        try:
            db = connect_db()
            cur = db.cursor()

            # Insert case
            cur.execute("""
                INSERT INTO Cases (crime_type, legal_status, date_opened, date_closed,
                                hearing_date, judge_name, outcome, notes)
                VALUES (%s,%s,%s,%s,%s,%s,%s,%s)
            """, (data["Crime Type"], data["Legal Status"], data["Date Opened (YYYY-MM-DD)"],
                data["Date Closed (YYYY-MM-DD)"], data["Hearing Date (YYYY-MM-DD)"],
                data["Judge Name"], data["Outcome"], data["Notes"]))
            case_id = cur.lastrowid

            # Link multiple criminals
            for cid in selected_ids:
                cur.execute("INSERT INTO Criminal_Case (criminal_id, case_id, role) VALUES (%s,%s,%s)",
                            (cid, case_id, "Primary Suspect"))

            db.commit()
            db.close()
            messagebox.showinfo("Success", "Case added successfully with linked criminals!")
            win.destroy()
        except mysql.connector.IntegrityError as e:
            if "Duplicate entry" in str(e):
                messagebox.showerror("Duplicate Error", "This case already exists in the database!")
            else:
                messagebox.showerror("Error", f"Database integrity error:\n{e}")
        except Exception as e:
            messagebox.showerror("Error", f"Database error:\n{e}")

    # ------------------ Save Button (VISIBLE AT BOTTOM) ------------------
    tk.Button(win, text="Save", command=save_case, bg="green", fg="white", 
              font=("Arial", 12, "bold"), pady=10).pack(pady=15)
    
# ------------------ UPDATE CASE ------------------
def update_case(parent):
    win = tk.Toplevel(parent)
    win.title("Update Case")
    win.geometry("600x750")

    tk.Label(win, text="Enter Case ID to Update:", font=("Arial", 10, "bold")).pack(pady=5)
    case_id_entry = tk.Entry(win, width=40)
    case_id_entry.pack(pady=5)

    # ------------------ Load Case Button ------------------
    def load_case_data():
        case_id = case_id_entry.get().strip()
        if not case_id:
            messagebox.showwarning("Input Error", "Please enter a Case ID.")
            return
        
        try:
            db = connect_db()
            cur = db.cursor()
            cur.execute("SELECT * FROM Cases WHERE case_id=%s", (case_id,))
            case = cur.fetchone()
            
            if not case:
                messagebox.showwarning("Not Found", f"Case ID {case_id} not found.")
                db.close()
                return
            
            # Populate fields with existing data
            entries["Crime Type"].delete(0, tk.END)
            entries["Crime Type"].insert(0, case[1] or "")
            
            entries["Legal Status"].delete(0, tk.END)
            entries["Legal Status"].insert(0, case[2] or "")
            
            entries["Date Opened (YYYY-MM-DD)"].delete(0, tk.END)
            entries["Date Opened (YYYY-MM-DD)"].insert(0, case[3] or "")
            
            entries["Date Closed (YYYY-MM-DD)"].delete(0, tk.END)
            entries["Date Closed (YYYY-MM-DD)"].insert(0, case[4] or "")
            
            entries["Hearing Date (YYYY-MM-DD)"].delete(0, tk.END)
            entries["Hearing Date (YYYY-MM-DD)"].insert(0, case[5] or "")
            
            entries["Judge Name"].delete(0, tk.END)
            entries["Judge Name"].insert(0, case[6] or "")
            
            entries["Outcome"].delete(0, tk.END)
            entries["Outcome"].insert(0, case[7] or "")
            
            entries["Notes"].delete(0, tk.END)
            entries["Notes"].insert(0, case[8] or "")
            
            # Load associated criminals
            cur.execute("""
                SELECT criminal_id FROM Criminal_Case WHERE case_id=%s
            """, (case_id,))
            associated_criminals = [row[0] for row in cur.fetchall()]
            
            # Check the appropriate criminals
            for cid, (var, _) in criminal_vars.items():
                if cid in associated_criminals:
                    var.set(1)
                else:
                    var.set(0)
            
            db.close()
            messagebox.showinfo("Success", "Case data loaded successfully!")
            
        except Exception as e:
            messagebox.showerror("Error", f"Database error:\n{e}")

    tk.Button(win, text="Load Case Data", command=load_case_data, bg="blue", fg="white").pack(pady=5)

    tk.Label(win, text="Update Case Details:", font=("Arial", 10, "bold")).pack(pady=10)

    # ------------------ Case Fields ------------------
    fields = ["Crime Type", "Legal Status", "Date Opened (YYYY-MM-DD)",
              "Date Closed (YYYY-MM-DD)", "Hearing Date (YYYY-MM-DD)",
              "Judge Name", "Outcome", "Notes"]
    entries = {}
    for field in fields:
        tk.Label(win, text=field).pack()
        entry = tk.Entry(win, width=40)
        entry.pack(pady=2)
        entries[field] = entry

    # ------------------ Filter Entry ------------------
    tk.Label(win, text="Filter Criminals:").pack(pady=(10, 2))
    filter_entry = tk.Entry(win, width=40)
    filter_entry.pack(pady=2)

    # Scrollable frame for dynamic checkboxes with FIXED HEIGHT
    frame = tk.Frame(win, height=150)  # Fixed height
    frame.pack(fill="both", pady=5)
    frame.pack_propagate(False)

    canvas = tk.Canvas(frame)
    scrollbar = tk.Scrollbar(frame, orient="vertical", command=canvas.yview)
    scrollable_frame = tk.Frame(canvas)

    scrollable_frame.bind(
        "<Configure>",
        lambda e: canvas.configure(scrollregion=canvas.bbox("all"))
    )

    canvas.create_window((0, 0), window=scrollable_frame, anchor="nw")
    canvas.configure(yscrollcommand=scrollbar.set)
    canvas.pack(side="left", fill="both", expand=True)
    scrollbar.pack(side="right", fill="y")

    # ------------------ Load Criminals ------------------
    criminal_vars = {}
    try:
        db = connect_db()
        cur = db.cursor()
        cur.execute("SELECT criminal_id, name, date_of_birth FROM Criminals")
        criminals = cur.fetchall()
        db.close()

        for cid, name, dob in criminals:
            var = tk.IntVar()
            chk = tk.Checkbutton(scrollable_frame, text=f"{name} - DOB:{dob} (ID:{cid})", variable=var)
            chk.pack(anchor="w")
            criminal_vars[cid] = (var, chk)
    except Exception as e:
        messagebox.showerror("Error", f"Failed to load criminals:\n{e}")

    # ------------------ Filter Function ------------------
    def filter_criminals(*args):
        term = filter_entry.get().lower()
        for cid, (var, chk) in criminal_vars.items():
            if var.get() == 1 or term in chk.cget("text").lower():
                chk.pack(anchor="w")
            else:
                chk.pack_forget()

    filter_entry.bind("<KeyRelease>", filter_criminals)

    # ------------------ Update Case Function ------------------
    def save_update():
        case_id = case_id_entry.get().strip()
        if not case_id:
            messagebox.showwarning("Input Error", "Please enter a Case ID.")
            return

        data = {f: e.get().strip() for f, e in entries.items()}
        selected_ids = [cid for cid, (var, _) in criminal_vars.items() if var.get() == 1]

        try:
            db = connect_db()
            cur = db.cursor()

            # ------------------ Build dynamic UPDATE query ------------------        
            update_fields = []
            update_values = []

            field_map = {
                "Crime Type": "crime_type",
                "Legal Status": "legal_status",
                "Date Opened (YYYY-MM-DD)": "date_opened",
                "Date Closed (YYYY-MM-DD)": "date_closed",
                "Hearing Date (YYYY-MM-DD)": "hearing_date",
                "Judge Name": "judge_name",
                "Outcome": "outcome",
                "Notes": "notes"
            }

            for gui_field, db_field in field_map.items():
                value = data[gui_field]
                if value != "":    # Only update if there is input
                    update_fields.append(f"{db_field}=%s")
                    update_values.append(value)

            if update_fields:  # Only run if there is something to update
                sql = f"UPDATE Cases SET {', '.join(update_fields)} WHERE case_id=%s"
                update_values.append(case_id)
                cur.execute(sql, tuple(update_values))

            # ------------------ Update Criminal associations ------------------
            # Only update if user modifies selection
            cur.execute("DELETE FROM Criminal_Case WHERE case_id=%s", (case_id,))
            for cid in selected_ids:
                cur.execute(
                    "INSERT INTO Criminal_Case (criminal_id, case_id, role) VALUES (%s,%s,%s)",
                    (cid, case_id, "Primary Suspect")
                )

            db.commit()
            db.close()

            messagebox.showinfo("Success", "Case updated successfully!")
            win.destroy()

        except Exception as e:
            messagebox.showerror("Error", f"Database error:\n{e}")


    # ------------------ Update Button ------------------
    tk.Button(win, text="Update Case", command=save_update, bg="orange", fg="white",
              font=("Arial", 12, "bold"), pady=10).pack(pady=15)

# ------------------ DELETE CASE ------------------
def delete_case(parent):
    win = tk.Toplevel(parent)
    win.title("Delete Case")
    win.geometry("450x450")

    tk.Label(win, text="Enter Case ID to Delete:", font=("Arial", 10, "bold")).pack(pady=5)
    case_id_entry = tk.Entry(win, width=30)
    case_id_entry.pack(pady=5)

    # --- Display Frame ---
    display_frame = tk.Frame(win)
    display_frame.pack(pady=10)

    labels = {}
    fields = ["Crime Type", "Legal Status", "Date Opened", "Date Closed", "Hearing Date", "Judge Name", "Outcome", "Notes", "Criminals"]
    for field in fields:
        lbl = tk.Label(display_frame, text=f"{field}: ", anchor="w", font=("Arial", 10))
        lbl.pack(fill="x")
        labels[field] = lbl

    # --- Load Case Data ---
    def load_case():
        cid = case_id_entry.get().strip()
        if not cid:
            messagebox.showwarning("Missing Input", "Please enter a Case ID.")
            return
        
        try:
            db = connect_db()
            cur = db.cursor()

            cur.execute("SELECT * FROM Cases WHERE case_id=%s", (cid,))
            case = cur.fetchone()

            if not case:
                messagebox.showwarning("Not Found", f"No case found with ID {cid}.")
                db.close()
                return
            
            # Load criminals linked
            cur.execute("""
                SELECT c.name FROM Criminal_Case cc
                JOIN Criminals c ON cc.criminal_id = c.criminal_id
                WHERE cc.case_id=%s
            """, (cid,))
            criminals = ", ".join([r[0] for r in cur.fetchall()]) or "None"

            db.close()

            # Populate preview labels
            labels["Crime Type"].config(text=f"Crime Type: {case[1] or ''}")
            labels["Legal Status"].config(text=f"Legal Status: {case[2] or ''}")
            labels["Date Opened"].config(text=f"Date Opened: {case[3] or ''}")
            labels["Date Closed"].config(text=f"Date Closed: {case[4] or ''}")
            labels["Hearing Date"].config(text=f"Hearing Date: {case[5] or ''}")
            labels["Judge Name"].config(text=f"Judge Name: {case[6] or ''}")
            labels["Outcome"].config(text=f"Outcome: {case[7] or ''}")
            labels["Notes"].config(text=f"Notes: {case[8] or ''}")
            labels["Criminals"].config(text=f"Criminals: {criminals}")

        except Exception as e:
            messagebox.showerror("Error", f"Database error:\n{e}")

    # --- Confirm Delete ---
    def confirm_delete():
        cid = case_id_entry.get().strip()
        if not cid:
            messagebox.showwarning("Missing Input", "Please load a Case ID before deleting.")
            return
        
        confirm = messagebox.askyesno("Confirm Delete",
                                      "Are you sure you want to delete this case?\n"
                                      "This will also remove all linked criminal-case records!")
        if not confirm:
            return
        
        try:
            db = connect_db()
            cur = db.cursor()

            # delete child table first (foreign key)
            cur.execute("DELETE FROM Criminal_Case WHERE case_id=%s", (cid,))
            cur.execute("DELETE FROM Cases WHERE case_id=%s", (cid,))
            
            db.commit()
            db.close()

            messagebox.showinfo("Deleted", f"Case ID {cid} successfully deleted.")
            win.destroy()

        except Exception as e:
            messagebox.showerror("Error", f"Database error:\n{e}")

    tk.Button(win, text="Load Case", bg="blue", fg="white",
              command=load_case).pack(pady=5)

    tk.Button(win, text="Delete Case", bg="red", fg="white",
              command=confirm_delete).pack(pady=10)


# ------------------ SEARCH CASE ------------------
def search_case(parent):
    win = tk.Toplevel(parent)
    win.title("Search Case")
    win.geometry("900x430")

    tk.Label(win, text="Enter Crime Type to Search:").pack()
    search_entry = tk.Entry(win, width=40)
    search_entry.pack(pady=5)

    frame = tk.Frame(win)
    frame.pack(fill="both", expand=True, pady=10)

    columns = ("case_id", "crime_type", "legal_status", "date_opened", 
               "date_closed", "hearing_date", "judge_name", "outcome", "notes", "criminal_name")

    tree = ttk.Treeview(frame, columns=columns, show="headings")
    tree.pack(side="left", fill="both", expand=True)

    for col in columns:
        tree.heading(col, text=col.replace("_", " ").title())
        tree.column(col, width=120, anchor="center")

    scrollbar = ttk.Scrollbar(frame, orient="vertical", command=tree.yview)
    scrollbar.pack(side="right", fill="y")
    tree.configure(yscroll=scrollbar.set)

    def do_search():
        term = search_entry.get().strip()
        if not term:
            messagebox.showwarning("Input Error", "Please enter a crime type to search.")
            return

        try:
            db = connect_db()
            cur = db.cursor()
            cur.execute("""
                SELECT c.case_id, c.crime_type, c.legal_status, c.date_opened, 
                       c.date_closed, c.hearing_date, c.judge_name, c.outcome, c.notes, cr.name
                FROM Cases c
                LEFT JOIN Criminal_Case cc ON c.case_id = cc.case_id
                LEFT JOIN Criminals cr ON cc.criminal_id = cr.criminal_id
                WHERE c.crime_type LIKE %s
            """, (f"%{term}%",))
            rows = cur.fetchall()
            db.close()

            for item in tree.get_children():
                tree.delete(item)

            if rows:
                for row in rows:
                    tree.insert("", tk.END, values=row)
            else:
                messagebox.showinfo("No Results", f"No cases found for '{term}'.")
        except Exception as e:
            messagebox.showerror("Error", f"Database error:\n{e}")

    tk.Button(win, text="Search", command=do_search,
          bg="#3498db", fg="white",
          font=("Arial", 11, "bold"),
          width=18, pady=8).pack(pady=8)


# ------------------ DISPLAY ALL CASES ------------------
def display_cases(parent):
    win = tk.Toplevel(parent)
    win.title("All Cases")
    win.geometry("1000x400")

    columns = ("case_id","crime_type","legal_status","date_opened",
               "date_closed","judge_name","outcome","criminal_name")

    tree = ttk.Treeview(win, columns=columns, show="headings")
    tree.pack(fill="both", expand=True)

    for col in columns:
        tree.heading(col, text=col.replace("_", " ").title())
        tree.column(col, width=120, anchor="center")

    try:
        db = connect_db()
        cur = db.cursor()
        cur.execute("""
            SELECT c.case_id, c.crime_type, c.legal_status, c.date_opened, 
                   c.date_closed, c.judge_name, c.outcome, cr.name
            FROM Cases c
            LEFT JOIN Criminal_Case cc ON c.case_id = cc.case_id
            LEFT JOIN Criminals cr ON cc.criminal_id = cr.criminal_id
        """)
        for row in cur.fetchall():
            tree.insert("", tk.END, values=row)
        db.close()
    except Exception as e:
        messagebox.showerror("Error", f"Database error:\n{e}")


# ------------------ ADD CRIMINAL ------------------
def add_criminal(parent):
    win = tk.Toplevel(parent)
    win.title("Add Criminal")
    fields = ["Name", "Date of Birth (YYYY-MM-DD)", "Gender", "Address"]
    entries = {}
    for field in fields:
        tk.Label(win, text=field).pack()
        entry = tk.Entry(win, width=40)
        entry.pack(pady=2)
        entries[field] = entry

    def save_criminal():
        data = {f: e.get() for f, e in entries.items()}
        try:
            db = connect_db()
            cur = db.cursor()
            cur.execute("""
                INSERT INTO Criminals (name, date_of_birth, gender, address)
                VALUES (%s,%s,%s,%s)
            """, (data["Name"], data["Date of Birth (YYYY-MM-DD)"], data["Gender"], data["Address"]))
            db.commit()
            db.close()
            messagebox.showinfo("Success", "Criminal added successfully!")
            win.destroy()
        except mysql.connector.IntegrityError as e:
            if "Duplicate entry" in str(e):
                messagebox.showerror("Duplicate Error", "A criminal with this name and birth date already exists!")
            else:
                messagebox.showerror("Error", f"Database integrity error:\n{e}")
        except Exception as e:
            messagebox.showerror("Error", f"Database error:\n{e}")

    tk.Button(win, text="Save", command=save_criminal).pack(pady=10)

# ------------------ UPDATE CRIMINAL ------------------
def update_criminal(parent):
    win = tk.Toplevel(parent)
    win.title("Update Criminal")

    tk.Label(win, text="Enter Criminal ID to Update:").pack()
    cid_entry = tk.Entry(win)
    cid_entry.pack(pady=2)

    tk.Label(win, text="New Name:").pack()
    name_entry = tk.Entry(win, width=40)
    name_entry.pack(pady=2)

    tk.Label(win, text="New Date of Birth (YYYY-MM-DD):").pack()
    dob_entry = tk.Entry(win, width=40)
    dob_entry.pack(pady=2)

    tk.Label(win, text="New Gender:").pack()
    gender_entry = tk.Entry(win, width=40)
    gender_entry.pack(pady=2)

    tk.Label(win, text="New Address:").pack()
    addr_entry = tk.Entry(win, width=40)
    addr_entry.pack(pady=2)

    # ----------------- LOAD EXISTING DATA -----------------
    def load_data():
        cid = cid_entry.get().strip()
        if not cid:
            messagebox.showwarning("Input Error", "Please enter Criminal ID.")
            return
        
        try:
            db = connect_db()
            cur = db.cursor()
            cur.execute("SELECT name, date_of_birth, gender, address FROM Criminals WHERE criminal_id=%s", (cid,))
            row = cur.fetchone()
            db.close()

            if not row:
                messagebox.showwarning("Not Found", f"Criminal ID {cid} not found.")
                return
            
            # Autofill fields
            name_entry.delete(0, tk.END)
            name_entry.insert(0, row[0] or "")

            dob_entry.delete(0, tk.END)
            dob_entry.insert(0, row[1] or "")

            gender_entry.delete(0, tk.END)
            gender_entry.insert(0, row[2] or "")

            addr_entry.delete(0, tk.END)
            addr_entry.insert(0, row[3] or "")

            messagebox.showinfo("Success", "Criminal data loaded successfully!")

        except Exception as e:
            messagebox.showerror("Error", f"Database error:\n{e}")

    tk.Button(win, text="Load Criminal Data", bg="blue", fg="white", command=load_data).pack(pady=5)

    # ----------------- UPDATE FUNCTION (UNCHANGED) -----------------
    def save_update():
        cid = cid_entry.get().strip()
        if not cid:
            messagebox.showwarning("Input Error", "Please enter Criminal ID.")
            return

        name = name_entry.get().strip()
        dob = dob_entry.get().strip()
        gender = gender_entry.get().strip()
        addr = addr_entry.get().strip()

        try:
            db = connect_db()
            cur = db.cursor()

            update_fields = []
            update_values = []

            if name != "":
                update_fields.append("name=%s")
                update_values.append(name)

            if dob != "":
                update_fields.append("date_of_birth=%s")
                update_values.append(dob)

            if gender != "":
                update_fields.append("gender=%s")
                update_values.append(gender)

            if addr != "":
                update_fields.append("address=%s")
                update_values.append(addr)

            if not update_fields:
                messagebox.showinfo("No Change", "No fields entered to update.")
                db.close()
                return

            sql = f"UPDATE Criminals SET {', '.join(update_fields)} WHERE criminal_id=%s"
            update_values.append(cid)

            try:
                cur.execute(sql, tuple(update_values))
                db.commit()
                messagebox.showinfo("Success", "Criminal updated successfully!")
                win.destroy()

            except mysql.connector.IntegrityError as err:
                db.rollback()

                if "Duplicate entry" in str(err):
                    messagebox.showerror(
                        "Duplicate Error",
                        "A criminal with the same *Name* and *Date of Birth* already exists!"
                    )
                else:
                    messagebox.showerror("Integrity Error", f"{err}")

            finally:
                db.close()

        except Exception as e:
            messagebox.showerror("Error", f"Database error:\n{e}")

    tk.Button(win, text="Update", command=save_update, bg="orange", fg="white").pack(pady=10)


# ------------------ DELETE CRIMINAL ------------------
def delete_criminal(parent):
    win = tk.Toplevel(parent)
    win.title("Delete Criminal")
    win.geometry("450x420")

    tk.Label(win, text="Enter Criminal ID to Delete:", font=("Arial", 10, "bold")).pack(pady=5)
    criminal_id_entry = tk.Entry(win, width=30)
    criminal_id_entry.pack(pady=5)

    # Display area
    display_frame = tk.Frame(win)
    display_frame.pack(pady=10)

    labels = {}
    fields = ["Name", "Date of Birth", "Gender", "Address", "Linked Cases"]
    for field in fields:
        lbl = tk.Label(display_frame, text=f"{field}: ", anchor="w", font=("Arial", 10))
        lbl.pack(fill="x")
        labels[field] = lbl

    # ------------------ Load Data ------------------
    def load_criminal():
        cid = criminal_id_entry.get().strip()
        if not cid:
            messagebox.showwarning("Input Required", "Please enter a Criminal ID.")
            return

        try:
            db = connect_db()
            cur = db.cursor()

            # Fetch criminal record
            cur.execute("SELECT * FROM Criminals WHERE criminal_id=%s", (cid,))
            criminal = cur.fetchone()

            if not criminal:
                messagebox.showwarning("Not Found", f"No criminal found with ID {cid}.")
                db.close()
                return

            # Fetch linked cases
            cur.execute("""
                SELECT c.crime_type 
                FROM Criminal_Case cc
                JOIN Cases c ON cc.case_id = c.case_id
                WHERE cc.criminal_id=%s
            """, (cid,))
            linked_cases = ", ".join([row[0] for row in cur.fetchall()]) or "None"

            db.close()

            # Display loaded data
            labels["Name"].config(text=f"Name: {criminal[1] or ''}")
            labels["Date of Birth"].config(text=f"Date of Birth: {criminal[2] or ''}")
            labels["Gender"].config(text=f"Gender: {criminal[3] or ''}")
            labels["Address"].config(text=f"Address: {criminal[4] or ''}")
            labels["Linked Cases"].config(text=f"Linked Cases: {linked_cases}")

        except Exception as e:
            messagebox.showerror("Error", f"Database error:\n{e}")

    # ------------------ Delete Data ------------------
    def confirm_delete():
        cid = criminal_id_entry.get().strip()
        if not cid:
            messagebox.showwarning("Missing Input", "Please load a Criminal ID before deleting.")
            return

        # Check if linked to cases (block delete for safety)
        try:
            confirm = messagebox.askyesno("Confirm Delete",
                                          "Deleting this criminal will permanently remove them.\n"
                                          "Are you sure you want to continue?")
            if not confirm:
                return

            db = connect_db()
            cur = db.cursor()

            # Remove link table entries first
            cur.execute("DELETE FROM Criminal_Case WHERE criminal_id=%s", (cid,))
            cur.execute("DELETE FROM Criminals WHERE criminal_id=%s", (cid,))

            db.commit()
            db.close()

            messagebox.showinfo("Deleted", f"Criminal ID {cid} successfully deleted.")
            win.destroy()

        except Exception as e:
            messagebox.showerror("Error", f"Database error:\n{e}")

    # ------------------ Buttons ------------------
    tk.Button(win, text="Load Criminal", bg="#3498db", fg="white",
              font=("Arial", 10, "bold"), pady=5, width=18,
              command=load_criminal).pack(pady=5)

    tk.Button(win, text="Delete Criminal", bg="red", fg="white",
              font=("Arial", 10, "bold"), pady=5, width=18,
              command=confirm_delete).pack(pady=5)


# ------------------ SEARCH CRIMINAL ------------------
def search_criminal(parent):
    win = tk.Toplevel(parent)
    win.title("Search Criminal")
    win.geometry("800x430")
    tk.Label(win, text="Enter Name to Search:").pack()
    search_entry = tk.Entry(win, width=40)
    search_entry.pack(pady=5)

    frame = tk.Frame(win)
    frame.pack(fill="both", expand=True, pady=10)

    columns = ("criminal_id", "name", "date_of_birth", "gender", "address")
    tree = ttk.Treeview(frame, columns=columns, show="headings")
    tree.pack(side="left", fill="both", expand=True)

    for col in columns:
        tree.heading(col, text=col.replace("_", " ").title())
        tree.column(col, width=150, anchor="center")

    scrollbar = ttk.Scrollbar(frame, orient="vertical", command=tree.yview)
    scrollbar.pack(side="right", fill="y")
    tree.configure(yscroll=scrollbar.set)

    def do_search():
        term = search_entry.get().strip()
        if not term:
            messagebox.showwarning("Input Error", "Please enter a name to search.")
            return
        try:
            db = connect_db()
            cur = db.cursor()
            cur.execute("SELECT * FROM Criminals WHERE name LIKE %s", (f"%{term}%",))
            rows = cur.fetchall()
            db.close()
            for item in tree.get_children():
                tree.delete(item)
            if rows:
                for row in rows:
                    tree.insert("", tk.END, values=row)
            else:
                messagebox.showinfo("No Results", f"No criminals found for '{term}'.")
        except Exception as e:
            messagebox.showerror("Error", f"Database error:\n{e}")

    tk.Button(win, text="Search", command=do_search).pack(pady=5)

# ------------------ DISPLAY ALL CRIMINALS ------------------
def display_criminals(parent):
    win = tk.Toplevel(parent)
    win.title("All Criminals")
    win.geometry("800x400")

    columns = ("criminal_id", "name", "date_of_birth", "gender", "address")
    tree = ttk.Treeview(win, columns=columns, show="headings")
    tree.pack(fill="both", expand=True)

    for col in columns:
        tree.heading(col, text=col.replace("_", " ").title())
        tree.column(col, width=150, anchor="center")

    try:
        db = connect_db()
        cur = db.cursor()
        cur.execute("SELECT * FROM Criminals")
        for row in cur.fetchall():
            tree.insert("", tk.END, values=row)
        db.close()
    except Exception as e:
        messagebox.showerror("Error", f"Database error:\n{e}")

# ------------------ ADD OFFICER ------------------
def add_officer(parent):
    win = tk.Toplevel(parent)
    win.title("Add Officer")
    win.geometry("400x350")

    fields = ["Officer Name", "Position", "Department", "Contact Info"]
    entries = {}
    for field in fields:
        tk.Label(win, text=field).pack()
        entry = tk.Entry(win, width=40)
        entry.pack(pady=2)
        entries[field] = entry

    def save_officer():
        data = {f: e.get() for f, e in entries.items()}
        try:
            db = connect_db()
            cur = db.cursor()
            cur.execute("""
                INSERT INTO Officers (name, position, department, contact_info)
                VALUES (%s,%s,%s,%s)
            """, (data["Officer Name"], data["Position"], data["Department"], data["Contact Info"]))
            db.commit()
            db.close()
            messagebox.showinfo("Success", "Officer added successfully!")
            win.destroy()
        except mysql.connector.IntegrityError as e:
            if "Duplicate entry" in str(e):
                messagebox.showerror("Duplicate Error", "An officer with this name and department already exists!")
            else:
                messagebox.showerror("Error", f"Database integrity error:\n{e}")
        except Exception as e:
            messagebox.showerror("Error", f"Database error:\n{e}")

    tk.Button(win, text="Save Officer", command=save_officer, bg="green", fg="white").pack(pady=10)

# ------------------ UPDATE OFFICER ------------------
def update_officer(parent):
    win = tk.Toplevel(parent)
    win.title("Update Officer")

    tk.Label(win, text="Enter Officer ID to Update:").pack()
    oid_entry = tk.Entry(win)
    oid_entry.pack(pady=2)

    fields = ["New Officer Name", "New Position", "New Department", "New Contact Info"]
    entries = {}

    for field in fields:
        tk.Label(win, text=field).pack()
        entry = tk.Entry(win, width=40)
        entry.pack(pady=2)
        entries[field] = entry

    # ------------ LOAD EXISTING DATA ------------
    def load_data():
        oid = oid_entry.get().strip()
        if not oid:
            messagebox.showwarning("Input Error", "Please enter Officer ID.")
            return
        
        try:
            db = connect_db()
            cur = db.cursor()
            cur.execute("SELECT name, position, department, contact_info FROM Officers WHERE officer_id=%s", (oid,))
            row = cur.fetchone()
            db.close()

            if not row:
                messagebox.showwarning("Not Found", f"Officer ID {oid} not found.")
                return
            
            # Autofill fields (keep empty if NULL)
            entries["New Officer Name"].delete(0, tk.END)
            entries["New Officer Name"].insert(0, row[0] or "")

            entries["New Position"].delete(0, tk.END)
            entries["New Position"].insert(0, row[1] or "")

            entries["New Department"].delete(0, tk.END)
            entries["New Department"].insert(0, row[2] or "")

            entries["New Contact Info"].delete(0, tk.END)
            entries["New Contact Info"].insert(0, row[3] or "")

            messagebox.showinfo("Success", "Officer data loaded successfully!")

        except Exception as e:
            messagebox.showerror("Error", f"Database error:\n{e}")

    tk.Button(win, text="Load Officer Data", bg="blue", fg="white", command=load_data).pack(pady=5)

    # ------------ UPDATE DATA (unchanged) ------------
    def save_update():
        oid = oid_entry.get().strip()

        if not oid:
            messagebox.showwarning("Input Error", "Please enter Officer ID.")
            return

        # Read user input
        data = {f: e.get().strip() for f, e in entries.items()}

        try:
            db = connect_db()
            cur = db.cursor()

            update_fields = []
            update_values = []

            # Logic for dynamic update
            if data["New Officer Name"] != "":
                update_fields.append("name=%s")
                update_values.append(data["New Officer Name"])

            if data["New Position"] != "":
                update_fields.append("position=%s")
                update_values.append(data["New Position"])

            if data["New Department"] != "":
                update_fields.append("department=%s")
                update_values.append(data["New Department"])

            if data["New Contact Info"] != "":
                update_fields.append("contact_info=%s")
                update_values.append(data["New Contact Info"])

            if not update_fields:
                messagebox.showinfo("No Change", "No fields entered to update.")
                db.close()
                return

            # Build final query
            sql = f"UPDATE Officers SET {', '.join(update_fields)} WHERE officer_id=%s"
            update_values.append(oid)

            try:
                cur.execute(sql, tuple(update_values))
                db.commit()
                messagebox.showinfo("Success", "Officer updated successfully!")
                win.destroy()

            except mysql.connector.IntegrityError as err:
                db.rollback()
                if "Duplicate entry" in str(err):
                    messagebox.showerror(
                        "Duplicate Error",
                        "Officer with same name and department already exists!"
                    )
                else:
                    messagebox.showerror("Integrity Error", f"{err}")

            finally:
                db.close()

        except Exception as e:
            messagebox.showerror("Error", f"Database error:\n{e}")

    tk.Button(win, text="Update Officer", command=save_update, bg="orange", fg="white").pack(pady=10)


# ------------------ DELETE OFFICER ------------------
def delete_officer(parent):
    win = tk.Toplevel(parent)
    win.title("Delete Officer")
    win.geometry("450x420")

    tk.Label(win, text="Enter Officer ID to Delete:", font=("Arial", 10, "bold")).pack(pady=5)
    officer_id_entry = tk.Entry(win, width=30)
    officer_id_entry.pack(pady=5)

    # Display area
    display_frame = tk.Frame(win)
    display_frame.pack(pady=10)

    labels = {}
    fields = ["Name", "Position", "Department", "Contact Info", "Assigned Cases"]
    for field in fields:
        lbl = tk.Label(display_frame, text=f"{field}: ", anchor="w", font=("Arial", 10))
        lbl.pack(fill="x")
        labels[field] = lbl

    # ------------------ Load Data ------------------
    def load_officer():
        oid = officer_id_entry.get().strip()
        if not oid:
            messagebox.showwarning("Input Required", "Please enter an Officer ID.")
            return

        try:
            db = connect_db()
            cur = db.cursor()

            # Fetch officer record
            cur.execute("SELECT * FROM Officers WHERE officer_id=%s", (oid,))
            officer = cur.fetchone()

            if not officer:
                messagebox.showwarning("Not Found", f"No officer found with ID {oid}.")
                db.close()
                return

            # Fetch assigned cases
            cur.execute("""
                SELECT c.crime_type 
                FROM Case_Handle ch
                JOIN Cases c ON ch.case_id = c.case_id
                WHERE ch.officer_id=%s
            """, (oid,))
            assignments = ", ".join([row[0] for row in cur.fetchall()]) or "None"

            db.close()

            # Display loaded data
            labels["Name"].config(text=f"Name: {officer[1] or ''}")
            labels["Position"].config(text=f"Position: {officer[2] or ''}")
            labels["Department"].config(text=f"Department: {officer[3] or ''}")
            labels["Contact Info"].config(text=f"Contact Info: {officer[4] or ''}")
            labels["Assigned Cases"].config(text=f"Assigned Cases: {assignments}")

        except Exception as e:
            messagebox.showerror("Error", f"Database error:\n{e}")

    # ------------------ Delete Data ------------------
    def confirm_delete():
        oid = officer_id_entry.get().strip()
        if not oid:
            messagebox.showwarning("Missing Input", "Please load an Officer ID before deleting.")
            return

        try:
            confirm = messagebox.askyesno("Confirm Delete",
                                          "Deleting this officer will permanently remove them.\n"
                                          "Are you sure you want to continue?")
            if not confirm:
                return

            db = connect_db()
            cur = db.cursor()

            # Remove related assignments
            cur.execute("DELETE FROM Case_Handle WHERE officer_id=%s", (oid,))
            cur.execute("DELETE FROM Officers WHERE officer_id=%s", (oid,))

            db.commit()
            db.close()

            messagebox.showinfo("Deleted", f"Officer ID {oid} successfully deleted.")
            win.destroy()

        except Exception as e:
            messagebox.showerror("Error", f"Database error:\n{e}")

    # ------------------ Buttons ------------------
    tk.Button(win, text="Load Officer", bg="#3498db", fg="white",
              font=("Arial", 10, "bold"), pady=5, width=18,
              command=load_officer).pack(pady=5)

    tk.Button(win, text="Delete Officer", bg="red", fg="white",
              font=("Arial", 10, "bold"), pady=5, width=18,
              command=confirm_delete).pack(pady=5)


# ------------------ SEARCH OFFICER ------------------
def search_officer(parent):
    win = tk.Toplevel(parent)
    win.title("Search Officer")
    win.geometry("800x430")
    tk.Label(win, text="Enter Name or Department to Search:").pack()
    search_entry = tk.Entry(win, width=40)
    search_entry.pack(pady=5)

    frame = tk.Frame(win)
    frame.pack(fill="both", expand=True, pady=10)

    columns = ("officer_id", "name", "position", "department", "contact_info")
    tree = ttk.Treeview(frame, columns=columns, show="headings")
    tree.pack(side="left", fill="both", expand=True)

    for col in columns:
        tree.heading(col, text=col.replace("_", " ").title())
        tree.column(col, width=150, anchor="center")

    scrollbar = ttk.Scrollbar(frame, orient="vertical", command=tree.yview)
    scrollbar.pack(side="right", fill="y")
    tree.configure(yscroll=scrollbar.set)

    def do_search():
        term = search_entry.get().strip()
        if not term:
            messagebox.showwarning("Input Error", "Please enter a term to search.")
            return
        try:
            db = connect_db()
            cur = db.cursor()
            cur.execute("""
                SELECT * FROM Officers
                WHERE name LIKE %s OR department LIKE %s
            """, (f"%{term}%", f"%{term}%"))
            rows = cur.fetchall()
            db.close()
            for item in tree.get_children():
                tree.delete(item)
            if rows:
                for row in rows:
                    tree.insert("", tk.END, values=row)
            else:
                messagebox.showinfo("No Results", f"No officers found for '{term}'.")
        except Exception as e:
            messagebox.showerror("Error", f"Database error:\n{e}")

    tk.Button(win, text="Search", command=do_search).pack(pady=5)

# ------------------ DISPLAY ALL OFFICERS ------------------
def display_officers(parent):
    win = tk.Toplevel(parent)
    win.title("All Officers")
    win.geometry("800x400")

    columns = ("officer_id", "name", "position", "department", "contact_info")
    tree = ttk.Treeview(win, columns=columns, show="headings")
    tree.pack(fill="both", expand=True)

    for col in columns:
        tree.heading(col, text=col.replace("_", " ").title())
        tree.column(col, width=150, anchor="center")

    try:
        db = connect_db()
        cur = db.cursor()
        cur.execute("SELECT * FROM Officers")
        for row in cur.fetchall():
            tree.insert("", tk.END, values=row)
        db.close()
    except Exception as e:
        messagebox.showerror("Error", f"Database error:\n{e}")
def open_arrest_window():
    win = tk.Toplevel()
    win.title("Arrest Management")
    win.geometry("1000x650")

    tk.Label(win, text="ARREST MANAGEMENT", font=("Arial", 14, "bold")).pack(pady=10)

    # ---------- Input Frame ----------
    frame_top = tk.LabelFrame(win, text=" Arrest Details ", padx=10, pady=10)
    frame_top.pack(fill="x", padx=10, pady=5)

    tk.Label(frame_top, text="Select Criminal:").grid(row=0, column=0, sticky="w", padx=5, pady=5)
    criminal_combo = ttk.Combobox(frame_top, width=30, state="readonly")
    criminal_combo.grid(row=0, column=1, padx=5, pady=5)

    tk.Label(frame_top, text="Select Officer:").grid(row=1, column=0, sticky="w", padx=5, pady=5)
    officer_combo = ttk.Combobox(frame_top, width=30, state="readonly")
    officer_combo.grid(row=1, column=1, padx=5, pady=5)

    tk.Label(frame_top, text="Arrested Date (YYYY-MM-DD):").grid(row=0, column=2, sticky="w", padx=5, pady=5)
    date_entry = tk.Entry(frame_top, width=20)
    date_entry.grid(row=0, column=3, padx=5, pady=5)

    tk.Label(frame_top, text="Location:").grid(row=1, column=2, sticky="w", padx=5, pady=5)
    location_entry = tk.Entry(frame_top, width=20)
    location_entry.grid(row=1, column=3, padx=5, pady=5)

    tk.Label(frame_top, text="Charges:").grid(row=2, column=0, sticky="w", padx=5, pady=5)
    charges_entry = tk.Entry(frame_top, width=50)
    charges_entry.grid(row=2, column=1, columnspan=3, padx=5, pady=5, sticky="ew")

    # Storage maps
    criminal_data, officer_data = {}, {}

    # ---------- Load Combobox Options ----------
    def load_options():
        try:
            db = connect_db()
            cur = db.cursor()

            cur.execute("SELECT criminal_id, name, date_of_birth FROM Criminals")
            criminals = cur.fetchall()
            criminal_list = []
            for cid, name, dob in criminals:
                display = f"{name} - DOB:{dob} (ID:{cid})"
                criminal_list.append(display)
                criminal_data[display] = cid
            criminal_combo['values'] = criminal_list

            cur.execute("SELECT officer_id, name, department FROM Officers")
            officers = cur.fetchall()
            officer_list = []
            for oid, name, dept in officers:
                display = f"{name} - Dept:{dept} (ID:{oid})"
                officer_list.append(display)
                officer_data[display] = oid
            officer_combo['values'] = officer_list

            db.close()
        except Exception as e:
            messagebox.showerror("Error", f"Database error:\n{e}")

    load_options()

    # ---------- Treeview ----------
    columns = ("arrest_id", "criminal_name", "officer_name", "arrested_date", "location", "charges")
    tree_frame = tk.Frame(win)
    tree_frame.pack(fill="both", expand=True, pady=10)

    tree = ttk.Treeview(tree_frame, columns=columns, show="headings")
    tree.pack(side="left", fill="both", expand=True)
    for col in columns:
        tree.heading(col, text=col.replace("_", " ").title())
        tree.column(col, width=150, anchor="center")

    scrollbar = ttk.Scrollbar(tree_frame, orient="vertical", command=tree.yview)
    scrollbar.pack(side="right", fill="y")
    tree.configure(yscroll=scrollbar.set)

    # ---------- Add Arrest ----------
    def add_arrest():
        try:
            criminal_sel = criminal_combo.get()
            officer_sel = officer_combo.get()

            if not criminal_sel or not officer_sel:
                messagebox.showwarning("Missing Data", "Please select both a criminal and an officer!")
                return

            criminal_id = criminal_data[criminal_sel]
            officer_id = officer_data[officer_sel]
            arrested_date = date_entry.get() or None
            location = location_entry.get() or None
            charges = charges_entry.get() or None

            db = connect_db()
            cur = db.cursor()
            cur.execute("""
                INSERT INTO Arrest (criminal_id, officer_id, arrested_date, location, charges)
                VALUES (%s, %s, %s, %s, %s)
            """, (criminal_id, officer_id, arrested_date, location, charges))
            db.commit()
            db.close()

            messagebox.showinfo("Success", "Arrest record added successfully!")
            load_arrests()
            clear_fields()

        except mysql.connector.IntegrityError as e:
            if "Duplicate entry" in str(e):
                messagebox.showerror("Duplicate Error", "This arrest record already exists!")
            else:
                messagebox.showerror("Integrity Error", f"{e}")
        except Exception as e:
            messagebox.showerror("Error", f"Database error:\n{e}")

    # ---------- Load Arrests ----------
    def load_arrests():
        try:
            db = connect_db()
            cur = db.cursor()
            cur.execute("""
                SELECT a.arrest_id, c.name, o.name, a.arrested_date, a.location, a.charges
                FROM Arrest a
                JOIN Criminals c ON a.criminal_id = c.criminal_id
                JOIN Officers o ON a.officer_id = o.officer_id
            """)
            rows = cur.fetchall()
            db.close()

            tree.delete(*tree.get_children())
            for row in rows:
                tree.insert("", tk.END, values=row)

        except Exception as e:
            messagebox.showerror("Error", f"Failed to load arrests:\n{e}")

    load_arrests()

    # ---------- Fill form when row selected ----------
    def on_row_select(event):
        selected = tree.focus()
        if not selected:
            return
        values = tree.item(selected)['values']

        arrest_id, crim_name, off_name, a_date, loc, chg = values

        # Set entries
        date_entry.delete(0, tk.END); date_entry.insert(0, a_date or "")
        location_entry.delete(0, tk.END); location_entry.insert(0, loc or "")
        charges_entry.delete(0, tk.END); charges_entry.insert(0, chg or "")

        # Match combobox text
        for k, v in criminal_data.items():
            if k.startswith(crim_name):
                criminal_combo.set(k)
                break
        for k, v in officer_data.items():
            if k.startswith(off_name):
                officer_combo.set(k)
                break

    tree.bind("<<TreeviewSelect>>", on_row_select)

    # ---------- Clear Form ----------
    def clear_fields():
        criminal_combo.set("")
        officer_combo.set("")
        date_entry.delete(0, tk.END)
        location_entry.delete(0, tk.END)
        charges_entry.delete(0, tk.END)

    # ---------- Update Arrest ----------
    def update_arrest():
        selected = tree.focus()
        if not selected:
            messagebox.showwarning("No Selection", "Please select an arrest record to update!")
            return

        arrest_id = tree.item(selected)['values'][0]

        # Convert blank to NULL
        criminal_id = criminal_data.get(criminal_combo.get()) if criminal_combo.get() else None
        officer_id = officer_data.get(officer_combo.get()) if officer_combo.get() else None
        arrested_date = date_entry.get() or None
        location = location_entry.get() or None
        charges = charges_entry.get() or None

        try:
            db = connect_db()
            cur = db.cursor()

            # Build dynamic update SQL
            fields = []
            values = []

            if criminal_id is not None:
                fields.append("criminal_id=%s")
                values.append(criminal_id)

            if officer_id is not None:
                fields.append("officer_id=%s")
                values.append(officer_id)

            if arrested_date is not None:
                fields.append("arrested_date=%s")
                values.append(arrested_date)

            if location is not None:
                fields.append("location=%s")
                values.append(location)

            if charges is not None:
                fields.append("charges=%s")
                values.append(charges)

            if not fields:
                messagebox.showinfo("No Change", "No fields entered to update.")
                return

            sql = f"UPDATE Arrest SET {', '.join(fields)} WHERE arrest_id=%s"
            values.append(arrest_id)

            try:
                cur.execute(sql, tuple(values))
                db.commit()
                messagebox.showinfo("Success", "Arrest updated successfully!")
                load_arrests()
                clear_fields()
            except mysql.connector.IntegrityError as err:
                db.rollback()
                if "Duplicate entry" in str(err):
                    messagebox.showerror("Duplicate Error", "This updated arrest already exists!")
                else:
                    messagebox.showerror("Integrity Error", f"{err}")

            finally:
                db.close()

        except Exception as e:
            messagebox.showerror("Error", f"Database error:\n{e}")

    # ---------- Delete Arrest ----------
    def delete_arrest():
        selected = tree.focus()
        if not selected:
            messagebox.showwarning("No Selection", "Please select an arrest record to delete!")
            return

        arrest_id = tree.item(selected)['values'][0]

        if not messagebox.askyesno("Confirm Delete", "Are you sure to delete this record?"):
            return

        try:
            db = connect_db()
            cur = db.cursor()
            cur.execute("DELETE FROM Arrest WHERE arrest_id=%s", (arrest_id,))
            db.commit()
            db.close()

            messagebox.showinfo("Success", "Arrest deleted successfully!")
            load_arrests()
            clear_fields()

        except Exception as e:
            messagebox.showerror("Error", f"Database error:\n{e}")

    # ---------- Buttons ----------
    button_frame = tk.Frame(win)
    button_frame.pack(pady=8)

    tk.Button(button_frame, text="Add Arrest", bg="green", fg="white", width=15, command=add_arrest).pack(side="left", padx=5)
    tk.Button(button_frame, text="Update Arrest", bg="orange", fg="white", width=15, command=update_arrest).pack(side="left", padx=5)
    tk.Button(button_frame, text="Delete Arrest", bg="red", fg="white", width=15, command=delete_arrest).pack(side="left", padx=5)
    tk.Button(button_frame, text="Clear Fields", width=15, command=clear_fields).pack(side="left", padx=5)
    tk.Button(button_frame, text="Refresh", width=15, command=load_arrests).pack(side="left", padx=5)


# ------------------ CASE ASSIGNMENT MANAGEMENT ------------------
def open_case_assignment_window():
    win = tk.Toplevel()
    win.title("Case Assignment Management")
    win.geometry("1000x650")

    tk.Label(win, text="CASE ASSIGNMENT MANAGEMENT", font=("Arial", 14, "bold")).pack(pady=10)

    # ---------- Input Frame ----------
    frame_top = tk.LabelFrame(win, text=" Assignment Details ", padx=10, pady=10)
    frame_top.pack(fill="x", padx=10, pady=5)

    tk.Label(frame_top, text="Select Case:").grid(row=0, column=0, sticky="w", padx=5, pady=5)
    case_combo = ttk.Combobox(frame_top, width=30, state="readonly")
    case_combo.grid(row=0, column=1, padx=5, pady=5)

    tk.Label(frame_top, text="Select Officer:").grid(row=1, column=0, sticky="w", padx=5, pady=5)
    officer_combo = ttk.Combobox(frame_top, width=30, state="readonly")
    officer_combo.grid(row=1, column=1, padx=5, pady=5)

    tk.Label(frame_top, text="Assignment Role:").grid(row=0, column=2, sticky="w", padx=5, pady=5)
    role_entry = tk.Entry(frame_top, width=20)
    role_entry.grid(row=0, column=3, padx=5, pady=5)

    tk.Label(frame_top, text="Assignment Date (YYYY-MM-DD):").grid(row=1, column=2, sticky="w", padx=5, pady=5)
    date_entry = tk.Entry(frame_top, width=20)
    date_entry.grid(row=1, column=3, padx=5, pady=5)

    # ---------- Load Options ----------
    case_data = {}
    officer_data = {}

    def load_options():
        try:
            db = connect_db()
            cur = db.cursor()

            cur.execute("SELECT case_id, crime_type FROM Cases")
            cases = cur.fetchall()
            case_list = []
            for case_id, crime_type in cases:
                display = f"{crime_type} (ID:{case_id})"
                case_list.append(display)
                case_data[display] = case_id
            case_combo['values'] = case_list

            cur.execute("SELECT officer_id, name, department FROM Officers")
            officers = cur.fetchall()
            officer_list = []
            for oid, name, dept in officers:
                display = f"{name} - Dept:{dept} (ID:{oid})"
                officer_list.append(display)
                officer_data[display] = oid
            officer_combo['values'] = officer_list

            db.close()
        except Exception as e:
            messagebox.showerror("Error", f"Database error:\n{e}")

    load_options()

    # ---------- Treeview ----------
    columns = ("id", "case_type", "officer_name", "assignment_role", "date_assignment")
    tree_frame = tk.Frame(win)
    tree_frame.pack(fill="both", expand=True, pady=10)

    tree = ttk.Treeview(tree_frame, columns=columns, show="headings")
    tree.pack(side="left", fill="both", expand=True)

    for col in columns:
        tree.heading(col, text=col.replace("_", " ").title())
        tree.column(col, width=160, anchor="center")

    scrollbar = ttk.Scrollbar(tree_frame, orient="vertical", command=tree.yview)
    scrollbar.pack(side="right", fill="y")
    tree.configure(yscroll=scrollbar.set)

    # ---------- Add Assignment ----------
    def add_assignment():
        try:
            case_sel = case_combo.get()
            officer_sel = officer_combo.get()

            if not case_sel or not officer_sel:
                messagebox.showwarning("Missing Data", "Please select both Case & Officer!")
                return

            case_id = case_data[case_sel]
            officer_id = officer_data[officer_sel]
            role = role_entry.get() or None
            date_assign = date_entry.get() or None

            db = connect_db()
            cur = db.cursor()
            cur.execute("""
                INSERT INTO Case_Handle (case_id, officer_id, assignment_role, date_assignment)
                VALUES (%s, %s, %s, %s)
            """, (case_id, officer_id, role, date_assign))
            db.commit()
            db.close()

            messagebox.showinfo("Success", "Assignment added successfully!")
            load_assignments()
            clear_fields()

        except mysql.connector.IntegrityError as e:
            if "Duplicate entry" in str(e):
                messagebox.showerror("Duplicate Error", "This case is already assigned to this officer for this role!")
            else:
                messagebox.showerror("Integrity Error", f"{e}")
        except Exception as e:
            messagebox.showerror("Error", f"Database error:\n{e}")

    # ---------- Load Assignments ----------
    def load_assignments():
        try:
            db = connect_db()
            cur = db.cursor()
            cur.execute("""
                SELECT ch.id, c.crime_type, o.name, ch.assignment_role, ch.date_assignment
                FROM Case_Handle ch
                JOIN Cases c ON ch.case_id = c.case_id
                JOIN Officers o ON ch.officer_id = o.officer_id
            """)
            rows = cur.fetchall()
            db.close()

            tree.delete(*tree.get_children())
            for row in rows:
                tree.insert("", tk.END, values=row)

        except Exception as e:
            messagebox.showerror("Error", f"Failed to load assignments:\n{e}")

    load_assignments()

    # ---------- Fill Form on Select ----------
    def on_row_select(event):
        selected = tree.focus()
        if not selected:
            return
        
        row = tree.item(selected)['values']
        _id, case_type, officer_name, role, date_assign = row

        role_entry.delete(0, tk.END); role_entry.insert(0, role or "")
        date_entry.delete(0, tk.END); date_entry.insert(0, date_assign or "")

        # match case text
        for k in case_data.keys():
            if k.startswith(case_type):
                case_combo.set(k)
                break
        
        # match officer text
        for k in officer_data.keys():
            if k.startswith(officer_name):
                officer_combo.set(k)
                break

    tree.bind("<<TreeviewSelect>>", on_row_select)

    # ---------- Clear Fields ----------
    def clear_fields():
        case_combo.set("")
        officer_combo.set("")
        role_entry.delete(0, tk.END)
        date_entry.delete(0, tk.END)

    # ---------- Update Assignment ----------
    def update_assignment():
        selected = tree.focus()
        if not selected:
            messagebox.showwarning("No Selection", "Please select an assignment to update!")
            return

        rec_id = tree.item(selected)['values'][0]

        case_id = case_data.get(case_combo.get()) if case_combo.get() else None
        officer_id = officer_data.get(officer_combo.get()) if officer_combo.get() else None
        role = role_entry.get().strip() or None
        date_assign = date_entry.get().strip() or None

        try:
            db = connect_db()
            cur = db.cursor()

            update_fields = []
            values = []

            if case_id is not None:
                update_fields.append("case_id=%s")
                values.append(case_id)

            if officer_id is not None:
                update_fields.append("officer_id=%s")
                values.append(officer_id)

            if role is not None:
                update_fields.append("assignment_role=%s")
                values.append(role)

            if date_assign is not None:
                update_fields.append("date_assignment=%s")
                values.append(date_assign)

            if not update_fields:
                messagebox.showinfo("No Change", "No fields were modified.")
                return

            sql = f"UPDATE Case_Handle SET {', '.join(update_fields)} WHERE id=%s"
            values.append(rec_id)

            try:
                cur.execute(sql, tuple(values))
                db.commit()
                messagebox.showinfo("Success", "Assignment updated successfully!")
                load_assignments()
                clear_fields()

            except mysql.connector.IntegrityError as err:
                db.rollback()
                if "Duplicate entry" in str(err):
                    messagebox.showerror("Duplicate Error", "Same assignment already exists!")
                else:
                    messagebox.showerror("Integrity Error", f"{err}")

            finally:
                db.close()

        except Exception as e:
            messagebox.showerror("Error", f"Database error:\n{e}")

    # ---------- Delete Assignment ----------
    def delete_assignment():
        selected = tree.focus()
        if not selected:
            messagebox.showwarning("No Selection", "Please select a record to delete!")
            return
        
        rec_id = tree.item(selected)['values'][0]

        if not messagebox.askyesno("Confirm Delete", "Are you sure you want to remove this assignment?"):
            return

        try:
            db = connect_db()
            cur = db.cursor()
            cur.execute("DELETE FROM Case_Handle WHERE id=%s", (rec_id,))
            db.commit()
            db.close()

            messagebox.showinfo("Success", "Assignment deleted successfully!")
            load_assignments()
            clear_fields()

        except Exception as e:
            messagebox.showerror("Error", f"Database error:\n{e}")

    # ---------- Buttons ----------
    btn_frame = tk.Frame(win)
    btn_frame.pack(pady=5)

    tk.Button(btn_frame, text="Add Assignment", bg="green", fg="white", width=15, command=add_assignment).pack(side="left", padx=5)
    tk.Button(btn_frame, text="Update Assignment", bg="orange", fg="white", width=15, command=update_assignment).pack(side="left", padx=5)
    tk.Button(btn_frame, text="Delete Assignment", bg="red", fg="white", width=15, command=delete_assignment).pack(side="left", padx=5)
    tk.Button(btn_frame, text="Clear Fields", width=15, command=clear_fields).pack(side="left", padx=5)
    tk.Button(btn_frame, text="Refresh", width=15, command=load_assignments).pack(side="left", padx=5)



def open_evidence_window():
    win = tk.Toplevel()
    win.title("Evidence Management")
    win.geometry("900x550")

    tk.Label(win, text="EVIDENCE MANAGEMENT", font=("Arial", 14, "bold")).pack(pady=10)

    # ---------- Input Frame ----------
    frame_top = tk.LabelFrame(win, text=" Evidence Details ", padx=10, pady=10)
    frame_top.pack(fill="x", padx=10, pady=5)

    tk.Label(frame_top, text="Select Case:").grid(row=0, column=0, sticky="w", padx=5, pady=5)
    case_combo = ttk.Combobox(frame_top, width=30, state="readonly")
    case_combo.grid(row=0, column=1, padx=5, pady=5)

    tk.Label(frame_top, text="Evidence Type:").grid(row=1, column=0, sticky="w", padx=5, pady=5)
    type_entry = tk.Entry(frame_top, width=30)
    type_entry.grid(row=1, column=1, padx=5, pady=5)

    tk.Label(frame_top, text="Date Collected (YYYY-MM-DD):").grid(row=2, column=0, sticky="w", padx=5, pady=5)
    date_entry = tk.Entry(frame_top, width=30)
    date_entry.grid(row=2, column=1, padx=5, pady=5)

    # ---------- Load Cases ----------
    case_data = {}

    def load_cases():
        try:
            db = connect_db()
            cur = db.cursor()
            cur.execute("SELECT case_id, crime_type FROM Cases")
            cases = cur.fetchall()
            case_list = []
            for cid, crime_type in cases:
                text = f"{crime_type} (ID:{cid})"
                case_list.append(text)
                case_data[text] = cid
            case_combo['values'] = case_list
            db.close()
        except Exception as e:
            messagebox.showerror("Error", f"Database error:\n{e}")

    load_cases()

    # ---------- Treeview ----------
    columns = ("evidence_id", "case_type", "type", "date_collected")
    tree_frame = tk.Frame(win)
    tree_frame.pack(fill="both", expand=True, pady=10)

    tree = ttk.Treeview(tree_frame, columns=columns, show="headings")
    tree.pack(side="left", fill="both", expand=True)

    for col in columns:
        tree.heading(col, text=col.replace("_", " ").title())
        tree.column(col, width=220, anchor="center")

    scrollbar = ttk.Scrollbar(tree_frame, orient="vertical", command=tree.yview)
    scrollbar.pack(side="right", fill="y")
    tree.configure(yscroll=scrollbar.set)

    # ---------- Add Evidence ----------
    def add_evidence():
        try:
            if not case_combo.get():
                messagebox.showwarning("Missing Data", "Please select a case!")
                return

            case_id = case_data[case_combo.get()]
            etype = type_entry.get().strip() or None
            collected_date = date_entry.get().strip() or None

            db = connect_db()
            cur = db.cursor()
            cur.execute("""
                INSERT INTO Evidence (case_id, type, date_collected)
                VALUES (%s, %s, %s)
            """, (case_id, etype, collected_date))
            db.commit()
            db.close()

            messagebox.showinfo("Success", "Evidence added successfully!")
            load_evidence()
            clear_fields()

        except mysql.connector.IntegrityError as e:
            if "Duplicate entry" in str(e):
                messagebox.showerror("Duplicate Error", "This evidence entry already exists!")
            else:
                messagebox.showerror("Integrity Error", f"{e}")
        except Exception as e:
            messagebox.showerror("Error", f"Database error:\n{e}")

    # ---------- Load Evidence ----------
    def load_evidence():
        try:
            db = connect_db()
            cur = db.cursor()
            cur.execute("""
                SELECT e.evidence_id, c.crime_type, e.type, e.date_collected
                FROM Evidence e
                JOIN Cases c ON e.case_id = c.case_id
            """)
            rows = cur.fetchall()
            db.close()

            tree.delete(*tree.get_children())
            for row in rows:
                tree.insert("", tk.END, values=row)

        except Exception as e:
            messagebox.showerror("Error", f"Failed to load evidence:\n{e}")

    load_evidence()

    # ---------- Fill Form From Row ----------
    def on_row_select(event):
        selected = tree.focus()
        if not selected:
            return
        
        evidence_id, case_type, etype, date_col = tree.item(selected)['values']

        # set fields
        type_entry.delete(0, tk.END); type_entry.insert(0, etype or "")
        date_entry.delete(0, tk.END); date_entry.insert(0, date_col or "")

        # set case combobox by matching displayed text
        for k in case_data.keys():
            if k.startswith(case_type):
                case_combo.set(k)
                break

    tree.bind("<<TreeviewSelect>>", on_row_select)

    # ---------- Clear Form ----------
    def clear_fields():
        case_combo.set("")
        type_entry.delete(0, tk.END)
        date_entry.delete(0, tk.END)

    # ---------- Update Evidence ----------
    def update_evidence():
        selected = tree.focus()
        if not selected:
            messagebox.showwarning("Selection Error", "Please select an evidence record first!")
            return

        evidence_id = tree.item(selected)['values'][0]

        case_id = case_data.get(case_combo.get()) if case_combo.get() else None
        etype = type_entry.get().strip() or None
        collected_date = date_entry.get().strip() or None

        try:
            db = connect_db()
            cur = db.cursor()

            update_fields = []
            update_values = []

            if case_id is not None:
                update_fields.append("case_id=%s")
                update_values.append(case_id)

            if etype is not None:
                update_fields.append("type=%s")
                update_values.append(etype)

            if collected_date is not None:
                update_fields.append("date_collected=%s")
                update_values.append(collected_date)

            if not update_fields:
                messagebox.showinfo("No Change", "No changes to update.")
                return

            sql = f"UPDATE Evidence SET {', '.join(update_fields)} WHERE evidence_id=%s"
            update_values.append(evidence_id)

            try:
                cur.execute(sql, tuple(update_values))
                db.commit()
                messagebox.showinfo("Success", "Evidence updated successfully!")
                load_evidence()
                clear_fields()

            except mysql.connector.IntegrityError as err:
                db.rollback()
                if "Duplicate entry" in str(err):
                    messagebox.showerror("Duplicate Error", "Evidence with same details already exists!")
                else:
                    messagebox.showerror("Integrity Error", f"{err}")

            finally:
                db.close()

        except Exception as e:
            messagebox.showerror("Error", f"Database error:\n{e}")

    # ---------- Delete Evidence ----------
    def delete_evidence():
        selected = tree.focus()
        if not selected:
            messagebox.showwarning("Selection Error", "Please select evidence to delete!")
            return

        evidence_id = tree.item(selected)['values'][0]

        confirm = messagebox.askyesno("Confirm Delete", "Are you sure you want to delete this evidence record?")
        if not confirm:
            return

        try:
            db = connect_db()
            cur = db.cursor()
            cur.execute("DELETE FROM Evidence WHERE evidence_id=%s", (evidence_id,))
            db.commit()
            db.close()

            messagebox.showinfo("Success", "Evidence deleted successfully!")
            load_evidence()
            clear_fields()

        except Exception as e:
            messagebox.showerror("Error", f"Database error:\n{e}")

    # ---------- Buttons ----------
    btn_frame = tk.Frame(win)
    btn_frame.pack(pady=5)

    tk.Button(btn_frame, text="Add Evidence", bg="green", fg="white",
            font=("Arial", 9), pady=25, width=15,
            command=add_evidence).pack(side="left", padx=5)

    tk.Button(btn_frame, text="Update Evidence", bg="orange", fg="white",
            font=("Arial", 9), pady=25, width=15,
            command=update_evidence).pack(side="left", padx=5)

    tk.Button(btn_frame, text="Delete Evidence", bg="red", fg="white",
            font=("Arial", 9), pady=25, width=15,
            command=delete_evidence).pack(side="left", padx=5)

    tk.Button(btn_frame, text="Clear Fields",
            font=("Arial", 9), pady=25, width=15,
            command=clear_fields).pack(side="left", padx=5)

    tk.Button(btn_frame, text="Refresh",
            font=("Arial", 9), pady=25, width=15,
            command=load_evidence).pack(side="left", padx=5)

from tkinter import ttk, messagebox
import mysql.connector
from datetime import datetime

# ------------------ PRINT REPORT WINDOW ------------------
def open_print_window():
    """Main window for printing reports"""
    print_win = tk.Toplevel()
    print_win.title("Print Reports")
    print_win.geometry("400x500")
    print_win.configure(bg="#ecf0f1")
    
    tk.Label(print_win, text="📄 PRINT REPORTS", 
             font=("Arial", 16, "bold"), 
             bg="#ecf0f1", 
             fg="#2c3e50").pack(pady=20)
    
    # Report buttons
    reports = [
        ("📁 All Cases Report", print_cases_report, "#3498db"),
        ("👤 All Criminals Report", print_criminals_report, "#e74c3c"),
        ("👮 All Officers Report", print_officers_report, "#27ae60"),
        ("🔒 All Arrests Report", print_arrests_report, "#9b59b6"),
        ("📋 Case Assignments Report", print_assignments_report, "#f39c12"),
        ("🔍 Evidence Report", print_evidence_report, "#1abc9c"),
        ("📊 Summary Report", print_summary_report, "#34495e"),
        ("← Back", print_win.destroy, "#7f8c8d")
    ]
    
    for text, command, color in reports:
        btn = tk.Button(print_win, text=text, width=30, command=command,
                       bg=color, fg="white", font=("Arial", 11),
                       relief="flat", cursor="hand2", pady=10)
        btn.pack(pady=6)


# ------------------ PRINT CASES REPORT ------------------
def print_cases_report():
    """Generate printable report of all cases"""
    try:
        db = connect_db()
        cur = db.cursor()
        cur.execute("""
            SELECT c.case_id, c.crime_type, c.legal_status, c.date_opened, 
                   c.judge_name, c.outcome, GROUP_CONCAT(cr.name SEPARATOR ', ') as criminals
            FROM Cases c
            LEFT JOIN Criminal_Case cc ON c.case_id = cc.case_id
            LEFT JOIN Criminals cr ON cc.criminal_id = cr.criminal_id
            GROUP BY c.case_id
        """)
        cases = cur.fetchall()
        db.close()
        
        # Create print window
        print_win = tk.Toplevel()
        print_win.title("Cases Report - Print Preview")
        print_win.geometry("900x600")
        
        # Add text widget with scrollbar
        text_frame = tk.Frame(print_win)
        text_frame.pack(fill="both", expand=True, padx=10, pady=10)
        
        scrollbar = tk.Scrollbar(text_frame)
        scrollbar.pack(side="right", fill="y")
        
        text_widget = tk.Text(text_frame, wrap="word", yscrollcommand=scrollbar.set,
                             font=("Courier", 10))
        text_widget.pack(fill="both", expand=True)
        scrollbar.config(command=text_widget.yview)
        
        # Generate report content
        report = generate_header("CASES REPORT")
        report += "=" * 100 + "\n\n"
        report += f"{'ID':<5} {'Crime Type':<20} {'Status':<15} {'Date Opened':<12} {'Judge':<20} {'Outcome':<15}\n"
        report += "-" * 100 + "\n"
        
        for case in cases:
            case_id, crime_type, status, date_opened, judge, outcome, criminals = case
            report += f"{case_id:<5} {crime_type[:19]:<20} {status[:14]:<15} "
            report += f"{str(date_opened):<12} {judge[:19] if judge else 'N/A':<20} "
            report += f"{outcome[:14] if outcome else 'N/A':<15}\n"
            if criminals:
                report += f"      Criminals: {criminals}\n"
            report += "\n"
        
        report += "=" * 100 + "\n"
        report += f"Total Cases: {len(cases)}\n"
        report += generate_footer()
        
        text_widget.insert("1.0", report)
        text_widget.config(state="disabled")
        
        # Print button
        tk.Button(print_win, text="🖨️ Print", command=lambda: print_text(text_widget),
                 bg="#27ae60", fg="white", font=("Arial", 12), pady=8).pack(pady=10)
        
    except Exception as e:
        messagebox.showerror("Error", f"Failed to generate report:\n{e}")


# ------------------ PRINT CRIMINALS REPORT ------------------
def print_criminals_report():
    """Generate printable report of all criminals"""
    try:
        db = connect_db()
        cur = db.cursor()
        cur.execute("""
            SELECT c.criminal_id, c.name, c.date_of_birth, c.gender, c.address,
                   COUNT(cc.case_id) as case_count
            FROM Criminals c
            LEFT JOIN Criminal_Case cc ON c.criminal_id = cc.criminal_id
            GROUP BY c.criminal_id
        """)
        criminals = cur.fetchall()
        db.close()
        
        # Create print window
        print_win = tk.Toplevel()
        print_win.title("Criminals Report - Print Preview")
        print_win.geometry("900x600")
        
        text_frame = tk.Frame(print_win)
        text_frame.pack(fill="both", expand=True, padx=10, pady=10)
        
        scrollbar = tk.Scrollbar(text_frame)
        scrollbar.pack(side="right", fill="y")
        
        text_widget = tk.Text(text_frame, wrap="word", yscrollcommand=scrollbar.set,
                             font=("Courier", 10))
        text_widget.pack(fill="both", expand=True)
        scrollbar.config(command=text_widget.yview)
        
        # Generate report
        report = generate_header("CRIMINALS REPORT")
        report += "=" * 100 + "\n\n"
        report += f"{'ID':<5} {'Name':<25} {'DOB':<12} {'Gender':<8} {'Cases':<8} {'Address':<30}\n"
        report += "-" * 100 + "\n"
        
        for criminal in criminals:
            crim_id, name, dob, gender, address, case_count = criminal
            report += f"{crim_id:<5} {name[:24]:<25} {str(dob):<12} {gender:<8} "
            report += f"{case_count:<8} {address[:29] if address else 'N/A':<30}\n"
        
        report += "=" * 100 + "\n"
        report += f"Total Criminals: {len(criminals)}\n"
        report += generate_footer()
        
        text_widget.insert("1.0", report)
        text_widget.config(state="disabled")
        
        tk.Button(print_win, text="🖨️ Print", command=lambda: print_text(text_widget),
                 bg="#27ae60", fg="white", font=("Arial", 12), pady=8).pack(pady=10)
        
    except Exception as e:
        messagebox.showerror("Error", f"Failed to generate report:\n{e}")


# ------------------ PRINT OFFICERS REPORT ------------------
def print_officers_report():
    """Generate printable report of all officers"""
    try:
        db = connect_db()
        cur = db.cursor()
        cur.execute("""
            SELECT o.officer_id, o.name, o.position, o.department, o.contact_info,
                   COUNT(ch.case_id) as cases_handled
            FROM Officers o
            LEFT JOIN Case_Handle ch ON o.officer_id = ch.officer_id
            GROUP BY o.officer_id
        """)
        officers = cur.fetchall()
        db.close()
        
        print_win = tk.Toplevel()
        print_win.title("Officers Report - Print Preview")
        print_win.geometry("900x600")
        
        text_frame = tk.Frame(print_win)
        text_frame.pack(fill="both", expand=True, padx=10, pady=10)
        
        scrollbar = tk.Scrollbar(text_frame)
        scrollbar.pack(side="right", fill="y")
        
        text_widget = tk.Text(text_frame, wrap="word", yscrollcommand=scrollbar.set,
                             font=("Courier", 10))
        text_widget.pack(fill="both", expand=True)
        scrollbar.config(command=text_widget.yview)
        
        report = generate_header("OFFICERS REPORT")
        report += "=" * 100 + "\n\n"
        report += f"{'ID':<5} {'Name':<25} {'Position':<20} {'Department':<20} {'Cases':<8} {'Contact':<15}\n"
        report += "-" * 100 + "\n"
        
        for officer in officers:
            off_id, name, position, dept, contact, cases = officer
            report += f"{off_id:<5} {name[:24]:<25} {position[:19]:<20} {dept[:19]:<20} "
            report += f"{cases:<8} {contact[:14] if contact else 'N/A':<15}\n"
        
        report += "=" * 100 + "\n"
        report += f"Total Officers: {len(officers)}\n"
        report += generate_footer()
        
        text_widget.insert("1.0", report)
        text_widget.config(state="disabled")
        
        tk.Button(print_win, text="🖨️ Print", command=lambda: print_text(text_widget),
                 bg="#27ae60", fg="white", font=("Arial", 12), pady=8).pack(pady=10)
        
    except Exception as e:
        messagebox.showerror("Error", f"Failed to generate report:\n{e}")


# ------------------ PRINT ARRESTS REPORT ------------------
def print_arrests_report():
    """Generate printable report of all arrests"""
    try:
        db = connect_db()
        cur = db.cursor()
        cur.execute("""
            SELECT a.arrest_id, c.name, o.name, a.arrested_date, a.location, a.charges
            FROM Arrest a
            JOIN Criminals c ON a.criminal_id = c.criminal_id
            JOIN Officers o ON a.officer_id = o.officer_id
            ORDER BY a.arrested_date DESC
        """)
        arrests = cur.fetchall()
        db.close()
        
        print_win = tk.Toplevel()
        print_win.title("Arrests Report - Print Preview")
        print_win.geometry("900x600")
        
        text_frame = tk.Frame(print_win)
        text_frame.pack(fill="both", expand=True, padx=10, pady=10)
        
        scrollbar = tk.Scrollbar(text_frame)
        scrollbar.pack(side="right", fill="y")
        
        text_widget = tk.Text(text_frame, wrap="word", yscrollcommand=scrollbar.set,
                             font=("Courier", 10))
        text_widget.pack(fill="both", expand=True)
        scrollbar.config(command=text_widget.yview)
        
        report = generate_header("ARRESTS REPORT")
        report += "=" * 100 + "\n\n"
        report += f"{'ID':<5} {'Criminal':<25} {'Officer':<25} {'Date':<12} {'Location':<30}\n"
        report += "-" * 100 + "\n"
        
        for arrest in arrests:
            arr_id, criminal, officer, date, location, charges = arrest
            report += f"{arr_id:<5} {criminal[:24]:<25} {officer[:24]:<25} "
            report += f"{str(date):<12} {location[:29] if location else 'N/A':<30}\n"
            report += f"      Charges: {charges}\n\n"
        
        report += "=" * 100 + "\n"
        report += f"Total Arrests: {len(arrests)}\n"
        report += generate_footer()
        
        text_widget.insert("1.0", report)
        text_widget.config(state="disabled")
        
        tk.Button(print_win, text="🖨️ Print", command=lambda: print_text(text_widget),
                 bg="#27ae60", fg="white", font=("Arial", 12), pady=8).pack(pady=10)
        
    except Exception as e:
        messagebox.showerror("Error", f"Failed to generate report:\n{e}")


# ------------------ PRINT CASE ASSIGNMENTS REPORT ------------------
def print_assignments_report():
    """Generate printable report of case assignments"""
    try:
        db = connect_db()
        cur = db.cursor()
        cur.execute("""
            SELECT ch.id, c.crime_type, o.name, ch.assignment_role, ch.date_assignment
            FROM Case_Handle ch
            JOIN Cases c ON ch.case_id = c.case_id
            JOIN Officers o ON ch.officer_id = o.officer_id
            ORDER BY ch.date_assignment DESC
        """)
        assignments = cur.fetchall()
        db.close()
        
        print_win = tk.Toplevel()
        print_win.title("Case Assignments Report - Print Preview")
        print_win.geometry("900x600")
        
        text_frame = tk.Frame(print_win)
        text_frame.pack(fill="both", expand=True, padx=10, pady=10)
        
        scrollbar = tk.Scrollbar(text_frame)
        scrollbar.pack(side="right", fill="y")
        
        text_widget = tk.Text(text_frame, wrap="word", yscrollcommand=scrollbar.set,
                             font=("Courier", 10))
        text_widget.pack(fill="both", expand=True)
        scrollbar.config(command=text_widget.yview)
        
        report = generate_header("CASE ASSIGNMENTS REPORT")
        report += "=" * 100 + "\n\n"
        report += f"{'ID':<5} {'Crime Type':<30} {'Officer':<25} {'Role':<20} {'Date':<12}\n"
        report += "-" * 100 + "\n"
        
        for assignment in assignments:
            asn_id, crime_type, officer, role, date = assignment
            report += f"{asn_id:<5} {crime_type[:29]:<30} {officer[:24]:<25} "
            report += f"{role[:19]:<20} {str(date):<12}\n"
        
        report += "=" * 100 + "\n"
        report += f"Total Assignments: {len(assignments)}\n"
        report += generate_footer()
        
        text_widget.insert("1.0", report)
        text_widget.config(state="disabled")
        
        tk.Button(print_win, text="🖨️ Print", command=lambda: print_text(text_widget),
                 bg="#27ae60", fg="white", font=("Arial", 12), pady=8).pack(pady=10)
        
    except Exception as e:
        messagebox.showerror("Error", f"Failed to generate report:\n{e}")


# ------------------ PRINT EVIDENCE REPORT ------------------
def print_evidence_report():
    """Generate printable report of evidence"""
    try:
        db = connect_db()
        cur = db.cursor()
        cur.execute("""
            SELECT e.evidence_id, c.crime_type, c.case_id, e.type, e.date_collected
            FROM Evidence e
            JOIN Cases c ON e.case_id = c.case_id
            ORDER BY e.date_collected DESC
        """)
        evidence = cur.fetchall()
        db.close()
        
        print_win = tk.Toplevel()
        print_win.title("Evidence Report - Print Preview")
        print_win.geometry("900x600")
        
        text_frame = tk.Frame(print_win)
        text_frame.pack(fill="both", expand=True, padx=10, pady=10)
        
        scrollbar = tk.Scrollbar(text_frame)
        scrollbar.pack(side="right", fill="y")
        
        text_widget = tk.Text(text_frame, wrap="word", yscrollcommand=scrollbar.set,
                             font=("Courier", 10))
        text_widget.pack(fill="both", expand=True)
        scrollbar.config(command=text_widget.yview)
        
        report = generate_header("EVIDENCE REPORT")
        report += "=" * 100 + "\n\n"
        report += f"{'Evid ID':<8} {'Case ID':<8} {'Crime Type':<35} {'Evidence Type':<30} {'Date Collected':<15}\n"
        report += "-" * 100 + "\n"
        
        for evid in evidence:
            evid_id, crime_type, case_id, etype, date_coll = evid
            report += f"{evid_id:<8} {case_id:<8} {crime_type[:34]:<35} "
            report += f"{etype[:29]:<30} {str(date_coll):<15}\n"
        
        report += "=" * 100 + "\n"
        report += f"Total Evidence Items: {len(evidence)}\n"
        report += generate_footer()
        
        text_widget.insert("1.0", report)
        text_widget.config(state="disabled")
        
        tk.Button(print_win, text="🖨️ Print", command=lambda: print_text(text_widget),
                 bg="#27ae60", fg="white", font=("Arial", 12), pady=8).pack(pady=10)
        
    except Exception as e:
        messagebox.showerror("Error", f"Failed to generate report:\n{e}")


# ------------------ PRINT SUMMARY REPORT ------------------
def print_summary_report():
    """Generate summary statistics report"""
    try:
        db = connect_db()
        cur = db.cursor()
        
        # Get statistics
        cur.execute("SELECT COUNT(*) FROM Cases")
        total_cases = cur.fetchone()[0]
        
        cur.execute("SELECT COUNT(*) FROM Criminals")
        total_criminals = cur.fetchone()[0]
        
        cur.execute("SELECT COUNT(*) FROM Officers")
        total_officers = cur.fetchone()[0]
        
        cur.execute("SELECT COUNT(*) FROM Arrest")
        total_arrests = cur.fetchone()[0]
        
        cur.execute("SELECT COUNT(*) FROM Evidence")
        total_evidence = cur.fetchone()[0]
        
        cur.execute("SELECT legal_status, COUNT(*) FROM Cases GROUP BY legal_status")
        case_status = cur.fetchall()
        
        cur.execute("SELECT crime_type, COUNT(*) FROM Cases GROUP BY crime_type ORDER BY COUNT(*) DESC LIMIT 5")
        top_crimes = cur.fetchall()
        
        db.close()
        
        print_win = tk.Toplevel()
        print_win.title("Summary Report - Print Preview")
        print_win.geometry("700x600")
        
        text_frame = tk.Frame(print_win)
        text_frame.pack(fill="both", expand=True, padx=10, pady=10)
        
        scrollbar = tk.Scrollbar(text_frame)
        scrollbar.pack(side="right", fill="y")
        
        text_widget = tk.Text(text_frame, wrap="word", yscrollcommand=scrollbar.set,
                             font=("Courier", 11))
        text_widget.pack(fill="both", expand=True)
        scrollbar.config(command=text_widget.yview)
        
        report = generate_header("CRIME RECORD DATABASE - SUMMARY REPORT")
        report += "=" * 80 + "\n\n"
        
        report += "OVERALL STATISTICS\n"
        report += "-" * 80 + "\n"
        report += f"Total Cases:            {total_cases}\n"
        report += f"Total Criminals:        {total_criminals}\n"
        report += f"Total Officers:         {total_officers}\n"
        report += f"Total Arrests:          {total_arrests}\n"
        report += f"Total Evidence Items:   {total_evidence}\n\n"
        
        report += "CASE STATUS BREAKDOWN\n"
        report += "-" * 80 + "\n"
        for status, count in case_status:
            report += f"{status if status else 'Unknown':<30} {count:>5} cases\n"
        report += "\n"
        
        report += "TOP 5 CRIME TYPES\n"
        report += "-" * 80 + "\n"
        for i, (crime, count) in enumerate(top_crimes, 1):
            report += f"{i}. {crime:<40} {count:>5} cases\n"
        
        report += "\n" + "=" * 80 + "\n"
        report += generate_footer()
        
        text_widget.insert("1.0", report)
        text_widget.config(state="disabled")
        
        tk.Button(print_win, text="🖨️ Print", command=lambda: print_text(text_widget),
                 bg="#27ae60", fg="white", font=("Arial", 12), pady=8).pack(pady=10)
        
    except Exception as e:
        messagebox.showerror("Error", f"Failed to generate report:\n{e}")


# ------------------ HELPER FUNCTIONS ------------------
def generate_header(title):
    """Generate report header"""
    now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    header = "\n"
    header += "╔" + "═" * 98 + "╗\n"
    header += "║" + title.center(98) + "║\n"
    header += "║" + "Crime Record Management System".center(98) + "║\n"
    header += "║" + f"Generated: {now}".center(98) + "║\n"
    header += "╚" + "═" * 98 + "╝\n\n"
    return header


def generate_footer():
    """Generate report footer"""
    footer = "\n\n"
    footer += "-" * 100 + "\n"
    footer += "End of Report".center(100) + "\n"
    footer += "Crime Record Management System © 2025".center(100) + "\n"
    footer += "-" * 100 + "\n"
    return footer


def print_text(text_widget):
    """Print the text content (sends to system print dialog)"""
    try:
        # Get all text from widget
        content = text_widget.get("1.0", "end-1c")
        
        # Save to temporary file and open print dialog
        import tempfile
        import os
        
        with tempfile.NamedTemporaryFile(mode='w', suffix='.txt', delete=False) as f:
            f.write(content)
            temp_path = f.name
        
        # Try to open with default text editor for printing
        if os.name == 'nt':  # Windows
            os.startfile(temp_path, 'print')
        else:  # Mac/Linux
            import subprocess
            subprocess.call(['lpr', temp_path])
        
        messagebox.showinfo("Print", "Report sent to printer!")
        
    except Exception as e:
        # Fallback: just show save dialog
        messagebox.showinfo("Print Alternative", 
                           "Please use Ctrl+P in the preview window to print,\n"
                           "or copy the text and paste into a text editor.")


if __name__ == "__main__":
    main_app()