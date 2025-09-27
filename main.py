import tkinter as tk
from tkinter import ttk, messagebox
from datetime import datetime, timedelta
import sqlite3
import json


class MovieTicketBookingSystem:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("Movie Ticket Booking System")
        self.root.geometry("1200x800")
        self.root.configure(bg="#1a1a2e")

        # Initialize database
        self.init_database()

        # Current booking data
        self.current_booking = {
            'movie': None,
            'theater': None,
            'show_time': None,
            'selected_seats': [],
            'total_price': 0
        }

        # Sample data
        self.movies = {
            "Avengers: Endgame": {"price": 250, "duration": "181 min", "genre": "Action"},
            "Spider-Man: No Way Home": {"price": 300, "duration": "148 min", "genre": "Action"},
            "The Dark Knight": {"price": 200, "duration": "152 min", "genre": "Crime"},
            "Inception": {"price": 220, "duration": "148 min", "genre": "Sci-Fi"},
            "Interstellar": {"price": 240, "duration": "169 min", "genre": "Sci-Fi"}
        }

        self.theaters = ["PVR Cinemas", "INOX", "Cinepolis", "SRS Cinemas"]

        self.show_times = ["10:00 AM", "1:00 PM", "4:00 PM", "7:00 PM", "10:00 PM"]

        # Start with main menu
        self.show_main_menu()

    def init_database(self):
        """Initialize SQLite database for bookings"""
        self.conn = sqlite3.connect('movie_bookings.db')
        self.cursor = self.conn.cursor()

        self.cursor.execute('''
            CREATE TABLE IF NOT EXISTS bookings (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                movie TEXT NOT NULL,
                theater TEXT NOT NULL,
                show_time TEXT NOT NULL,
                seats TEXT NOT NULL,
                total_price REAL NOT NULL,
                booking_date TEXT NOT NULL
            )
        ''')
        self.conn.commit()

    def clear_frame(self):
        """Clear all widgets from the current frame"""
        for widget in self.root.winfo_children():
            widget.destroy()

    def show_main_menu(self):
        """Display the main menu"""
        self.clear_frame()

        # Title
        title_label = tk.Label(self.root, text="🎬 MOVIE TICKET BOOKING SYSTEM",
                               font=("Arial", 28, "bold"),
                               fg="#eee8d5", bg="#1a1a2e")
        title_label.pack(pady=50)

        # Menu buttons
        button_frame = tk.Frame(self.root, bg="#1a1a2e")
        button_frame.pack(pady=50)

        btn_style = {"font": ("Arial", 14, "bold"), "width": 20, "height": 2,
                     "bg": "#16213e", "fg": "white", "relief": "flat"}

        book_btn = tk.Button(button_frame, text="📽️ Book Tickets",
                             command=self.show_movie_selection, **btn_style)
        book_btn.pack(pady=10)

        history_btn = tk.Button(button_frame, text="📋 Booking History",
                                command=self.show_booking_history, **btn_style)
        history_btn.pack(pady=10)

        exit_btn = tk.Button(button_frame, text="🚪 Exit",
                             command=self.root.quit, **btn_style)
        exit_btn.pack(pady=10)

    def show_movie_selection(self):
        """Display movie selection screen"""
        self.clear_frame()

        # Header
        header = tk.Label(self.root, text="🎭 Select Movie",
                          font=("Arial", 24, "bold"),
                          fg="#eee8d5", bg="#1a1a2e")
        header.pack(pady=20)

        # Movie list frame
        movie_frame = tk.Frame(self.root, bg="#1a1a2e")
        movie_frame.pack(pady=20, padx=50, fill="both", expand=True)

        # Create movie cards
        for i, (movie, details) in enumerate(self.movies.items()):
            card_frame = tk.Frame(movie_frame, bg="#16213e", relief="raised", bd=2)
            card_frame.pack(fill="x", pady=10, padx=20)

            # Movie info
            movie_label = tk.Label(card_frame, text=movie,
                                   font=("Arial", 16, "bold"),
                                   fg="white", bg="#16213e")
            movie_label.pack(side="left", padx=20, pady=10)

            details_text = f"Genre: {details['genre']} | Duration: {details['duration']} | Price: ₹{details['price']}"
            details_label = tk.Label(card_frame, text=details_text,
                                     font=("Arial", 10),
                                     fg="#b8b8b8", bg="#16213e")
            details_label.pack(side="left", padx=20)

            # Select button
            select_btn = tk.Button(card_frame, text="Select",
                                   font=("Arial", 12, "bold"),
                                   bg="#0f4c75", fg="white",
                                   command=lambda m=movie: self.select_movie(m))
            select_btn.pack(side="right", padx=20, pady=10)

        # Back button
        back_btn = tk.Button(self.root, text="🔙 Back to Main Menu",
                             font=("Arial", 12), bg="#dc3545", fg="white",
                             command=self.show_main_menu)
        back_btn.pack(pady=20)

    def select_movie(self, movie):
        """Set selected movie and show theater selection"""
        self.current_booking['movie'] = movie
        self.show_theater_selection()

    def show_theater_selection(self):
        """Display theater selection screen"""
        self.clear_frame()

        # Header
        header = tk.Label(self.root, text=f"🏢 Select Theater for '{self.current_booking['movie']}'",
                          font=("Arial", 20, "bold"),
                          fg="#eee8d5", bg="#1a1a2e")
        header.pack(pady=30)

        # Theater selection
        theater_frame = tk.Frame(self.root, bg="#1a1a2e")
        theater_frame.pack(pady=30)

        for theater in self.theaters:
            theater_btn = tk.Button(theater_frame, text=f"🏛️ {theater}",
                                    font=("Arial", 14), width=25, height=2,
                                    bg="#16213e", fg="white",
                                    command=lambda t=theater: self.select_theater(t))
            theater_btn.pack(pady=10)

        # Back button
        back_btn = tk.Button(self.root, text="🔙 Back to Movies",
                             font=("Arial", 12), bg="#dc3545", fg="white",
                             command=self.show_movie_selection)
        back_btn.pack(pady=30)

    def select_theater(self, theater):
        """Set selected theater and show time selection"""
        self.current_booking['theater'] = theater
        self.show_time_selection()

    def show_time_selection(self):
        """Display show time selection screen"""
        self.clear_frame()

        # Header
        header = tk.Label(self.root,
                          text=f"⏰ Select Show Time\n{self.current_booking['movie']} at {self.current_booking['theater']}",
                          font=("Arial", 18, "bold"),
                          fg="#eee8d5", bg="#1a1a2e")
        header.pack(pady=30)

        # Time selection
        time_frame = tk.Frame(self.root, bg="#1a1a2e")
        time_frame.pack(pady=30)

        for time in self.show_times:
            time_btn = tk.Button(time_frame, text=f"🕐 {time}",
                                 font=("Arial", 14), width=20, height=2,
                                 bg="#16213e", fg="white",
                                 command=lambda t=time: self.select_time(t))
            time_btn.pack(pady=8)

        # Back button
        back_btn = tk.Button(self.root, text="🔙 Back to Theaters",
                             font=("Arial", 12), bg="#dc3545", fg="white",
                             command=self.show_theater_selection)
        back_btn.pack(pady=30)

    def select_time(self, show_time):
        """Set selected time and show seat selection"""
        self.current_booking['show_time'] = show_time
        self.show_seat_selection()

    def show_seat_selection(self):
        """Display seat selection screen"""
        self.clear_frame()

        # Header
        header = tk.Label(self.root,
                          text=f"💺 Select Seats\n{self.current_booking['movie']} | {self.current_booking['theater']} | {self.current_booking['show_time']}",
                          font=("Arial", 16, "bold"),
                          fg="#eee8d5", bg="#1a1a2e")
        header.pack(pady=20)

        # Screen indicator
        screen_label = tk.Label(self.root, text="🎬 SCREEN 🎬",
                                font=("Arial", 14, "bold"),
                                fg="white", bg="#dc3545")
        screen_label.pack(pady=10)

        # Seat grid
        seat_frame = tk.Frame(self.root, bg="#1a1a2e")
        seat_frame.pack(pady=20)

        self.seat_buttons = {}
        self.current_booking['selected_seats'] = []

        # Create seat grid (8 rows, 10 seats per row)
        rows = ['A', 'B', 'C', 'D', 'E', 'F', 'G', 'H']
        for i, row in enumerate(rows):
            row_frame = tk.Frame(seat_frame, bg="#1a1a2e")
            row_frame.pack(pady=2)

            # Row label
            tk.Label(row_frame, text=row, font=("Arial", 12, "bold"),
                     fg="white", bg="#1a1a2e", width=2).pack(side="left", padx=5)

            for j in range(1, 11):
                seat_id = f"{row}{j}"
                seat_btn = tk.Button(row_frame, text=seat_id,
                                     font=("Arial", 8), width=4, height=2,
                                     bg="#28a745", fg="white",
                                     command=lambda s=seat_id: self.toggle_seat(s))
                seat_btn.pack(side="left", padx=2)
                self.seat_buttons[seat_id] = seat_btn

        # Legend
        legend_frame = tk.Frame(self.root, bg="#1a1a2e")
        legend_frame.pack(pady=10)

        tk.Label(legend_frame, text="🟢 Available", fg="#28a745", bg="#1a1a2e").pack(side="left", padx=10)
        tk.Label(legend_frame, text="🔵 Selected", fg="#007bff", bg="#1a1a2e").pack(side="left", padx=10)
        tk.Label(legend_frame, text="🔴 Booked", fg="#dc3545", bg="#1a1a2e").pack(side="left", padx=10)

        # Booking summary
        self.summary_label = tk.Label(self.root, text="Selected Seats: None | Total: ₹0",
                                      font=("Arial", 14, "bold"),
                                      fg="#ffc107", bg="#1a1a2e")
        self.summary_label.pack(pady=10)

        # Buttons
        button_frame = tk.Frame(self.root, bg="#1a1a2e")
        button_frame.pack(pady=20)

        proceed_btn = tk.Button(button_frame, text="💳 Proceed to Payment",
                                font=("Arial", 12, "bold"), bg="#28a745", fg="white",
                                command=self.show_payment_screen)
        proceed_btn.pack(side="left", padx=10)

        back_btn = tk.Button(button_frame, text="🔙 Back to Times",
                             font=("Arial", 12), bg="#dc3545", fg="white",
                             command=self.show_time_selection)
        back_btn.pack(side="left", padx=10)

    def toggle_seat(self, seat_id):
        """Toggle seat selection"""
        if seat_id in self.current_booking['selected_seats']:
            # Deselect seat
            self.current_booking['selected_seats'].remove(seat_id)
            self.seat_buttons[seat_id].config(bg="#28a745")
        else:
            # Select seat
            self.current_booking['selected_seats'].append(seat_id)
            self.seat_buttons[seat_id].config(bg="#007bff")

        # Update summary
        self.update_booking_summary()

    def update_booking_summary(self):
        """Update booking summary display"""
        selected_seats = self.current_booking['selected_seats']
        movie_price = self.movies[self.current_booking['movie']]['price']
        total_price = len(selected_seats) * movie_price
        self.current_booking['total_price'] = total_price

        seats_text = ", ".join(selected_seats) if selected_seats else "None"
        summary_text = f"Selected Seats: {seats_text} | Total: ₹{total_price}"
        self.summary_label.config(text=summary_text)

    def show_payment_screen(self):
        """Display payment screen"""
        if not self.current_booking['selected_seats']:
            messagebox.showwarning("No Seats Selected", "Please select at least one seat.")
            return

        self.clear_frame()

        # Header
        header = tk.Label(self.root, text="💳 Payment Details",
                          font=("Arial", 24, "bold"),
                          fg="#eee8d5", bg="#1a1a2e")
        header.pack(pady=30)

        # Booking summary
        summary_frame = tk.Frame(self.root, bg="#16213e", relief="raised", bd=2)
        summary_frame.pack(pady=20, padx=50, fill="x")

        tk.Label(summary_frame, text="📋 BOOKING SUMMARY",
                 font=("Arial", 16, "bold"), fg="white", bg="#16213e").pack(pady=10)

        details = [
            ("Movie:", self.current_booking['movie']),
            ("Theater:", self.current_booking['theater']),
            ("Show Time:", self.current_booking['show_time']),
            ("Seats:", ", ".join(self.current_booking['selected_seats'])),
            ("Total Amount:", f"₹{self.current_booking['total_price']}")
        ]

        for label, value in details:
            detail_frame = tk.Frame(summary_frame, bg="#16213e")
            detail_frame.pack(fill="x", padx=20, pady=5)
            tk.Label(detail_frame, text=label, font=("Arial", 12, "bold"),
                     fg="#ffc107", bg="#16213e").pack(side="left")
            tk.Label(detail_frame, text=value, font=("Arial", 12),
                     fg="white", bg="#16213e").pack(side="right")

        # Payment form
        payment_frame = tk.Frame(self.root, bg="#16213e", relief="raised", bd=2)
        payment_frame.pack(pady=20, padx=50, fill="x")

        tk.Label(payment_frame, text="💰 PAYMENT INFORMATION",
                 font=("Arial", 16, "bold"), fg="white", bg="#16213e").pack(pady=10)

        # Form fields
        fields = [("Card Number:", "card_number"), ("Cardholder Name:", "cardholder_name"),
                  ("Expiry Date (MM/YY):", "expiry"), ("CVV:", "cvv")]

        self.payment_entries = {}
        for label, field in fields:
            field_frame = tk.Frame(payment_frame, bg="#16213e")
            field_frame.pack(fill="x", padx=20, pady=5)
            tk.Label(field_frame, text=label, font=("Arial", 12),
                     fg="white", bg="#16213e", width=20, anchor="w").pack(side="left")
            entry = tk.Entry(field_frame, font=("Arial", 12), width=30)
            entry.pack(side="right", padx=10)
            self.payment_entries[field] = entry

        # Buttons
        button_frame = tk.Frame(self.root, bg="#1a1a2e")
        button_frame.pack(pady=30)

        confirm_btn = tk.Button(button_frame, text="✅ Confirm Payment",
                                font=("Arial", 14, "bold"), bg="#28a745", fg="white",
                                command=self.confirm_booking)
        confirm_btn.pack(side="left", padx=10)

        back_btn = tk.Button(button_frame, text="🔙 Back to Seats",
                             font=("Arial", 12), bg="#dc3545", fg="white",
                             command=self.show_seat_selection)
        back_btn.pack(side="left", padx=10)

    def confirm_booking(self):
        """Confirm and save booking"""
        # Validate payment fields
        for field, entry in self.payment_entries.items():
            if not entry.get().strip():
                messagebox.showerror("Incomplete Information", f"Please fill in {field.replace('_', ' ').title()}")
                return

        # Save booking to database
        booking_date = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        seats_json = json.dumps(self.current_booking['selected_seats'])

        self.cursor.execute('''
            INSERT INTO bookings (movie, theater, show_time, seats, total_price, booking_date)
            VALUES (?, ?, ?, ?, ?, ?)
        ''', (self.current_booking['movie'], self.current_booking['theater'],
              self.current_booking['show_time'], seats_json,
              self.current_booking['total_price'], booking_date))
        self.conn.commit()

        # Show success message
        messagebox.showinfo("Booking Confirmed!",
                            f"Your booking has been confirmed!\n\n"
                            f"Movie: {self.current_booking['movie']}\n"
                            f"Theater: {self.current_booking['theater']}\n"
                            f"Show Time: {self.current_booking['show_time']}\n"
                            f"Seats: {', '.join(self.current_booking['selected_seats'])}\n"
                            f"Total Paid: ₹{self.current_booking['total_price']}")

        # Reset booking data
        self.current_booking = {
            'movie': None, 'theater': None, 'show_time': None,
            'selected_seats': [], 'total_price': 0
        }

        self.show_main_menu()

    def show_booking_history(self):
        """Display booking history"""
        self.clear_frame()

        # Header
        header = tk.Label(self.root, text="📋 Booking History",
                          font=("Arial", 24, "bold"),
                          fg="#eee8d5", bg="#1a1a2e")
        header.pack(pady=30)

        # Create treeview for bookings
        tree_frame = tk.Frame(self.root, bg="#1a1a2e")
        tree_frame.pack(pady=20, padx=20, fill="both", expand=True)

        columns = ("ID", "Movie", "Theater", "Show Time", "Seats", "Amount", "Date")
        tree = ttk.Treeview(tree_frame, columns=columns, show="headings", height=15)

        for col in columns:
            tree.heading(col, text=col)
            tree.column(col, width=150)

        # Fetch and display bookings
        self.cursor.execute("SELECT * FROM bookings ORDER BY booking_date DESC")
        bookings = self.cursor.fetchall()

        for booking in bookings:
            seats = json.loads(booking[4])
            seats_str = ", ".join(seats)
            tree.insert("", "end", values=(
                booking[0], booking[1], booking[2], booking[3],
                seats_str, f"₹{booking[5]}", booking[6]
            ))

        # Scrollbar
        scrollbar = ttk.Scrollbar(tree_frame, orient="vertical", command=tree.yview)
        tree.configure(yscrollcommand=scrollbar.set)

        tree.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")

        # Back button
        back_btn = tk.Button(self.root, text="🔙 Back to Main Menu",
                             font=("Arial", 12), bg="#dc3545", fg="white",
                             command=self.show_main_menu)
        back_btn.pack(pady=20)

    def run(self):
        """Start the application"""
        self.root.mainloop()
        self.conn.close()


if __name__ == "__main__":
    app = MovieTicketBookingSystem()
    app.run()
