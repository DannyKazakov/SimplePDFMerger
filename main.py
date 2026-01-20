import tkinter as tk
from tkinter import filedialog, messagebox
from tkinterdnd2 import DND_FILES, TkinterDnD
from PyPDF2 import PdfMerger
import os
from PIL import Image, ImageTk


class PDFMergerApp:
    def __init__(self, root):
        self.root = root
        self.root.title("PDF Merger")
        self.root.geometry("600x550")
        self.root.resizable(False, False)

        # List to store PDF file paths
        self.pdf_files = []

        # Load PDF icon
        self.load_pdf_icon()

        # Create UI elements
        self.create_widgets()

    def load_pdf_icon(self):
        """Load PDF icon from project folder"""
        try:
            # Load the PDF icon image
            icon_path = "pdf_icon.png"
            image = Image.open(icon_path)

            # Resize to appropriate size
            image = image.resize((32, 32), Image.Resampling.LANCZOS)

            # Convert to PhotoImage
            self.pdf_icon = ImageTk.PhotoImage(image)
        except FileNotFoundError:
            print("Warning: pdf_icon.png not found in project folder.")
            # Create a simple fallback icon
            self.pdf_icon = None

    def create_widgets(self):
        # Title Label
        title_label = tk.Label(
            self.root,
            text="PDF Merger",
            font=("Arial", 20, "bold"),
            bg="#2c3e50",
            fg="white",
            pady=15
        )
        title_label.pack(fill=tk.X)

        # Instructions
        instructions = tk.Label(
            self.root,
            text="Drag and drop PDF files below or click 'Add PDFs' button",
            font=("Arial", 10),
            pady=10
        )
        instructions.pack()

        # Drop zone frame
        self.drop_frame = tk.Frame(
            self.root,
            bg="#ecf0f1",
            relief=tk.SUNKEN,
            borderwidth=2
        )
        self.drop_frame.pack(padx=20, pady=10, fill=tk.BOTH, expand=True)

        # Enable drag and drop
        self.drop_frame.drop_target_register(DND_FILES)
        self.drop_frame.dnd_bind('<<Drop>>', self.drop_files)

        # Frame to hold the canvas with scrollbar
        list_container = tk.Frame(self.drop_frame, bg="#ecf0f1")
        list_container.pack(padx=5, pady=5, fill=tk.BOTH, expand=True)

        # Canvas for custom file display with icons
        self.canvas = tk.Canvas(list_container, bg="#ecf0f1", highlightthickness=0)
        scrollbar = tk.Scrollbar(list_container, orient=tk.VERTICAL, command=self.canvas.yview)
        self.scrollable_frame = tk.Frame(self.canvas, bg="#ecf0f1")

        self.scrollable_frame.bind(
            "<Configure>",
            lambda e: self.canvas.configure(scrollregion=self.canvas.bbox("all"))
        )

        self.canvas.create_window((0, 0), window=self.scrollable_frame, anchor="nw")
        self.canvas.configure(yscrollcommand=scrollbar.set)

        self.canvas.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)

        # List to keep track of file widgets
        self.file_widgets = []
        self.selected_index = None

        # Button frame
        button_frame = tk.Frame(self.root)
        button_frame.pack(pady=10)

        # Add PDFs button
        add_btn = tk.Button(
            button_frame,
            text="Add PDFs",
            command=self.add_files,
            bg="#3498db",
            fg="white",
            font=("Arial", 11, "bold"),
            padx=20,
            pady=8,
            cursor="hand2"
        )
        add_btn.grid(row=0, column=0, padx=5)

        # Remove selected button
        remove_btn = tk.Button(
            button_frame,
            text="Remove Selected",
            command=self.remove_selected,
            bg="#e74c3c",
            fg="white",
            font=("Arial", 11, "bold"),
            padx=20,
            pady=8,
            cursor="hand2"
        )
        remove_btn.grid(row=0, column=1, padx=5)

        # Clear all button
        clear_btn = tk.Button(
            button_frame,
            text="Clear All",
            command=self.clear_all,
            bg="#95a5a6",
            fg="white",
            font=("Arial", 11, "bold"),
            padx=20,
            pady=8,
            cursor="hand2"
        )
        clear_btn.grid(row=0, column=2, padx=5)

        # Merge button
        merge_btn = tk.Button(
            self.root,
            text="Merge!",
            command=self.merge_pdfs,
            bg="#27ae60",
            fg="white",
            font=("Arial", 14, "bold"),
            padx=40,
            pady=12,
            cursor="hand2"
        )
        merge_btn.pack(pady=10)

    def add_file_to_display(self, filepath):
        """Add a file entry with PDF icon to the display"""
        # Create frame for this file entry
        file_frame = tk.Frame(
            self.scrollable_frame,
            bg="#ecf0f1",
            relief=tk.FLAT,
            borderwidth=0,
            cursor="hand2"
        )
        file_frame.pack(fill=tk.X, padx=8, pady=2)

        # Add some padding inside the frame
        inner_frame = tk.Frame(file_frame, bg="#ecf0f1")
        inner_frame.pack(fill=tk.X, padx=10, pady=8)

        # PDF icon (if available)
        if self.pdf_icon:
            icon_label = tk.Label(inner_frame, image=self.pdf_icon, bg="#ecf0f1")
            icon_label.pack(side=tk.LEFT, padx=(0, 10))

        # Filename label
        filename = os.path.basename(filepath)
        name_label = tk.Label(
            inner_frame,
            text=filename,
            font=("Arial", 10),
            bg="#ecf0f1",
            anchor="w"
        )
        name_label.pack(side=tk.LEFT, fill=tk.X, expand=True)

        # Store widget reference
        self.file_widgets.append(file_frame)

        # Bind click event for selection
        index = len(self.file_widgets) - 1
        for widget in [file_frame, inner_frame, name_label]:
            widget.bind("<Button-1>", lambda e, idx=index: self.select_file(idx))

        if self.pdf_icon:
            icon_label.bind("<Button-1>", lambda e, idx=index: self.select_file(idx))

    def select_file(self, index):
        """Select a file entry"""
        # Deselect all
        for widget in self.file_widgets:
            widget.configure(bg="#ecf0f1")
            for child in widget.winfo_children():
                child.configure(bg="#ecf0f1")
                for subchild in child.winfo_children():
                    subchild.configure(bg="#ecf0f1")

        # Select clicked one
        if index < len(self.file_widgets):
            self.file_widgets[index].configure(bg="#3498db")
            for child in self.file_widgets[index].winfo_children():
                child.configure(bg="#3498db")
                for subchild in child.winfo_children():
                    subchild.configure(bg="#3498db")

            self.selected_index = index

    def drop_files(self, event):
        """Handle dropped files"""
        files = self.root.tk.splitlist(event.data)
        valid_files = []
        invalid_files = []

        for file in files:
            # Remove curly braces that might be added by the system
            file = file.strip('{}')
            if file.lower().endswith('.pdf'):
                self.pdf_files.append(file)
                self.add_file_to_display(file)
                valid_files.append(file)
            else:
                invalid_files.append(os.path.basename(file))

        # Show warning if non-PDF files were dropped
        if invalid_files:
            messagebox.showwarning(
                "Invalid Files",
                f"Only PDF files are allowed!\n\n"
                f"The following {len(invalid_files)} file(s) were not added:\n" +
                "\n".join(invalid_files[:5]) +
                (f"\n...and {len(invalid_files) - 5} more" if len(invalid_files) > 5 else "")
            )

    def add_files(self):
        """Add PDF files via file dialog"""
        files = filedialog.askopenfilenames(
            title="Select PDF files",
            filetypes=[("PDF files", "*.pdf")]
        )
        for file in files:
            self.pdf_files.append(file)
            self.add_file_to_display(file)

    def remove_selected(self):
        """Remove selected file from list"""
        if self.selected_index is not None and self.selected_index < len(self.file_widgets):
            # Remove from display
            self.file_widgets[self.selected_index].destroy()
            self.file_widgets.pop(self.selected_index)

            # Remove from file list
            self.pdf_files.pop(self.selected_index)

            # Clear selection
            self.selected_index = None

    def clear_all(self):
        """Clear all files from list"""
        for widget in self.file_widgets:
            widget.destroy()
        self.file_widgets.clear()
        self.pdf_files.clear()
        self.selected_index = None

    def merge_pdfs(self):
        """Merge all PDFs and save"""
        if len(self.pdf_files) < 2:
            messagebox.showwarning(
                "Warning",
                "Please add at least 2 PDF files to merge."
            )
            return

        # Ask user for save location and filename
        output_file = filedialog.asksaveasfilename(
            title="Save merged PDF as",
            defaultextension=".pdf",
            filetypes=[("PDF files", "*.pdf")],
            initialfile="merged_document.pdf"
        )

        if not output_file:
            return  # User cancelled

        try:
            # Create PDF merger object
            merger = PdfMerger()

            # Add all PDFs to merger
            for pdf in self.pdf_files:
                merger.append(pdf)

            # Write merged PDF to output file
            merger.write(output_file)
            merger.close()

            messagebox.showinfo(
                "Success",
                f"PDFs merged successfully!\n\nSaved to:\n{output_file}"
            )

            # Clear the list after successful merge
            self.clear_all()

        except Exception as e:
            messagebox.showerror(
                "Error",
                f"An error occurred while merging PDFs:\n\n{str(e)}"
            )


if __name__ == "__main__":
    root = TkinterDnD.Tk()
    app = PDFMergerApp(root)
    root.mainloop()