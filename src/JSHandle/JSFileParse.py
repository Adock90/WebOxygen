import Errors.ErrorAlert
import Errors.ErrorCodes

class JSFile:
    def __init__(self, file):
        self.filename = file
        self.contents = None
        
    def JSFileReadFile(self):
        if self.filename[-3:] != ".js":
            Errors.ErrorAlert.ErrorAlert.ErrorOutputConsole(Errors.ErrorCodes.FILE_EXT_ERROR, "FILE_EXT_ERROR")
            return
        else:
            try:
                with open(self.filename, "r") as ReadJSF:
                    self.contents = ReadJSF.read()
                    ReadJSF.close()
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
        
        if len(self.contents) == 0:
            Errors.ErrorAlert.ErrorAlert.ErrorOutputConsole(Errors.ErrorCodes.SYNTAX_ERROR, "SYNTAX_ERROR")
            return
        else:
            Errors.ErrorAlert.ErrorAlert.SuccessOutputConsole("Successfully Loaded JS")
            return self.contents
