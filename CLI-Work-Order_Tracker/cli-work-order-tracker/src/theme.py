
from rich.console import Console
from rich.theme import Theme

custom_theme = Theme({
    "bold_green": "bold green",
    "bold_red": "bold red",
    "bold_yellow": "bold yellow",
    "bold_cyan": "bold cyan",
})

console = Console(theme=custom_theme)
print = console.print
