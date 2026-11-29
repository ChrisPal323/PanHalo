#!/usr/bin/env python3
"""Minimal KiCad s-expression reader (no dependencies). Read-only use.

parse(text) -> nested lists; atoms are str. Quoted strings are returned as
QStr (a str subclass) so callers can tell "GND" from GND if they care.
"""
import sys


class QStr(str):
    """A quoted string atom."""
    __slots__ = ()


def parse(text):
    """Iterative parser (no recursion: files can be deeply nested)."""
    stack = [[]]
    i = 0
    n = len(text)
    while i < n:
        c = text[i]
        if c == '(':
            new = []
            stack[-1].append(new)
            stack.append(new)
            i += 1
        elif c == ')':
            if len(stack) == 1:
                raise ValueError("unbalanced ) at offset %d" % i)
            stack.pop()
            i += 1
        elif c == '"':
            j = i + 1
            buf = []
            while j < n:
                d = text[j]
                if d == '\\' and j + 1 < n:
                    nx = text[j + 1]
                    buf.append({'n': '\n', 't': '\t', 'r': '\r'}.get(nx, nx))
                    j += 2
                    continue
                if d == '"':
                    break
                buf.append(d)
                j += 1
            stack[-1].append(QStr(''.join(buf)))
            i = j + 1
        elif c in ' \t\r\n':
            i += 1
        else:
            j = i
            while j < n and text[j] not in ' \t\r\n()"':
                j += 1
            stack[-1].append(text[i:j])
            i = j
    if len(stack) != 1:
        raise ValueError("unbalanced ( : depth %d at end" % (len(stack) - 1))
    return stack[0]


def load(path):
    with open(path, 'r', encoding='utf-8', errors='replace') as f:
        return parse(f.read())


def children(node, tag):
    """All direct child lists whose head == tag."""
    return [c for c in node if isinstance(c, list) and c and c[0] == tag]


def child(node, tag):
    for c in node:
        if isinstance(c, list) and c and c[0] == tag:
            return c
    return None


def walk(node):
    """Yield every list node, depth first (iterative)."""
    todo = [node]
    while todo:
        cur = todo.pop()
        if isinstance(cur, list):
            yield cur
            for c in reversed(cur):
                if isinstance(c, list):
                    todo.append(c)


def prop(node, name):
    for c in children(node, 'property'):
        if len(c) > 2 and c[1] == name:
            return c[2]
    return None


if __name__ == '__main__':
    t = load(sys.argv[1])
    print(type(t), len(t), t[0][0] if t and isinstance(t[0], list) else None)
