from textual.app import App, ComposeResult
from textual.widgets import Header, Footer, Button, Static


class MyFirstTUI(App):
    def compose(self) -> ComposeResult:
        yield Header()
        yield Static("Welcome to your first TUI!", id="welcome")
        yield Button("Click Me!", id="btn", variant="primary")
        yield Footer()

    def on_button_pressed(self, event: Button.Pressed) -> None:
        self.query_one("#welcome").update("You clicked the button!")


if __name__ == "__main__":
    MyFirstTUI().run()
