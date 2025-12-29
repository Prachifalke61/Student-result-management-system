import tkinter as TK
from PIL import Image, ImageTk  # pip install pillow

class Register:
    def __init__(self, root):
        self.root = root
        self.root.title("Registration Window")
        self.root.geometry("1350x700+0+0")

        try:
            # Load the background image
            self.bg = Image.open("images/b2.jpg")
            self.bg = self.bg.resize((1350, 700), Image.ANTIALIAS)  # Resize if needed

            # Convert the image to a Tkinter-compatible format
            self.bg = ImageTk.PhotoImage(self.bg)

            # Create a Label widget with the background image
            bg_label = TK.Label(self.root, image=self.bg)
            bg_label.place(x=0, y=0, relwidth=1, relheight=1)
        except Exception as e:
            print(f"Error loading image: {e}")

# Create the root window
root = TK.Tk()

# Create an instance of the Register class
obj = Register(root)

# Start the Tkinter main loop
root.mainloop()
