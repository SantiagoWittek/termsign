RESET = "\033[0m"

def colorize(text: str, color_code: int, sep: bool) -> str:
    if not sep:
        return f"\033[{color_code}m{text}{RESET}"
    
    word = ""
    for char in text:
        word += "   " if char == " " else f"\033[{color_code}m{char}{RESET} "
        
    return word.rstrip()


def black(text: str, sep=False) -> str:
    return colorize(text, 30, sep)


def red(text: str, sep=False) -> str:
    return colorize(text, 31, sep)


def green(text: str, sep=False) -> str:
    return colorize(text, 32, sep)


def yellow(text: str, sep=False) -> str:
    return colorize(text, 33, sep)


def blue(text: str, sep=False) -> str:
    return colorize(text, 34, sep)


def purple(text: str, sep=False) -> str:
    return colorize(text, 35, sep)


def cyan(text: str, sep=False) -> str:
    return colorize(text, 36, sep)


def white(text: str, sep=False) -> str:
    return colorize(text, 37, sep) 


def rainbow(text: str, sep=False) -> str:
    colors = list(range(30, 38))
    word = ""
    index = 0
    
    for char in text:
        
        if char == " ":
            word += f"{char} " if sep else char
            continue
        
        color = colors[index]
        colored_char = colorize(char, color, False)
        word += f"{colored_char} " if sep else colored_char
        
        index = (index + 1) % len(colors)

    return word