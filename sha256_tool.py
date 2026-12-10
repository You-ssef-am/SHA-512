import sys
import struct
from pathlib import Path


def rotate_right(x: int, n: int) -> int:
    return ((x >> n) | (x << (32 - n))) & 0xFFFFFFFF


def sha256(data: bytearray) -> str:
    h = [
        0x6A09E667,
        0xBB67AE85,
        0x3C6EF372,
        0xA54FF53A,
        0x510E527F,
        0x9B05688C,
        0x1F83D9AB,
        0x5BE0CD19,
    ]

    K = [
        0x428A2F98, 0x71374491, 0xB5C0FBCF, 0xE9B5DBA5, 0x3956C25B, 0x59F111F1, 0x923F82A4, 0xAB1C5ED5,
        0xD807AA98, 0x12835B01, 0x243185BE, 0x550C7DC3, 0x72BE5D74, 0x80DEB1FE, 0x9BDC06A7, 0xC19BF174,
        0xE49B69C1, 0xEFBE4786, 0x0FC19DC6, 0x240CA1CC, 0x2DE92C6F, 0x4A7484AA, 0x5CB0A9DC, 0x76F988DA,
        0x983E5152, 0xA831C66C, 0xB00327C8, 0xBF597FC7, 0xC6E00BF3, 0xD5A79147, 0x06CA6351, 0x14292967,
        0x27B70A85, 0x2E1B2138, 0x4D2C6DFC, 0x53380D13, 0x650A7354, 0x766A0ABB, 0x81C2C92E, 0x92722C85,
        0xA2BFE8A1, 0xA81A664B, 0xC24B8B70, 0xC76C51A3, 0xD192E819, 0xD6990624, 0xF40E3585, 0x106AA070,
        0x19A4C116, 0x1E376C08, 0x2748774C, 0x34B0BCB5, 0x391C0CB3, 0x4ED8AA4A, 0x5B9CCA4F, 0x682E6FF3,
        0x748F82EE, 0x78A5636F, 0x84C87814, 0x8CC70208, 0x90BEFFFA, 0xA4506CEB, 0xBEF9A3F7, 0xC67178F2,
    ]

    orig_len_bits = len(data) * 8
    data.append(0x80)
    while (len(data) % 64) != 56:
        data.append(0x00)

    data.extend(struct.pack(">Q", orig_len_bits))

    for i in range(0, len(data), 64):
        chunk = data[i : i + 64]
        w = [0] * 64

        for j in range(16):
            w[j] = struct.unpack(">I", chunk[j * 4 : (j + 1) * 4])[0]

        for j in range(16, 64):
            s0 = (
                rotate_right(w[j - 15], 7)
                ^ rotate_right(w[j - 15], 18)
                ^ (w[j - 15] >> 3)
            )
            s1 = (
                rotate_right(w[j - 2], 17)
                ^ rotate_right(w[j - 2], 19)
                ^ (w[j - 2] >> 10)
            )
            w[j] = (w[j - 16] + s0 + w[j - 7] + s1) & 0xFFFFFFFF

        a, b, c, d, e, f, g, h_var = h

        for j in range(64):
            S1 = (
                rotate_right(e, 6)
                ^ rotate_right(e, 11)
                ^ rotate_right(e, 25)
            )
            ch = (e & f) ^ ((~e) & g)
            temp1 = (h_var + S1 + ch + K[j] + w[j]) & 0xFFFFFFFF
            S0 = (
                rotate_right(a, 2)
                ^ rotate_right(a, 13)
                ^ rotate_right(a, 22)
            )
            maj = (a & b) ^ (a & c) ^ (b & c)
            temp2 = (S0 + maj) & 0xFFFFFFFF

            h_var = g
            g = f
            f = e
            e = (d + temp1) & 0xFFFFFFFF
            d = c
            c = b
            b = a
            a = (temp1 + temp2) & 0xFFFFFFFF

        for j, val in enumerate([a, b, c, d, e, f, g, h_var]):
            h[j] = (h[j] + val) & 0xFFFFFFFF

    return "".join(f"{x:08x}" for x in h)


