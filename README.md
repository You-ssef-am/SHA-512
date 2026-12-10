# 🔐 SHA-256 Tool

**A from-scratch implementation of the SHA-256 hash function in pure Python, with an interactive CLI to hash text and files.**

No `hashlib`, no third-party packages. Just the algorithm from [FIPS 180-4](https://csrc.nist.gov/pubs/fips/180-4/upd1/final), written to be readable.

---

## ✨ Features

- **Pure Python SHA-256**: message padding, message schedule, 64 rounds, all implemented by hand
- **Hash text**: type a string, get its digest
- **Hash files**: streamed in 64 KB chunks, so large files don't need to fit in memory
- **Zero dependencies**: standard library only (`sys`, `struct`, `pathlib`)
- **Installable command**: run it as `mon-sha256` from anywhere

## 🚀 Installation

```bash
git clone https://github.com/You-ssef-am/SHA-512.git
cd SHA-512
```

Requires **Python 3.8+**.

Don't want to install? Just run the script directly:

```bash
python sha256_tool.py
```

## ▶️ Usage

```bash
mon-sha256
```

```
--- SHA-256 Hasher ---
1. Hash Text
2. Hash File
Choose an option (1 or 2): 1
Enter text to hash: abc
SHA-256: ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad
```

Hashing a file (quotes around the path are fine, handy for drag and drop):

```
Choose an option (1 or 2): 2
Enter the path to the file: "C:\Users\me\Downloads\archive.zip"
SHA-256: <64-character hex digest>
```

## 🧠 How it works

1. **Padding**: append `0x80`, then zeros, then the original length as a 64-bit big-endian integer, so the total is a multiple of 64 bytes.
2. **Message schedule**: each 64-byte block is split into sixteen 32-bit words and expanded to 64 words using the σ0 / σ1 functions.
3. **Compression**: 64 rounds mix the working variables `a…h` using `Ch`, `Maj`, `Σ0`, `Σ1` and the round constants `K`.
4. **Output**: the eight 32-bit state words are concatenated into a 256-bit (64 hex characters) digest.

For files, `hash_file_streaming()` feeds each 64-byte block into the compression function as it's read, then pads and processes the final block(s) at the end.

## ✅ Verifying the output

Compare against Python's built-in implementation:

```bash
python -c "import hashlib; print(hashlib.sha256(b'abc').hexdigest())"
```

Known test vectors:

| Input | SHA-256 |
|---|---|
| `""` (empty) | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` |
| `abc` | `ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad` |

## 📁 Project structure

```
.
├── sha256_tool.py    # algorithm + CLI
├── pyproject.toml    # packaging, defines the `mon-sha256` command
└── README.md
```

## ⚠️ Limitations

- **Educational project.** For anything security-critical, use `hashlib` or a vetted library.
- Much slower than `hashlib` (pure Python vs. optimized C). Hashing multi-GB files will take a while.
- Not hardened against side-channel attacks (not constant-time).
- Interactive only for now: no command-line arguments.

## 🗺️ Roadmap

- [ ] Command-line arguments (`mon-sha256 --file path`, `--text "..."`)
- [ ] Compare a file against an expected hash
- [ ] Unit tests against `hashlib`
- [ ] SHA-512 variant

## 📜 License

MIT. See [LICENSE](LICENSE).
