import sys

sys.path.insert(0, "../Errors/ErrorAlert.py")

class Colours:
    def __init__(self):
        self.red = '\033[91m'
        self.green = '\033[92m'
        self.yellow = '\033[93m'
        self.blue = '\033[94m'
        self.magenta = '\033[95m'
        self.cyan = '\033[96m'
        self.white = '\033[97m'
        self.reset = '\033[0m'
    
    def ColourEffect(self, text, colour):
        TextReturnColour = None
        match colour:
            case "red":
                TextReturnColour = f"{self.red}{text}{self.reset}"
            case "green":
                TextReturnColour = f"{self.green}{text}{self.reset}"
            case "blue":
                TextReturnColour = f"{self.blue}{text}{self.reset}"
            case "yellow":
                TextReturnColour = f"{self.yellow}{text}{self.reset}"
            case "magenta":
                TextReturnColour = f"{self.magenta}{text}{self.reset}"
            case _:
                TextReturnColour = f"{self.white}{text}{self.reset}"
        
        return TextReturnColour