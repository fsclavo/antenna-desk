# SPDX-FileCopyrightText: 2026 Fernando Sclavo
# SPDX-License-Identifier: GPL-3.0-or-later
"""Extract rendered text from Qt QPdfWriter PDFs for content assertions."""

from __future__ import annotations

import re
import unicodedata
import zlib
from pathlib import Path

_OBJECT_RE = re.compile(rb"(\d+) 0 obj\r?\n(.*?)\r?\nendobj", re.S)
_FONT_RESOURCE_RE = re.compile(rb"/([A-Za-z0-9]+)\s+(\d+)\s+0\s+R")
_TOKEN_RE = re.compile(
    r"/([A-Za-z0-9]+)\s+[\d.]+\s+Tf"
    r"|<([0-9A-Fa-f]+)>\s*Tj"
    r"|\[(.*?)\]\s*TJ"
    r"|\bET\b",
    re.S,
)


def _stream_body(body: bytes) -> bytes | None:
    if b"stream" not in body:
        return None
    head, tail = body.split(b"stream", 1)
    raw = tail.lstrip(b"\r\n").rsplit(b"endstream", 1)[0].rstrip(b"\r\n")
    if b"/FlateDecode" in head:
        try:
            return zlib.decompress(raw)
        except zlib.error:
            return None
    return raw


def _decode_utf16_hex(value: bytes) -> str:
    try:
        return bytes.fromhex(value.decode("ascii")).decode("utf-16-be", errors="replace")
    except ValueError:
        return ""


def _parse_cmap(body: bytes) -> dict[int, str]:
    content = body.decode("latin1")
    mapping: dict[int, str] = {}
    for block in re.findall(r"beginbfchar(.*?)endbfchar", content, re.S):
        for code_hex, value_hex in re.findall(
            r"<([0-9A-Fa-f]+)>\s*<([0-9A-Fa-f]+)>",
            block,
        ):
            mapping[int(code_hex, 16)] = _decode_utf16_hex(value_hex.encode("ascii"))
    for block in re.findall(r"beginbfrange(.*?)endbfrange", content, re.S):
        for match in re.finditer(
            r"<([0-9A-Fa-f]+)>\s*<([0-9A-Fa-f]+)>\s*\[(.*?)\]",
            block,
            re.S,
        ):
            start_hex, _end_hex, values = match.groups()
            start = int(start_hex, 16)
            for index, value_hex in enumerate(re.findall(r"<([0-9A-Fa-f]+)>", values)):
                mapping[start + index] = _decode_utf16_hex(value_hex.encode("ascii"))
        cleaned = re.sub(
            r"<[0-9A-Fa-f]+>\s*<[0-9A-Fa-f]+>\s*\[.*?\]",
            "",
            block,
            flags=re.S,
        )
        for start_hex, end_hex, value_hex in re.findall(
            r"<([0-9A-Fa-f]+)>\s*<([0-9A-Fa-f]+)>\s*<([0-9A-Fa-f]+)>",
            cleaned,
        ):
            start = int(start_hex, 16)
            end = int(end_hex, 16)
            first = int(value_hex, 16)
            for offset, code in enumerate(range(start, end + 1)):
                point = first + offset
                if 0 <= point <= 0x10FFFF:
                    mapping[code] = chr(point)
    return mapping


def extract_pdf_text(path: Path) -> str:
    """Return normalized rendered text from a QPdfWriter-generated PDF."""

    objects = {
        int(match.group(1)): match.group(2) for match in _OBJECT_RE.finditer(path.read_bytes())
    }
    font_cmaps: dict[int, dict[int, str]] = {}
    for object_id, body in objects.items():
        reference = re.search(rb"/ToUnicode\s+(\d+)\s+0\s+R", body)
        if reference is None:
            continue
        target = objects.get(int(reference.group(1)))
        if target is None:
            continue
        stream = _stream_body(target)
        if stream is not None:
            font_cmaps[object_id] = _parse_cmap(stream)

    resources: dict[str, dict[int, str]] = {}
    for body in objects.values():
        for block in re.findall(rb"/Font\s*<<(.*?)>>", body, re.S):
            for name, font_id in _FONT_RESOURCE_RE.findall(block):
                cmap = font_cmaps.get(int(font_id))
                if cmap:
                    resources[name.decode("ascii")] = cmap

    chunks: list[str] = []
    for object_id in sorted(objects):
        body = objects[object_id]
        stream = _stream_body(body)
        if stream is None or (b"Tj" not in stream and b"TJ" not in stream):
            continue
        content = stream.decode("latin1")
        current: dict[int, str] = {}
        for match in _TOKEN_RE.finditer(content):
            operator_text = match.group(0)
            if operator_text == "ET":
                chunks.append("\n")
                continue
            font_name, hex_code, array = match.groups()
            if font_name is not None:
                current = resources.get(font_name, {})
            elif hex_code is not None:
                chunks.append(current.get(int(hex_code, 16), ""))
            elif array is not None:
                for value_hex in re.findall(r"<([0-9A-Fa-f]+)>", array):
                    chunks.append(current.get(int(value_hex, 16), ""))
    text = unicodedata.normalize("NFKC", "".join(chunks))
    return text.replace("\t", " ")
