"""Minimal reader for WoW SavedVariables files (copied from OnBoard's tools/readlog.py)."""
import re


class LuaParser:
    """Just enough Lua to read WoW SavedVariables: tables, strings, numbers, booleans, nil."""

    token = re.compile(r'\s*(?:--[^\n]*\n\s*)*')

    def __init__(self, text):
        self.text, self.pos = text, 0

    def skip(self):
        self.pos = self.token.match(self.text, self.pos).end()

    def peek(self):
        self.skip()
        return self.text[self.pos:self.pos + 1]

    def expect(self, char):
        self.skip()
        if self.text[self.pos:self.pos + 1] != char:
            raise ValueError("expected %r at %d" % (char, self.pos))
        self.pos += 1

    def value(self):
        self.skip()
        char = self.text[self.pos:self.pos + 1]
        if char == "{":
            return self.table()
        if char == '"':
            return self.string()
        match = re.compile(r'-?(?:0x[0-9a-fA-F]+|\d+\.?\d*(?:[eE][-+]?\d+)?|\.\d+)').match(self.text, self.pos)
        if match:
            self.pos = match.end()
            raw = match.group(0)
            if "x" in raw:
                return int(raw, 16)
            number = float(raw)
            return int(number) if number.is_integer() and "." not in raw and "e" not in raw.lower() else number
        for word, result in (("true", True), ("false", False), ("nil", None)):
            if self.text.startswith(word, self.pos):
                self.pos += len(word)
                return result
        raise ValueError("unexpected %r at %d" % (self.text[self.pos:self.pos + 20], self.pos))

    def string(self):
        self.pos += 1
        out = []
        escapes = {"n": "\n", "t": "\t", "r": "\r", '"': '"', "\\": "\\", "'": "'", "\n": "\n", "a": "\a", "b": "\b", "f": "\f", "v": "\v"}
        while True:
            char = self.text[self.pos]
            if char == '"':
                self.pos += 1
                return "".join(out)
            if char == "\\":
                nxt = self.text[self.pos + 1]
                if nxt.isdigit():
                    digits = re.compile(r"\d{1,3}").match(self.text, self.pos + 1).group(0)
                    out.append(chr(int(digits)))
                    self.pos += 1 + len(digits)
                    continue
                out.append(escapes.get(nxt, nxt))
                self.pos += 2
                continue
            out.append(char)
            self.pos += 1

    def table(self):
        self.expect("{")
        result, index = {}, 1
        while self.peek() != "}":
            if self.peek() == "[":
                self.pos += 1
                key = self.value()
                self.expect("]")
                self.expect("=")
                result[key] = self.value()
            else:
                match = re.compile(r"([A-Za-z_]\w*)\s*=").match(self.text, self.pos)
                if match:
                    self.pos = match.end()
                    result[match.group(1)] = self.value()
                else:
                    result[index] = self.value()
                    index += 1
            if self.peek() in (",", ";"):
                self.pos += 1
        self.expect("}")
        return result


def parse_saved_variables(text):
    """Returns {global name: value} for a SavedVariables file."""
    parser, out = LuaParser(text), {}
    while True:
        parser.skip()
        if parser.pos >= len(text):
            return out
        match = re.compile(r"([A-Za-z_]\w*)\s*=").match(text, parser.pos)
        if not match:
            raise ValueError("expected global assignment at %d" % parser.pos)
        parser.pos = match.end()
        out[match.group(1)] = parser.value()


def as_list(table):
    if isinstance(table, list):
        return table
    if not isinstance(table, dict):
        return []
    return [table[k] for k in sorted(k for k in table if isinstance(k, int))]
