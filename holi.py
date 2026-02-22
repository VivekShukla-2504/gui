import tkinter as tk

root = tk.Tk()
root.geometry("1000x300")
root.title("Holi Greetings")

message = tk.Label(root, text="आप सभी को हमारे पूरे परिवार की तरफ से होली की हार्दिक शुभकामनाएं!🕉🕉🕉🕉🕉🕉💛💚💙🧡🧡🧡",font=("Arial", 18))
message.pack(pady=50)

root.mainloop()