# PDF Merger Desktop Application

A simple, elegant desktop application for merging multiple PDF files into a single document. Built with Python and tkinter, featuring an intuitive drag-and-drop interface.

![PDF Merger App](screenshots/main_window.png)

## Features

- 🎯 **Drag & Drop Support** - Simply drag PDF files into the application
- 📁 **File Browser** - Alternative method to select files via file dialog
- 🔄 **Reusable Files** - Add the same PDF multiple times if needed
- ✏️ **Easy Management** - Remove individual files or clear all at once
- 🎨 **Clean Interface** - Modern, user-friendly design with visual feedback
- 💾 **Custom Save Location** - Choose where to save and name your merged PDF
- ⚠️ **File Validation** - Automatic detection and warning for non-PDF files
- 🖼️ **Visual Icons** - PDF icons displayed next to each filename

## Screenshots

### Main Interface
![Main Interface](screenshots/main_window.png)

### File Selection
![File Selection](screenshots/file_selected.png)

### Save Dialog
![Save Dialog](screenshots/save_dialog.png)

## Installation

### Prerequisites

- Python 3.7 or higher
- pip (Python package installer)

### Required Packages

Install the required dependencies using pip:

```bash
pip install PyPDF2 tkinterdnd2 Pillow
```

Or use the provided requirements file:

```bash
pip install -r requirements.txt
```

### Project Structure

```
pdf-merger/
├── pdf_merger.py          # Main application file
├── pdf_icon.png           # PDF icon image (32x32 recommended)
├── README.md              # This file
├── requirements.txt       # Python dependencies
└── screenshots/           # Screenshots for documentation
    ├── main_window.png
    ├── drag_drop.png
    ├── file_selected.png
    └── save_dialog.png
```

## Usage

### Running the Application

1. Navigate to the project directory:
   ```bash
   cd pdf-merger
   ```

2. Run the application:
   ```bash
   python pdf_merger.py
   ```

### How to Merge PDFs

1. **Add PDF Files** using either method:
   - **Drag & Drop**: Drag PDF files directly into the gray drop zone
   - **File Browser**: Click the "Add PDFs" button and select files

2. **Manage Your Files**:
   - Click on any file to select it (highlighted in blue)
   - Use "Remove Selected" to delete a specific file
   - Use "Clear All" to remove all files at once

3. **Merge**:
   - Click the green "Merge!" button
   - Choose where to save your merged PDF
   - Give it a custom name
   - Done! Your merged PDF is ready

### Tips

- **Order Matters**: Files are merged in the order they appear in the list
- **Duplicates Allowed**: You can add the same PDF multiple times
- **Minimum Files**: You need at least 2 PDF files to merge
- **File Validation**: The app will warn you if you try to add non-PDF files

## Features in Detail

### Drag & Drop Interface
The application supports native drag-and-drop functionality. Simply select one or more PDF files from your file explorer and drop them into the application window.

### File Validation
When you drag files into the application, it automatically checks if they are PDF files. If you accidentally drop non-PDF files, the application will:
- Skip the invalid files
- Show a warning message listing which files were not added
- Still add any valid PDF files from your selection

### Visual Feedback
- **Selected Files**: Highlighted in blue when clicked
- **PDF Icons**: Each file displays with a recognizable PDF icon
- **Scrollable List**: Handle many files with ease using the built-in scrollbar

### Merge Process
The merging process uses the robust PyPDF2 library to combine your PDFs while maintaining:
- Original page quality
- Document metadata
- Page order

## Requirements File

Create a `requirements.txt` file with the following content:

```
PyPDF2==3.0.1
tkinterdnd2==0.3.0
Pillow==10.1.0
```

## Troubleshooting

### "pdf_icon.png not found" Warning
If you see this warning, make sure the `pdf_icon.png` file is in the same directory as `pdf_merger.py`. The application will still work but won't display PDF icons next to filenames.

### Drag & Drop Not Working
- **Windows**: Make sure you're running the application with appropriate permissions
- **Linux**: You may need to install additional tkinter dependencies:
  ```bash
  sudo apt-get install python3-tk
  ```
- **macOS**: Ensure you're using the system Python or have tkinter properly installed

### PDFs Not Merging
- Ensure all PDF files are valid and not corrupted
- Check that you have write permissions for the output location
- Make sure the PDF files are not password-protected

## Technical Details

### Built With
- **Python 3.x** - Core programming language
- **tkinter** - GUI framework
- **tkinterdnd2** - Drag and drop functionality
- **PyPDF2** - PDF manipulation library
- **Pillow (PIL)** - Image processing for icons

### Key Components
- **TkinterDnD.Tk()** - Enhanced tkinter root with drag-and-drop support
- **Canvas with Scrollbar** - Scrollable file list for handling many PDFs
- **PdfMerger** - Core merging functionality from PyPDF2
- **PhotoImage** - Icon display using PIL/Pillow

## Future Enhancements

Potential features for future versions:

- [ ] Reorder files via drag-and-drop within the list
- [ ] PDF preview functionality
- [ ] Page range selection (merge specific pages)
- [ ] Batch processing multiple merge operations
- [ ] Password-protected PDF support
- [ ] Dark mode theme
- [ ] Multi-language support
- [ ] PDF compression options


## Author

Created by Daniel Kazakov, Observability Engineer in Partner.

## Acknowledgments

- PDF icon design inspired by standard Adobe PDF iconography
- Built with love for simplicity and user experience

---

**Version:** 1.0.0  
**Last Updated:** January 2026

For questions, issues, or suggestions, please open an issue on the project repository.