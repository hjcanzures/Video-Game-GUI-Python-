# game_dashboard.py
from tkinter import *
from tkinter import messagebox, ttk
import requests
import webbrowser

def videogame_dashboard():
    window = Tk()
    window.title("GameVerse Dashboard")
    window.geometry("1000x600+250+150")
    window.configure(bg="#1e1e2f")

    header = Frame(window, bg="#4B0082", height=100)
    header.pack(fill="x")
    Label(header, text="GameVerse Dashboard", fg="white", bg="#4B0082",
          font=("Arial Black", 30, "bold")).pack(pady=25)

    content_frame = Frame(window, bg="#1e1e2f")
    content_frame.pack(pady=10, fill="both", expand=True)

    columns = ("Title", "Genre", "Platform")
    game_tree = ttk.Treeview(content_frame, columns=columns, show="headings", height=15)
    game_tree.heading("Title", text="Title")
    game_tree.heading("Genre", text="Genre")
    game_tree.heading("Platform", text="Platform")
    game_tree.column("Title", width=400)
    game_tree.column("Genre", width=150, anchor="center")
    game_tree.column("Platform", width=200, anchor="center")
    game_tree.pack(pady=20, fill="both", expand=True)

    game_details = {}

    def fetch_games():
        try:
            response = requests.get("https://www.freetogame.com/api/games")
            games = response.json()
            game_tree.delete(*game_tree.get_children())
            game_details.clear()
            for idx, game in enumerate(games):
                game_tree.insert("", END, iid=idx, values=(game["title"], game["genre"], game["platform"]))
                game_details[idx] = game
        except Exception as e:
            messagebox.showerror("Error", f"Failed to fetch games: {e}")

    def open_game_url(event=None):
        try:
            selected = game_tree.selection()[0]
            game = game_details[int(selected)]
            url = game.get("game_url")  # FreeToGame API provides this
            if url:
                webbrowser.open(url)
            else:
                messagebox.showwarning("No URL", "No URL available for this game!")
        except IndexError:
            messagebox.showwarning("Select Game", "Please select a game first!")

    btn_frame = Frame(content_frame, bg="#1e1e2f")
    btn_frame.pack(pady=10)

    Button(btn_frame, text="Load Games", width=20, height=2,
           bg="#4B0082", fg="white", font=("Segoe UI", 12, "bold"),
           cursor="hand2", command=fetch_games).grid(row=0, column=0, padx=10)

    Button(btn_frame, text="Open Game Page", width=20, height=2,
           bg="#4B0082", fg="white", font=("Segoe UI", 12, "bold"),
           cursor="hand2", command=open_game_url).grid(row=0, column=1, padx=10)

    Button(btn_frame, text="Logout", width=20, height=2,
           bg="#ff4c4c", fg="white", font=("Segoe UI", 12, "bold"),
           cursor="hand2", command=window.destroy).grid(row=0, column=2, padx=10)

    game_tree.bind("<Double-1>", open_game_url)

    window.mainloop()


if __name__ == "__main__":
    videogame_dashboard()
