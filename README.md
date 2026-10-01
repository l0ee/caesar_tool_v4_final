# Caesar Cipher Tool v4

An educational cryptography and cryptanalysis toolkit built with Python and browser JavaScript. Experiment with Caesar and Vigenère ciphers, inspect letter distributions, and explore how statistical patterns can help analyze classical ciphertext.

This edition expands [v3](https://github.com/l0ee/Caesar-tool) with Vigenère, index of coincidence, frequency charts, session history, and Python file workflows.

## Features

| Area | Capabilities |
| --- | --- |
| Caesar cipher | Encrypt, decrypt, and inspect all 25 non-zero shifts |
| Vigenère cipher | Keyword-based encryption and decryption |
| Cryptanalysis | Simple English-letter scoring, letter frequencies, and index of coincidence (IoC) |
| Python workflows | Interactive menus, text-file input/output, and direct Caesar file commands |
| Session history | Python session logs and browser history with log export |
| Interfaces | Python terminal application and standalone HTML/CSS/JavaScript application |

## Run locally

Requirements: **Python 3**; a modern browser for the web interface. No third-party Python packages are required.

```bash
git clone https://github.com/l0ee/caesar_tool_v4_final.git
cd caesar_tool_v4_final
python3 caesar4v.py
```

Choose an operation from the menu. Use ASCII English letters for cipher and frequency-analysis exercises; enter an alphabetic keyword such as `LEMON` for Vigenère. Press `Q` to exit and save the interactive session log.

### Browser interface

```bash
python3 -m http.server 8000 --bind 127.0.0.1
```

Open [http://localhost:8000/home.html](http://localhost:8000/home.html) and launch the tool. The browser interface performs operations in JavaScript independently of the Python program. Google Fonts supplies the interface font.

### Caesar file commands

Create a text file named `message.txt`, then run:

```bash
python3 caesar4v.py --encrypt message.txt --shift 3 --out encrypted.txt
python3 caesar4v.py --decrypt encrypted.txt --shift 3 --out decrypted.txt
```

The command-line shift defaults to `3`. If `--out` is omitted, the output is named `output_<input filename>`. These direct commands support Caesar; Vigenère file operations are available through the interactive menu.

## Examples

| Cipher | Plaintext | Parameter | Ciphertext |
| --- | --- | --- | --- |
| Caesar | `HELLO WORLD` | Shift `3` | `KHOOR ZRUOG` |
| Vigenère | `ATTACKATDAWN` | Keyword `LEMON` | `LXFOPVEFRNHR` |

For a learning exercise, encrypt an English paragraph with Caesar, inspect its frequency chart, then enumerate shifts. Compare its IoC with the result of Vigenère encryption.

## Learning scope and limitations

- Caesar and repeating-key Vigenère are historical ciphers, not modern data protection.
- English scoring and IoC interpretations are heuristics. Results depend on language and sample size; IoC alone cannot identify a cipher or establish its strength.
- Use ASCII letters `A–Z` and `a–z`: the Python frequency-analysis implementation does not handle every Unicode alphabetic character, and Vigenère assumes a 26-letter alphabet.
- Interactive Python sessions append to `caesar_session_log.txt` in the working directory. Vigenère log entries include the keyword; use demonstration data. Direct file commands do not save this session log.
- SHA-256 digests are informational; they do not authenticate encrypted output.
- The built-in comparison panel is introductory. RSA modulus length is not equivalent to symmetric-key strength, and keyspace alone does not establish security.

## Repository layout

| File | Purpose |
| --- | --- |
| `caesar4v.py` | Cipher functions, terminal analysis, logging, and file commands |
| `home.html` | Browser landing page |
| `index.html` | Browser application and JavaScript cipher/analysis logic |
