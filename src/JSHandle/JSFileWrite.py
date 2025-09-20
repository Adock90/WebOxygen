import Errors.ErrorAlert
import Errors.ErrorCodes

class JSFile:
    def __init__(self, file):
        self.filename = file
        self.contents = ""
        
    def AppendFile(self, contentsWrite):
        if contentsWrite == None:
            Errors.ErrorAlert.ErrorAlert.WarningOutputConsole(Errors.ErrorCodes.SYNTAX_ERROR, "NULL Code")
        if self.filename[-3:] != ".js":
            Errors.ErrorAlert.ErrorAlert.ErrorOutputConsole(Errors.ErrorCodes.FILE_EXT_ERROR, "FILE_EXT_ERROR")
            return
        else:
            try:
                with open(self.filename, "a") as WriteJSF:
                    WriteJSF.write(contentsWrite)
                    WriteJSF.close()
            except MemoryError:
                Errors.ErrorAlert.ErrorAlert.ErrorOutputConsole(Errors.ErrorCodes.MEMORY_ERROR, "MEMORY_ERROR")
                return
            except OSError:
                Errors.ErrorAlert.ErrorAlert.ErrorOutputConsole(Errors.ErrorCodes.OS_ERROR, "OS_ERROR")
                return
            except FileExistsError:
                Errors.ErrorAlert.ErrorAlert.ErrorOutputConsole(Errors.ErrorCodes.FILE_PERMISSION_ERROR, "FILE_PERMISSION_ERROR")
                return
            except:
                Errors.ErrorAlert.ErrorAlert.ErrorOutputConsole(Errors.ErrorCodes.UNKNOWN_ERROR, "UNKNOWN_ERROR")
                return
    
    def AppendFile(self, contentsWrite):
        if contentsWrite == None:
            Errors.ErrorAlert.ErrorAlert.WarningOutputConsole(Errors.ErrorCodes.SYNTAX_ERROR, "NULL Code")
        if self.filename[-3:] != ".js":
            Errors.ErrorAlert.ErrorAlert.ErrorOutputConsole(Errors.ErrorCodes.FILE_EXT_ERROR, "FILE_EXT_ERROR")
            return
        else:
            try:
                with open(self.filename, "w") as WriteJSF:
                    WriteJSF.write(contentsWrite)
                    WriteJSF.close()
            except MemoryError:
                Errors.ErrorAlert.ErrorAlert.ErrorOutputConsole(Errors.ErrorCodes.MEMORY_ERROR, "MEMORY_ERROR")
                return
            except OSError:
                Errors.ErrorAlert.ErrorAlert.ErrorOutputConsole(Errors.ErrorCodes.OS_ERROR, "OS_ERROR")
                return
            except FileExistsError:
                Errors.ErrorAlert.ErrorAlert.ErrorOutputConsole(Errors.ErrorCodes.FILE_PERMISSION_ERROR, "FILE_PERMISSION_ERROR")
                return
            except:
                Errors.ErrorAlert.ErrorAlert.ErrorOutputConsole(Errors.ErrorCodes.UNKNOWN_ERROR, "UNKNOWN_ERROR")
                return
    