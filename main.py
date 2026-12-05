#!/usr/bin/env python3
"""Cerita Pendek Terbaik untuk Animasi AI — v2.

Entry: one Indonesian short story (max 1000 characters) about a grandmother
who keeps the sea in a teapot and her blind grandson who finally meets it.
Writes the story to /output/entry.txt.

The turn that earns the ending: the sea is not restored by painting or wishing,
it is spilled by accident — and the boy meets it with his hands, not his eyes.
"""

import os

STORY = (
    "Nenek Mina menyimpan laut di dalam teko. Tiap pagi ia menuang segelas ombak ke halaman, "
    "supaya Raka\u2014cucunya yang lahir buta\u2014tahu laut itu asin dan berombak. "
    "Raka ingin tahu laut seperti apa. Suatu sore ia menabrak teko itu. "
    "Air meluap ke lantai, ikan-ikan kecil berenang di antara kursi, dan bulan terbit di langit-langit dapur. "
    "Raka berjongkok, meraba air dengan ujung jari. 'Nek... aku mendengarnya.' "
    "Nenek Mina mengambil perahu kertas, meletakkannya di genangan. 'Kalau begitu, berlayarlah.' "
    "Raka mendorong perahu itu pelan. Perahu meluncur melewati meja dan kursi, "
    "dan Raka tertawa\u2014laut akhirnya berlayar di rumahnya."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(STORY + "\n")


if __name__ == "__main__":
    main()
