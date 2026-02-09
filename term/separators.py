import term
from typing import Literal

def div(char: str = "-",
        length: int = 25,
        color: Literal["black", "red", "green", "yellow", "blue", "purple", "cyan", "white", "rainbow"] = "white"
    ) -> str:
    
    match color:
        case "black":      
            return term.black(("\n" + (char + " ") * length + "\n"))

        case "red":
            return term.red(("\n" + (char + " ") * length + "\n"))

        case "green":
            return term.green(("\n" + (char + " ") * length + "\n"))

        case "yellow":
            return term.yellow(("\n" + (char + " ") * length + "\n"))

        case "blue":
            return term.blue(("\n" + (char + " ") * length + "\n"))

        case "purple":
            return term.purple(("\n" + (char + " ") * length + "\n"))

        case "cyan":
            return term.cyan(("\n" + (char + " ") * length + "\n"))

        case "white":
            return term.white(("\n" + (char + " ") * length + "\n"))

        case "rainbow":
            return term.rainbow(("\n" + (char + " ") * length + "\n"))

        case _:
            return "\n" + (char + " ") * length + "\n"