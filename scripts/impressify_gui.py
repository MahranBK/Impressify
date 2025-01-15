from tkinter import Tk, Canvas, Button, Entry, filedialog, Label, colorchooser, OptionMenu, StringVar
from PIL import Image, ImageTk
import subprocess
import os

class ImpressifyApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Impressify")

        # Undo and Redo stacks for image history
        self.undo_stack = []
        self.redo_stack = []

        # Maximize window but leave window controls visible
        self.root.state('zoomed')

        # Get screen height for canvas size
        screen_height = self.root.winfo_screenheight()
        self.root.geometry(f"{self.root.winfo_screenwidth()}x{screen_height}")

        # Canvas to display the image
        self.canvas = Canvas(root, width=1050, height=screen_height - 100, bg="gray")
        self.canvas.grid(row=0, column=0, columnspan=4, rowspan=10, sticky="nsew")

        # Buttons for Load and Save Image on the same row
        self.load_button = Button(root, text="Load Image", command=self.load_image, bg="#155E95", fg="white", width=15)
        self.load_button.grid(row=1, column=5, padx=5, pady=5, sticky="nsew")

        self.save_button = Button(root, text="Save Image", command=self.save_image, bg="#155E95", fg="white", width=15)
        self.save_button.grid(row=1, column=6, padx=5, pady=5, sticky="nsew")

        # Undo and Redo buttons below Load and Save
        self.undo_button = Button(root, text="Undo", command=self.undo_action, bg="#6A80B9", fg="white", width=15)
        self.undo_button.grid(row=2, column=5, padx=5, pady=5, sticky="nsew")

        self.redo_button = Button(root, text="Redo", command=self.redo_action, bg="#6A80B9", fg="white", width=15)
        self.redo_button.grid(row=2, column=6, padx=5, pady=5, sticky="nsew")

        # Input fields for text, size, and color
        self.text_label = Label(root, text="Text:", font=("Arial", 12), bg="#f0f0f0")
        self.text_label.grid(row=3, column=5, padx=10, pady=5, sticky="w")
        self.text_entry = Entry(root, width=20)
        self.text_entry.grid(row=3, column=6, padx=5, pady=5)

        self.size_label = Label(root, text="Text Size:", font=("Arial", 12), bg="#f0f0f0")
        self.size_label.grid(row=4, column=5, padx=10, pady=5, sticky="w")
        self.size_entry = Entry(root, width=10)
        self.size_entry.grid(row=4, column=6, padx=5, pady=5)

        self.color_label = Label(root, text="Text Color:", font=("Arial", 12), bg="#f0f0f0")
        self.color_label.grid(row=5, column=5, padx=10, pady=5, sticky="w")
        self.color_button = Button(root, text="Pick Color", command=self.pick_color, bg="#4CAF50", fg="white", height=1, width=15)
        self.color_button.grid(row=5, column=6, padx=5, pady=5)

        # Default color
        self.text_color = "white"

        # Add Text button
        self.add_text_button = Button(root, text="Add Text", command=self.enable_text_placement, bg="#4CAF50", fg="white", height=1, width=15)
        self.add_text_button.grid(row=6, column=5, columnspan=2, padx=10, pady=10, sticky="nsew")

        # Filter selection
        self.filter_label = Label(root, text="Select Filter:", font=("Arial", 12), bg="#f0f0f0")
        self.filter_label.grid(row=7, column=5, padx=10, pady=5, sticky="w")
        self.filter_var = StringVar(root)
        self.filter_var.set("None")  # Default value
        self.filter_menu = OptionMenu(root, self.filter_var, "None", "Darken", "Brighten", "Box Blur", "Emboss", "Sharpen", "Smooth")
        self.filter_menu.grid(row=7, column=6, padx=10, pady=5)

        self.apply_filter_button = Button(root, text="Apply Filter", command=self.apply_selected_filter, bg="#AAB99A", fg="white", height=1, width=15)
        self.apply_filter_button.grid(row=8, column=5, columnspan=2, pady=10)

        # Enhance, Rotate, and Scale buttons in the same row
        self.enhance_button = Button(root, text="Enhance Resolution", command=self.enhance_resolution, bg="#344CB7", fg="white", height=2, width=10)
        self.enhance_button.grid(row=9, column=5, padx=5, pady=10, sticky="nsew")

        self.rotate_button = Button(root, text="Rotate", command=self.rotate_image, bg="#344CB7", fg="white", height=2, width=10)
        self.rotate_button.grid(row=9, column=6, padx=10, pady=10, sticky="nsew")

        self.scale_button = Button(root, text="Scale", command=self.scale_image, bg="#344CB7", fg="white", height=2, width=10)
        self.scale_button.grid(row=9, column=7, padx=10, pady=10, sticky="nsew")

        # Placeholder for the image
        self.image = None
        self.tk_image = None
        self.click_position = None

        # Enable text placement flag
        self.text_placement_enabled = False

    def save_image_state(self):
        """Save the current image to the undo stack"""
        if self.image:
            self.undo_stack.append(self.image.copy())  # Save a copy of the current image

    def load_image(self):
        filepath = filedialog.askopenfilename(filetypes=[("Image Files", "*.png;*.jpg;*.jpeg")])
        if filepath:
            self.image = Image.open(filepath)
            self.save_image_state()  # Save the initial state of the image
            self.display_image()

    def display_image(self):
        if self.image:
            self.tk_image = ImageTk.PhotoImage(self.image)
            self.canvas.create_image(0, 0, anchor="nw", image=self.tk_image)

    def darken_image(self):
        from AddFilter import darken_image
        # Save the current image state before darkening
        self.save_image_state()
        self.image = darken_image(self.image)
        self.display_image()

    def brighten_image(self):
        from AddFilter import brighten_image
        # Save the current image state before brightening
        self.save_image_state()
        self.image = brighten_image(self.image)
        self.display_image()

    def apply_filter(self, filter_type):
        from AddFilter import apply_filter
        # Save the current image state before applying the filter
        self.save_image_state()
        self.image = apply_filter(self.image, filter_type)
        self.display_image()

    def apply_selected_filter(self):
        if self.image:
            filter_type = self.filter_var.get()
            # Save the current image state before applying the selected filter
            self.save_image_state()
            
            if filter_type == "Darken":
                self.darken_image()
            elif filter_type == "Brighten":
                self.brighten_image()
            elif filter_type in ["Box Blur", "Emboss", "Sharpen", "Smooth"]:
                self.apply_filter(filter_type)

    def enable_text_placement(self):
        if self.image:
            self.text_placement_enabled = True
            self.canvas.bind("<Button-1>", self.add_text)

    def add_text(self, event):
        if self.text_placement_enabled:
            self.click_position = (event.x, event.y)
            from AddText import add_text
            text_to_add = self.text_entry.get() or "Your Text Here"
            
            try:
                text_size = int(self.size_entry.get()) if self.size_entry.get() else 20
            except ValueError:
                text_size = 20  # Default size if invalid input
            
            # Save the current image state before adding text (for undo/redo functionality)
            self.save_image_state()

            # Add the text to the image
            self.image = add_text(self.image, text_to_add, self.click_position, size=text_size, color=self.text_color)
            self.display_image()

            # Disable text placement after adding text
            self.text_placement_enabled = False

    def pick_color(self):
        color_code = colorchooser.askcolor(title="Choose text color")[1]
        if color_code:
            self.text_color = color_code

    def enhance_resolution(self):
        """Enhance the image resolution and store the state for undo/redo"""
        if self.image:
            # Save the current state before performing the action
            self.save_image_state()

            # Save current image to the LR folder
            lr_folder = "./ai-model/ESRGAN/LR"
            results_folder = "./ai-model/ESRGAN/results"
            if not os.path.exists(lr_folder):
                os.makedirs(lr_folder)
            if not os.path.exists(results_folder):
                os.makedirs(results_folder)

            lr_image_path = os.path.join(lr_folder, "input.png")
            self.image.save(lr_image_path)

            # Run the ESRGAN model with the correct working directory
            subprocess.run(["python", "test.py"], cwd="./ai-model/ESRGAN")

            # Load the enhanced image
            enhanced_image_path = os.path.join(results_folder, "input_rlt.png")
            if os.path.exists(enhanced_image_path):
                self.image = Image.open(enhanced_image_path)
                self.display_image()
            else:
                print("Enhanced image not found in results folder.")

    def rotate_image(self):
        """Rotate the image by -90 degrees"""
        if self.image:
            self.save_image_state()
            self.image = self.image.rotate(-90, expand=True)
            self.display_image()

    def scale_image(self):
        """Scale the image by a factor"""
        if self.image:
            try:
                factor = float(self.size_entry.get()) if self.size_entry.get() else 1.2
                if factor <= 0:
                    raise ValueError("Scale factor must be greater than 0!")
                self.save_image_state()
                self.image = self.image.resize((round(self.image.width * factor), round(self.image.height * factor)))
                self.display_image()
            except ValueError:
                print("Invalid scale factor.")

    def undo_action(self):
        """Undo the last action"""
        if self.undo_stack:
            # Move the current image to the redo stack
            self.redo_stack.append(self.image)
            # Get the last image from the undo stack and display it
            self.image = self.undo_stack.pop()
            self.display_image()

    def redo_action(self):
        """Redo the last undone action"""
        if self.redo_stack:
            # Move the current image to the undo stack
            self.undo_stack.append(self.image)
            # Get the last undone image from the redo stack and display it
            self.image = self.redo_stack.pop()
            self.display_image()

    def save_image(self):
        if self.image:
            filepath = filedialog.asksaveasfilename(defaultextension=".png", filetypes=[("PNG files", "*.png"), ("JPEG files", "*.jpg"), ("All files", "*.*")])
            if filepath:
                self.image.save(filepath)

if __name__ == "__main__":
    root = Tk()
    app = ImpressifyApp(root)
    root.mainloop()
