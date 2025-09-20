import Errors.ErrorAlert
import JSHandle.JSFileParse
import WebLoader.WebLoader

h = JSHandle.JSFileParse.JSFile("./hi.js")
hCon = h.JSFileReadFile()

bi = WebLoader.WebLoader.BrowserInstance.JSExecute(hCon, "https://www.geeksforgeeks.org/python/python-get-last-n-characters-of-a-string/")