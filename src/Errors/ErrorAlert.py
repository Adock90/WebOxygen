import TermColour.Colour
from tkinter import messagebox
import sys

#sys.path.insert(0, "../TermColour/Colour.py")

class ErrorAlert:
    def ErrorOutputConsole(ErrorCode, AddtionalText=""):
        ColourInit = TermColour.Colour.Colours()
        
        Format = ColourInit.ColourEffect(f"[{ErrorCode}] {AddtionalText}", "red")
        print(Format)
    
    def WarningOutputConsole(ErrorCode, AddtionalText=""):
        ColourInit = TermColour.Colour.Colours()
        
        Format = ColourInit.ColourEffect(f"[{ErrorCode}] {AddtionalText}", "yellow")
        print(Format)
    
    def InformationOutputConsole(AddtionalText=""):
        ColourInit = TermColour.Colour.Colours()
        
        Format = ColourInit.ColourEffect(AddtionalText, "white")
        print(Format)
    
    def SuccessOutputConsole(AddtionalText=""):
        ColourInit = TermColour.Colour.Colours()
        
        Format = ColourInit.ColourEffect(AddtionalText, "green")
        print(Format)
    
    def ErrorOutputWindow(ErrorCode, AddtionalText=""):
        messagebox.showerror("Error", f"[{ErrorCode}] {AddtionalText}")
        
    def WarningOutputWindow(ErrorCode, AddtionalText=""):
        messagebox.showwarning("Warning", f"[{ErrorCode}] {AddtionalText}")
    
    def InformationOutputWindow(AddtionalText=""):
        messagebox.showinfo("Information", f"{AddtionalText}")
    
    def SuccessOutputWindow(AddtionalText=""):
        messagebox.showinfo("Success", f"{AddtionalText}")