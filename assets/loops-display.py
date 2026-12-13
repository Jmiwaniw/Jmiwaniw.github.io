"""Standalone example of the text framing used by the Loops display.
Pass an open binary serial stream as the port argument.
"""
def write_caption(port, caption):
    for word in caption.split():
        line = word.encode("utf-8") + b"\n"
        port.write(line)
