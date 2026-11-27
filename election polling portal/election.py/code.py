        self.make_button(bg, "Login", login).pack(pady=15)
        self.make_button(bg, "Back", self.home_page, color="#777777").pack(pady=5)


    def register_user(self):
        self.clear()
        bg = self.create_background()
        self.title_label(bg, "Register New Voter").pack(pady=40)
        tk.Label(bg, text="Username", bg=self.bg_color, font=("Arial", 14)).pack()
        username = tk.Entry(bg, font=("Arial", 14))
        username.pack(pady=5)
        tk.Label(bg, text="Password", bg=self.bg_color, font=("Arial", 14)).pack()
        password = tk.Entry(bg, show="*", font=("Arial", 14))
        password.pack(pady=5)

        def register():
            u, p = username.get().strip(), password.get()
            if not u or not p:
                messagebox.showerror("Error", "Username and password cannot be empty.")
            elif u in users:
                messagebox.showerror("Error", "User already exists.")
            else:
                users[u] = {"password": p, "role": "voter"}
                messagebox.showinfo("Success", "Registration successful!")
                self.home_page()

        self.make_button(bg, "Register", register).pack(pady=15)
        self.make_button(bg, "Back", self.home_page, color="#777777").pack(pady=5)


    def vote_page(self):
        self.clear()
        bg = self.create_background()
        self.title_label(bg, "Vote for a Candidate").pack(pady=40)
        choice = tk.StringVar(value="")
        for candidate in candidates:
            tk.Radiobutton(bg, text=candidate, variable=choice, value=candidate,
                          bg=self.bg_color, font=("Arial", 14)).pack(pady=5)

        def submit_vote():
            selected = choice.get()
            if not selected:
                messagebox.showwarning("Warning", "Please select a candidate.")
                return
            if self.current_user in voted_users:
                messagebox.showinfo("Info", "You have already voted.")
                self.home_page()
                return
            voted_users[self.current_user] = selected
            candidates[selected] += 1
            vote_log.append((self.current_user, selected))
            messagebox.showinfo("Success", f"You voted for {selected}.")
            if self.admin_logged_in:
                messagebox.showinfo("Admin Notification", f"A vote was cast for {selected}.")
            self.home_page()

        self.make_button(bg, "Submit Vote", submit_vote).pack(pady=15)
        self.make_button(bg, "Back", self.home_page, color="#777777").pack(pady=5)


    def admin_dashboard(self):
        self.clear()
        bg = self.create_background()
        self.title_label(bg, "Admin Dashboard").pack(pady=40)
        tk.Label(bg, text="Candidates:", bg=self.bg_color, font=("Arial", 16, "bold")).pack()
        for candidate, count in candidates.items():
            tk.Label(bg, text=f"{candidate}: {count} votes", bg=self.bg_color,
                    font=("Arial", 14)).pack()
        self.make_button(bg, "Add Candidate", self.add_candidate).pack(pady=10)
        self.make_button(bg, "Remove Candidate", self.remove_candidate).pack(pady=10)
        self.make_button(bg, "View Results", self.view_results).pack(pady=10)
        self.make_button(bg, "Recent Votes", self.view_recent_votes).pack(pady=10)
        self.make_button(bg, "Logout", self.home_page, color="#777777").pack(pady=20)

    def add_candidate(self):
        name = simpledialog.askstring("Add Candidate", "Enter candidate name:")
        if name:
            name = name.strip()
            if name and name not in candidates:
                candidates[name] = 0
                messagebox.showinfo("Success", f"Candidate {name} added.")
            else:
                messagebox.showerror("Error", "Candidate already exists or name is empty.")
        self.admin_dashboard()

    def remove_candidate(self):
        name = simpledialog.askstring("Remove Candidate", "Enter candidate name:")
        if name:
            name = name.strip()
            if name in candidates:
                del candidates[name]
                messagebox.showinfo("Removed", f"Candidate {name} removed.")
            else:
                messagebox.showerror("Error", "Candidate not found.")
        self.admin_dashboard()

    def view_results(self):
        result = "\n".join(f"{candidate}: {votes} votes" for candidate, votes in candidates.items())
        messagebox.showinfo("Election Results", result or "No candidates available.")


    def view_recent_votes(self):
        if not vote_log:
            messagebox.showinfo("Recent Votes", "No one has voted yet.")
        else:
            log_text = "\n".join(f"{voter} -> {candidate}" for voter, candidate in vote_log[-10:])
            messagebox.showinfo("Recent Votes", log_text)


if __name__ == "__main__":
    root = tk.Tk()
    app = ElectionApp(root)
    root.mainloop()
