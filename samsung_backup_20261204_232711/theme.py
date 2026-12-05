import time
from rich.text import Text
from rich.live import Live

COLORS = [
    (27, 39, 78),
    (38, 59, 112),
    (52, 51, 79),
    (68, 48, 39),
]

SPEED = 0.085

def smoothstep(x):
    return x * x * (3 - 2 * x)

def gradient(text, phase=0):
    result = Text()
    length = max(len(text), 1)
    total = len(COLORS)

    for i, char in enumerate(text):
        position = ((i / length - phase) % 1) * total
        index = int(position)
        fraction = smoothstep(position - index)

        a = COLORS[index]
        b = COLORS[(index + 1) % total]

        rgb = tuple(
            round(x + (y - x) * fraction)
            for x, y in zip(a, b)
        )

        result.append(
            char,
            style="bold #{:02X}{:02X}{:02X}".format(*rgb)
        )

    return result

def animate_text(console, text, duration=None):
    start = time.monotonic()

    try:
        with Live(console=console, refresh_per_second=30) as live:
            while duration is None or time.monotonic() - start < duration:
                elapsed = time.monotonic() - start
                live.update(gradient(text, elapsed * SPEED))
                time.sleep(1 / 30)
    except KeyboardInterrupt:
        pass

def animated_print(console, text, duration=1.5):
    animate_text(console, text, duration)

def animated_markup(console, markup, duration=1.5):
    from rich.markup import render

    segments = list(console.render_str(markup))
    start = time.monotonic()

    try:
        with Live(console=console, refresh_per_second=30) as live:
            while time.monotonic() - start < duration:
                phase = (time.monotonic() - start) * SPEED
                output = Text()

                for segment in segments:
                    style = segment.style
                    if style and str(style.color).lower() == "#00e5ff":
                        colored = gradient(segment.text, phase)
                        output.append_text(colored)
                    else:
                        output.append(segment.text, style=style)

                live.update(output)
                time.sleep(1 / 30)
    except KeyboardInterrupt:
        pass
