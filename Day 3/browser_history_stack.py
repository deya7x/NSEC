"""Browser Back/Forward history and text-editor Undo using stacks.

Run:
    python browser_history_stack.py
"""


class BrowserHistory:
    """Two-stack model: back history and forward history."""

    def __init__(self, homepage: str) -> None:
        self.current_page = homepage
        self.back_stack: list[str] = []
        self.forward_stack: list[str] = []

    def visit(self, url: str) -> None:
        """Visit a new page; a new visit clears forward history."""
        self.back_stack.append(self.current_page)
        self.current_page = url
        self.forward_stack.clear()
        print(f"Visited: {self.current_page}")

    def back(self) -> str:
        if not self.back_stack:
            print("No previous page.")
            return self.current_page
        self.forward_stack.append(self.current_page)
        self.current_page = self.back_stack.pop()
        print(f"Back to: {self.current_page}")
        return self.current_page

    def forward(self) -> str:
        if not self.forward_stack:
            print("No forward page.")
            return self.current_page
        self.back_stack.append(self.current_page)
        self.current_page = self.forward_stack.pop()
        print(f"Forward to: {self.current_page}")
        return self.current_page

    def show_status(self) -> None:
        print(f"Current page : {self.current_page}")
        print(f"Back stack   : {self.back_stack}")
        print(f"Forward stack: {self.forward_stack}")


class UndoTextEditor:
    """Tiny text editor: each change saves the previous text on an undo stack."""

    def __init__(self) -> None:
        self.text = ""
        self.undo_stack: list[str] = []

    def type_text(self, new_text: str) -> None:
        self.undo_stack.append(self.text)
        self.text += new_text
        print(f"Text: {self.text!r}")

    def undo(self) -> str:
        if not self.undo_stack:
            print("Nothing to undo.")
            return self.text
        self.text = self.undo_stack.pop()
        print(f"Undo → {self.text!r}")
        return self.text


def main() -> None:
    print("BROWSER HISTORY DEMO")
    browser = BrowserHistory("college.edu")
    browser.visit("college.edu/timetable")
    browser.visit("college.edu/results")
    browser.back()
    browser.forward()
    browser.show_status()

    print("\nUNDO DEMO")
    editor = UndoTextEditor()
    editor.type_text("Data ")
    editor.type_text("Structures")
    editor.undo()
    editor.type_text("Structure Lab")
    editor.undo()


if __name__ == "__main__":
    main()
