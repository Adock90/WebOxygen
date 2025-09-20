import webview
from webview import JavascriptException


class BrowserInstance:
    def JSExecute(JavaScript, StartingPoint):
        def JS(window):
            window.run_js(JavaScript)
        
        window = webview.create_window("WebOxygen", StartingPoint)
        webview.start(JS, window)