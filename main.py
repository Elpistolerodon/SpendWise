import customtkinter as ctk
from database import init_db, add_expense, get_all_expenses, delete_expense, get_total_spent, get_subscriptions
from logic import validate_expense, get_current_date, format_desc


class SpendWiseApp(ctk.CTk):
    def __init__(self):
        super().__init__()
        self.geometry("450x600")
        self.title("SpendWise - Pro")

        # Initialize UI components and load data
        self.setup_ui()
        self.refresh_expenses()

    def setup_ui(self):
        """Sets up the main user interface components."""

        # Header title
        ctk.CTkLabel(self, text="Add Expense", font=("Arial", 20, "bold")).pack(pady=10)

        # Input fields
        self.cat_entry = ctk.CTkEntry(self, placeholder_text="Category")
        self.cat_entry.pack(pady=5)
        self.amt_entry = ctk.CTkEntry(self, placeholder_text="Amount")
        self.amt_entry.pack(pady=5)
        self.desc_entry = ctk.CTkEntry(self, placeholder_text="Description")
        self.desc_entry.pack(pady=5)

        # --- Keyboard Navigation Bindings ---
        # Category field navigation
        self.cat_entry.bind("<Down>", lambda e: self.amt_entry.focus())
        self.cat_entry.bind("<Return>", lambda e: self.amt_entry.focus())

        # Amount field navigation
        self.amt_entry.bind("<Up>", lambda e: self.cat_entry.focus())
        self.amt_entry.bind("<Down>", lambda e: self.desc_entry.focus())
        self.amt_entry.bind("<Return>", lambda e: self.desc_entry.focus())

        # Description field navigation
        self.desc_entry.bind("<Up>", lambda e: self.amt_entry.focus())
        self.desc_entry.bind("<Return>", lambda e: self.save_data())

        # Subscription toggle and save button
        self.sub_switch = ctk.CTkSwitch(self, text="Is this a subscription?")
        self.sub_switch.pack(pady=10)
        self.save_btn = ctk.CTkButton(self, text="Save Expense", command=self.save_data)
        self.save_btn.pack(pady=15)

        # Error message display
        self.error_label = ctk.CTkLabel(self, text="", text_color="red", font=("Arial", 12))
        self.error_label.pack(pady=2)

        # Filter toggle for subscriptions
        self.sub_only_switch = ctk.CTkSwitch(self, text="SUBS Only", command=self.refresh_expenses)
        self.sub_only_switch.pack(pady=5)

        # Scrollable list for expense history
        self.list_frame = ctk.CTkScrollableFrame(self, label_text="Recent Expenses")
        self.list_frame.pack(pady=10, fill="both", expand=True, padx=10)

        # Footer displaying the total balance
        self.total_label = ctk.CTkLabel(self, text="Total Spent: $0.00", font=("Arial", 16, "bold"))
        self.total_label.pack(pady=10, side="bottom")

    def save_data(self):
        """Validates input and saves expense to the database."""
        # Reset visual feedback colors
        default_border = ["#979DA2", "#565B5E"]
        self.cat_entry.configure(border_color=default_border)
        self.amt_entry.configure(border_color=default_border)
        self.desc_entry.configure(border_color=default_border)
        self.error_label.configure(text="")

        category = self.cat_entry.get().strip()
        amount_str = self.amt_entry.get().strip()
        description = self.desc_entry.get().strip()

        # Check for empty mandatory fields
        empty_fields = False
        if not category:
            self.cat_entry.configure(border_color="red")
            empty_fields = True
        if not amount_str:
            self.amt_entry.configure(border_color="red")
            empty_fields = True
        if not description:
            self.desc_entry.configure(border_color="red")
            empty_fields = True

        if empty_fields:
            self.error_label.configure(text="Please fill in all red fields")
            return

        # Technical validation of the amount format
        is_valid, amt = validate_expense(category, amount_str)

        if is_valid:
            is_sub = 1 if self.sub_switch.get() == 1 else 0
            add_expense(get_current_date(), category, amt, description, "Cash", is_sub)

            # Clear inputs and refresh the UI
            self.cat_entry.delete(0, 'end')
            self.amt_entry.delete(0, 'end')
            self.desc_entry.delete(0, 'end')
            self.sub_switch.deselect()
            self.refresh_expenses()
            self.cat_entry.focus()
        else:
            self.amt_entry.configure(border_color="red")
            self.error_label.configure(text="Invalid amount format!")

    def refresh_expenses(self):
        """Clears and reloads the expense list based on current filters."""
        # Clear existing rows
        for widget in self.list_frame.winfo_children():
            widget.destroy()

        # Fetch filtered or full data from database
        if hasattr(self, 'sub_only_switch') and self.sub_only_switch.get() == 1:
            expenses = get_subscriptions()
        else:
            expenses = get_all_expenses()

        # Dynamically build expense rows
        for exp in expenses:
            is_sub = exp[6]
            row = ctk.CTkFrame(self.list_frame, fg_color="transparent")
            row.pack(fill="x", pady=2)

            sub_text = "SUBS" if is_sub else ""
            sub_color = "red" if is_sub else "gray"

            ctk.CTkLabel(row, text=sub_text, text_color=sub_color, width=40, font=("Arial", 10, "bold")).pack(
                side="left")
            ctk.CTkLabel(row, text=exp[1], width=80).pack(side="left")  # Date column
            ctk.CTkLabel(row, text=exp[2], width=100, font=("Arial", 12, "bold")).pack(side="left")  # Category column
            ctk.CTkLabel(row, text=f"${exp[3]:.2f}", width=70).pack(side="left")  # Amount column

            # Description button (clickable for full view)
            ctk.CTkButton(row, text=format_desc(exp[4]), fg_color="transparent", text_color="gray",
                          width=100, anchor="w", command=lambda d=exp[4]: self.show_full_description(d)).pack(
                side="left", fill="x", expand=True)

            # Delete button
            ctk.CTkButton(row, text="X", width=30, fg_color="red",
                          command=lambda e_id=exp[0]: self.delete_and_refresh(e_id)).pack(side="right")

        # Update total summary
        self.total_label.configure(text=f"Total Spent: ${get_total_spent():.2f}")

    def show_full_description(self, description):
        """Displays a modal window with the full expense description."""
        top = ctk.CTkToplevel(self)
        top.title("Details")
        top.geometry("300x150")

        # Force window to the front
        top.grab_set()
        top.attributes("-topmost", True)
        top.lift()

        ctk.CTkLabel(top, text=description, wraplength=250, font=("Arial", 14)).pack(pady=20, padx=20)
        ctk.CTkButton(top, text="Close", command=top.destroy).pack(pady=10)

    def delete_and_refresh(self, expense_id):
        """Deletes an expense and updates the list."""
        delete_expense(expense_id)
        self.refresh_expenses()


if __name__ == "__main__":
    init_db()  # Database initialization
    app = SpendWiseApp()
    app.mainloop()