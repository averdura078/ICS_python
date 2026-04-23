"""test_system.py"""

import customtkinter as ctk

# 1. Setup Architecture
ctk.set_appearance_mode("Dark")
app = ctk.CTk()
app.title("Audit: Success")
app.geometry("200x100")

# 2. Add Component
btn = ctk.CTkButton(app, text="System Online",
                    command=lambda: print("Check Passed."))
btn.pack(pady=20)

# 3. Launch
app.mainloop()
