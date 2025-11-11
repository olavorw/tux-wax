from textual.app import App
from textual.containers import Horizontal, Vertical
from textual.widgets import RichLog, Input, Static, Tree, TextArea


class TuxWaxTUI(App):
    CSS_PATH = "style.tcss"
    ANSI_COLOR = True
    pass

    def compose(self):
        with Horizontal():
            yield RichLog(id="chat")
            yield TextArea(id="viewer", read_only=True)
        yield Static(id="tool_status")
        yield Input(id="prompt", placeholder="> ")


if __name__ == "__main__":
    app = TuxWaxTUI()
    app.run()