def hash_file_streaming(file_path: Path) -> str:
    h = [
        0x6A09E667,
        0xBB67AE85,
        0x3C6EF372,
        0xA54FF53A,
        0x510E527F,
        0x9B05688C,
        0x1F83D9AB,
        0x5BE0CD19,
    ]
    K = [
        0x428A2F98, 0x71374491, 0xB5C0FBCF, 0xE9B5DBA5, 0x3956C25B, 0x59F111F1, 0x923F82A4, 0xAB1C5ED5,
        0xD807AA98, 0x12835B01, 0x243185BE, 0x550C7DC3, 0x72BE5D74, 0x80DEB1FE, 0x9BDC06A7, 0xC19BF174,
        0xE49B69C1, 0xEFBE4786, 0x0FC19DC6, 0x240CA1CC, 0x2DE92C6F, 0x4A7484AA, 0x5CB0A9DC, 0x76F988DA,
        0x983E5152, 0xA831C66C, 0xB00327C8, 0xBF597FC7, 0xC6E00BF3, 0xD5A79147, 0x06CA6351, 0x14292967,
        0x27B70A85, 0x2E1B2138, 0x4D2C6DFC, 0x53380D13, 0x650A7354, 0x766A0ABB, 0x81C2C92E, 0x92722C85,
        0xA2BFE8A1, 0xA81A664B, 0xC24B8B70, 0xC76C51A3, 0xD192E819, 0xD6990624, 0xF40E3585, 0x106AA070,
        0x19A4C116, 0x1E376C08, 0x2748774C, 0x34B0BCB5, 0x391C0CB3, 0x4ED8AA4A, 0x5B9CCA4F, 0x682E6FF3,
        0x748F82EE, 0x78A5636F, 0x84C87814, 0x8CC70208, 0x90BEFFFA, 0xA4506CEB, 0xBEF9A3F7, 0xC67178F2,
    ]

    total_bits = 0
    buffer = bytearray()

    def process_block(block_bytes: bytearray) -> None:
        w = [0] * 64
        for j in range(16):
            w[j] = struct.unpack(">I", block_bytes[j * 4 : (j + 1) * 4])[0]
        for j in range(16, 64):
            s0 = (
                rotate_right(w[j - 15], 7)
                ^ rotate_right(w[j - 15], 18)
                ^ (w[j - 15] >> 3)
            )
            s1 = (
                rotate_right(w[j - 2], 17)
                ^ rotate_right(w[j - 2], 19)
                ^ (w[j - 2] >> 10)
            )
            w[j] = (w[j - 16] + s0 + w[j - 7] + s1) & 0xFFFFFFFF

        a, b, c, d, e, f, g, h_var = h
        for j in range(64):
            S1 = (
                rotate_right(e, 6)
                ^ rotate_right(e, 11)
                ^ rotate_right(e, 25)
            )
            ch = (e & f) ^ ((~e) & g)
            temp1 = (h_var + S1 + ch + K[j] + w[j]) & 0xFFFFFFFF
            S0 = (
                rotate_right(a, 2)
                ^ rotate_right(a, 13)
                ^ rotate_right(a, 22)
            )
            maj = (a & b) ^ (a & c) ^ (b & c)
            temp2 = (S0 + maj) & 0xFFFFFFFF

            h_var = g
            g = f
            f = e
            e = (d + temp1) & 0xFFFFFFFF
            d = c
            c = b
            b = a
            a = (temp1 + temp2) & 0xFFFFFFFF

        for j, val in enumerate([a, b, c, d, e, f, g, h_var]):
            h[j] = (h[j] + val) & 0xFFFFFFFF

    chunk_size = 64 * 1024
    with open(file_path, "rb") as f:
        while True:
            chunk = f.read(chunk_size)
            if not chunk:
                break
            total_bits += len(chunk) * 8
            buffer.extend(chunk)

            while len(buffer) >= 64:
                block = buffer[:64]
                process_block(block)
                del buffer[:64]

    buffer.append(0x80)
    while (len(buffer) % 64) != 56:
        buffer.append(0x00)

    buffer.extend(struct.pack(">Q", total_bits))

    while len(buffer) > 0:
        block = buffer[:64]
        process_block(block)
        del buffer[:64]

    return "".join(f"{x:08x}" for x in h)


def main() -> None:
    print("--- SHA-256 Hasher ---")
    print("1. Hash Text")
    print("2. Hash File")
    choice = input("Choose an option (1 or 2): ").strip()

    if choice == "1":
        text_input = input("Enter text to hash: ")
        data = bytearray(text_input.encode("utf-8"))
        result = sha256(data)
        print(f"SHA-256: {result}")
    elif choice == "2":
        file_path_str = input("Enter the path to the file: ").strip().strip('"').strip("'")
        file_path = Path(file_path_str)
        if not file_path.is_file():
            print("Error: File not found.")
            sys.exit(1)
        result = hash_file_streaming(file_path)
        print(f"SHA-256: {result}")
    else:
        print("Invalid choice.")
        sys.exit(1)


if __name__ == "__main__":
    main()