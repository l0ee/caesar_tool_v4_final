#!/usr/bin/env python3
# ============================================================
#   CAESAR CIPHER TOOL v4.0  —  FINAL PROJECT
#   Heng Vitou — Cybersecurity Student
#
#   NEW IN v4.0:
#   + Vigenère Cipher (Encrypt / Decrypt)
#   + Index of Coincidence (IoC) Calculator
#   + Letter Frequency Analysis (visual bar chart in terminal)
#   + Session Log (auto-saved to caesar_session_log.txt)
#   + File I/O (encrypt/decrypt from .txt files)
# ============================================================

import hashlib
import datetime
import os
import sys
import math
import argparse
import string

# ── ANSI Colors ──────────────────────────────────────────────
RED    = "\033[91m"
GREEN  = "\033[92m"
YELLOW = "\033[93m"
CYAN   = "\033[96m"
WHITE  = "\033[97m"
BOLD   = "\033[1m"
DIM    = "\033[2m"
RESET  = "\033[0m"
MAGENTA = "\033[95m"

# ── English Reference Frequencies (%) ────────────────────────
EN_FREQ = {
    'a': 8.2,  'b': 1.5,  'c': 2.8,  'd': 4.3,  'e': 12.7,
    'f': 2.2,  'g': 2.0,  'h': 6.1,  'i': 7.0,  'j': 0.2,
    'k': 0.8,  'l': 4.0,  'm': 2.4,  'n': 6.7,  'o': 7.5,
    'p': 1.9,  'q': 0.1,  'r': 6.0,  's': 6.3,  't': 9.1,
    'u': 2.8,  'v': 1.0,  'w': 2.4,  'x': 0.2,  'y': 2.0,
    'z': 0.1,
}

TOP_COMMON = set('etaoinshrdl')

# ── Session Log ───────────────────────────────────────────────
SESSION_LOG = []
LOG_FILE    = "caesar_session_log.txt"

def log(action, detail):
    ts  = datetime.datetime.now().strftime('%H:%M:%S')
    entry = f"[{ts}] {action}: {detail}"
    SESSION_LOG.append(entry)

def save_log():
    if not SESSION_LOG:
        return
    with open(LOG_FILE, 'a', encoding='utf-8') as f:
        f.write(f"\n{'═'*60}\n")
        f.write(f"  Session: {datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
        f.write(f"{'═'*60}\n")
        for entry in SESSION_LOG:
            f.write(entry + "\n")
    print(f"\n  {GREEN}[✔] Session log saved → {LOG_FILE}{RESET}")

# ── Core: Caesar ─────────────────────────────────────────────
def caesar_encrypt(text, shift):
    shift %= 26
    upper = str.maketrans(
        'ABCDEFGHIJKLMNOPQRSTUVWXYZ',
        ('ABCDEFGHIJKLMNOPQRSTUVWXYZ' * 2)[shift:shift + 26]
    )
    lower = str.maketrans(
        'abcdefghijklmnopqrstuvwxyz',
        ('abcdefghijklmnopqrstuvwxyz' * 2)[shift:shift + 26]
    )
    return text.translate(upper).translate(lower)

def caesar_decrypt(text, shift):
    return caesar_encrypt(text, -shift)

# ── Core: Vigenère ────────────────────────────────────────────
def vigenere_encrypt(text, key):
    key    = key.lower()
    result = []
    ki     = 0
    for ch in text:
        if ch.isalpha():
            shift  = ord(key[ki % len(key)]) - ord('a')
            base   = ord('A') if ch.isupper() else ord('a')
            result.append(chr((ord(ch) - base + shift) % 26 + base))
            ki += 1
        else:
            result.append(ch)
    return ''.join(result)

def vigenere_decrypt(text, key):
    key    = key.lower()
    result = []
    ki     = 0
    for ch in text:
        if ch.isalpha():
            shift  = ord(key[ki % len(key)]) - ord('a')
            base   = ord('A') if ch.isupper() else ord('a')
            result.append(chr((ord(ch) - base - shift) % 26 + base))
            ki += 1
        else:
            result.append(ch)
    return ''.join(result)

# ── Core: Frequency Analysis ──────────────────────────────────
def letter_frequencies(text):
    """Returns dict of letter → percentage in text."""
    letters = [c.lower() for c in text if c.isalpha()]
    total   = len(letters)
    if total == 0:
        return {}
    counts = {c: 0 for c in string.ascii_lowercase}
    for c in letters:
        counts[c] += 1
    return {c: round(counts[c] / total * 100, 2) for c in string.ascii_lowercase}

def index_of_coincidence(text):
    """IoC — English ~0.065, Random ~0.038, Vigenère: between."""
    letters = [c.lower() for c in text if c.isalpha()]
    N = len(letters)
    if N < 2:
        return 0.0
    counts = {}
    for c in letters:
        counts[c] = counts.get(c, 0) + 1
    numerator = sum(n * (n - 1) for n in counts.values())
    return numerator / (N * (N - 1))

def score_english(text):
    return sum(1 for c in text.lower() if c in TOP_COMMON)

# ── Helpers ───────────────────────────────────────────────────
def get_sha256(text):
    return hashlib.sha256(text.encode()).hexdigest()

def get_shift(prompt):
    try:
        shift = int(input(prompt))
        if not 1 <= shift <= 25:
            print(f"\n  {RED}[!] Shift must be between 1 and 25.{RESET}")
            return None
        return shift
    except ValueError:
        print(f"\n  {RED}[!] Invalid — enter an integer between 1 and 25.{RESET}")
        return None

def get_keyword(prompt):
    key = input(prompt).strip()
    if not key or not key.isalpha():
        print(f"\n  {RED}[!] Keyword must be letters only, no spaces.{RESET}")
        return None
    return key

def pause():
    input(f"\n  {CYAN}Press ENTER to return to menu...{RESET}")

# ── Banner ────────────────────────────────────────────────────
def banner():
    os.system('cls' if os.name == 'nt' else 'clear')
    print(f"{RED}{BOLD}")
    print(r"  ██████╗ █████╗ ███████╗███████╗ █████╗ ██████╗")
    print(r" ██╔════╝██╔══██╗██╔════╝██╔════╝██╔══██╗██╔══██╗")
    print(r" ██║     ███████║█████╗  ███████╗███████║██████╔╝")
    print(r" ██║     ██╔══██║██╔══╝  ╚════██║██╔══██║██╔══██╗")
    print(r" ╚██████╗██║  ██║███████╗███████║██║  ██║██║  ██║")
    print(r"  ╚═════╝╚═╝  ╚═╝╚══════╝╚══════╝╚═╝  ╚═╝╚═╝  ╚═╝")
    print(RESET)
    print(f"  {CYAN}Caesar Cipher Tool {GREEN}v4.0{RESET}  {DIM}— Final Project Edition{RESET}")
    print(f"  {CYAN}Session : {WHITE}{datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S')}{RESET}")
    print(f"  {CYAN}Author  : {WHITE}Heng Vitou | Cybersecurity Year 3{RESET}")
    print(f"  {WHITE}{'═' * 55}{RESET}")

# ── Print Frequency Bar Chart ─────────────────────────────────
def print_freq_chart(freq_text, title="TEXT"):
    BAR_MAX = 30
    print(f"\n  {YELLOW}{'─'*55}{RESET}")
    print(f"  {CYAN}[ LETTER FREQUENCY CHART — {title} vs ENGLISH ]{RESET}")
    print(f"  {YELLOW}{'─'*55}{RESET}")
    print(f"  {WHITE}{'LTR':<5}{'TEXT%':>7}  {'BAR (text=█  english=░)':}{RESET}")
    print(f"  {DIM}{'─'*55}{RESET}")

    for ch in string.ascii_lowercase:
        t_pct = freq_text.get(ch, 0.0)
        e_pct = EN_FREQ.get(ch, 0.0)
        t_bars = round(t_pct / 15 * BAR_MAX)
        e_bars = round(e_pct / 15 * BAR_MAX)
        t_bar  = f"{GREEN}{'█' * t_bars}{RESET}"
        e_bar  = f"{DIM}{'░' * e_bars}{RESET}"

        # Color-code: high diff = red, low = green
        diff = abs(t_pct - e_pct)
        col  = RED if diff > 5 else YELLOW if diff > 2 else GREEN
        print(f"  {col}{ch.upper()}{RESET}    {WHITE}{t_pct:>5.1f}%{RESET}  {t_bar}{e_bar}")

    print(f"  {YELLOW}{'─'*55}{RESET}")
    print(f"  {DIM}Green bar = your text | Dim bar = typical English{RESET}")

# ── Module 1 & 2: Caesar Encrypt/Decrypt ─────────────────────
def cipher_module(mode):
    banner()
    label = "ENCRYPT MODULE" if mode == "encrypt" else "DECRYPT MODULE"
    print(f"\n  {CYAN}[ {label} — CAESAR CIPHER ]{RESET}\n")

    use_file = input(f"  {WHITE}Load from file? (y/n) : {RESET}").strip().lower() == 'y'
    if use_file:
        path = input(f"  {WHITE}File path (.txt)     : {RESET}").strip()
        try:
            with open(path, 'r', encoding='utf-8') as f:
                message = f.read().strip()
            print(f"  {GREEN}[✔] Loaded {len(message)} characters from {path}{RESET}")
        except Exception as e:
            print(f"\n  {RED}[!] Could not read file: {e}{RESET}")
            pause(); return
    else:
        message = input(f"  {WHITE}Enter text           : {RESET}").strip()

    if not message:
        print(f"\n  {RED}[!] Input cannot be empty.{RESET}")
        pause(); return

    shift = get_shift(f"  {WHITE}Enter shift (1-25)   : {RESET}")
    if shift is None:
        pause(); return

    result = caesar_encrypt(message, shift) if mode == "encrypt" else caesar_decrypt(message, shift)
    sha    = get_sha256(message)
    status = "ENCRYPTED" if mode == "encrypt" else "DECRYPTED"
    log(f"CAESAR {status}", f"shift={shift}, len={len(message)}, hash={sha[:16]}...")

    print(f"\n  {WHITE}{'═'*55}{RESET}")
    print(f"  {GREEN}✔  {status} SUCCESSFULLY{RESET}")
    print(f"  {WHITE}{'═'*55}{RESET}")
    print(f"  {CYAN}SHA-256  : {YELLOW}{sha[:32]}...{RESET}")
    print(f"  {CYAN}Input    : {WHITE}{message[:60]}{'...' if len(message)>60 else ''}{RESET}")
    print(f"  {CYAN}Shift    : {WHITE}{shift}{RESET}")
    print(f"  {CYAN}Result   : {GREEN}{BOLD}{result[:60]}{'...' if len(result)>60 else ''}{RESET}")
    print(f"  {WHITE}{'═'*55}{RESET}")

    save_to_file = input(f"\n  {WHITE}Save result to file? (y/n) : {RESET}").strip().lower()
    if save_to_file == 'y':
        out_path = f"caesar_{status.lower()}_{datetime.datetime.now().strftime('%H%M%S')}.txt"
        with open(out_path, 'w', encoding='utf-8') as f:
            f.write(result)
        print(f"  {GREEN}[✔] Saved to {out_path}{RESET}")
        log("FILE SAVED", out_path)

    pause()

# ── Module 3 & 4: Vigenère Encrypt/Decrypt ───────────────────
def vigenere_module(mode):
    banner()
    label = "VIGENÈRE ENCRYPT" if mode == "encrypt" else "VIGENÈRE DECRYPT"
    print(f"\n  {CYAN}[ {label} MODULE ]{RESET}")
    print(f"  {DIM}Polyalphabetic substitution cipher — keyword-based{RESET}\n")

    use_file = input(f"  {WHITE}Load from file? (y/n) : {RESET}").strip().lower() == 'y'
    if use_file:
        path = input(f"  {WHITE}File path (.txt)     : {RESET}").strip()
        try:
            with open(path, 'r', encoding='utf-8') as f:
                message = f.read().strip()
            print(f"  {GREEN}[✔] Loaded {len(message)} characters from {path}{RESET}")
        except Exception as e:
            print(f"\n  {RED}[!] Could not read file: {e}{RESET}")
            pause(); return
    else:
        message = input(f"  {WHITE}Enter text           : {RESET}").strip()

    if not message:
        print(f"\n  {RED}[!] Input cannot be empty.{RESET}")
        pause(); return

    key = get_keyword(f"  {WHITE}Enter keyword        : {RESET}")
    if key is None:
        pause(); return

    result = vigenere_encrypt(message, key) if mode == "encrypt" else vigenere_decrypt(message, key)
    sha    = get_sha256(message)
    status = "ENCRYPTED" if mode == "encrypt" else "DECRYPTED"
    log(f"VIGENÈRE {status}", f"key={key}, len={len(message)}, hash={sha[:16]}...")

    # Effective key length matters — larger = harder
    key_strength = f"26^{len(key)} = {26**len(key):,}" if len(key) <= 6 else f"26^{len(key)} keys (astronomically large)"

    print(f"\n  {WHITE}{'═'*55}{RESET}")
    print(f"  {GREEN}✔  VIGENÈRE {status} SUCCESSFULLY{RESET}")
    print(f"  {WHITE}{'═'*55}{RESET}")
    print(f"  {CYAN}SHA-256   : {YELLOW}{sha[:32]}...{RESET}")
    print(f"  {CYAN}Input     : {WHITE}{message[:55]}{'...' if len(message)>55 else ''}{RESET}")
    print(f"  {CYAN}Keyword   : {MAGENTA}{key.upper()}{RESET}")
    print(f"  {CYAN}Key Space : {YELLOW}{key_strength}{RESET}")
    print(f"  {CYAN}Result    : {GREEN}{BOLD}{result[:55]}{'...' if len(result)>55 else ''}{RESET}")
    print(f"  {WHITE}{'═'*55}{RESET}")

    save_to_file = input(f"\n  {WHITE}Save result to file? (y/n) : {RESET}").strip().lower()
    if save_to_file == 'y':
        out_path = f"vigenere_{status.lower()}_{datetime.datetime.now().strftime('%H%M%S')}.txt"
        with open(out_path, 'w', encoding='utf-8') as f:
            f.write(result)
        print(f"  {GREEN}[✔] Saved to {out_path}{RESET}")
        log("FILE SAVED", out_path)

    pause()

# ── Module 5: Brute Force ─────────────────────────────────────
def brute_force_module():
    banner()
    print(f"\n  {CYAN}[ BRUTE FORCE ATTACK ]{RESET}")
    print(f"  {DIM}Tries all 25 Caesar shifts + frequency scoring{RESET}\n")

    ciphertext = input(f"  {WHITE}Enter ciphertext : {RESET}").strip()
    if not ciphertext:
        print(f"\n  {RED}[!] Ciphertext cannot be empty.{RESET}")
        pause(); return

    sha = get_sha256(ciphertext)
    log("BRUTE FORCE", f"len={len(ciphertext)}, hash={sha[:16]}...")

    print(f"\n  {WHITE}{'═'*55}{RESET}")
    print(f"  {RED}[ATTACKING]{RESET} {WHITE}{ciphertext[:50]}{RESET}")
    print(f"  {CYAN}SHA-256 : {YELLOW}{sha[:32]}...{RESET}")
    print(f"  {WHITE}{'═'*55}{RESET}")
    print(f"  {YELLOW}{'SHIFT':<8}{'SCORE':<8} PLAINTEXT{RESET}")
    print(f"  {WHITE}{'─'*55}{RESET}")

    results = []
    for shift in range(1, 26):
        result = caesar_decrypt(ciphertext, shift)
        score  = score_english(result)
        results.append((score, shift, result))

    best_score = max(results, key=lambda x: x[0])[0]

    for score, shift, result in sorted(results, key=lambda x: x[1]):
        is_best = score == best_score
        color   = f"{GREEN}{BOLD}" if is_best else WHITE
        marker  = f"  {GREEN}◄ BEST GUESS{RESET}" if is_best else ""
        print(f"  {CYAN}Shift {shift:02d} {color}{score:<8}{result[:35]}{RESET}{marker}")

    print(f"  {WHITE}{'═'*55}{RESET}")

    # Ask if they want frequency chart
    show_freq = input(f"\n  {CYAN}Show frequency analysis chart? (y/n) : {RESET}").strip().lower()
    if show_freq == 'y':
        freq = letter_frequencies(ciphertext)
        print_freq_chart(freq, "CIPHERTEXT")

    pause()

# ── Module 6: Frequency Analysis & IoC ───────────────────────
def freq_ioc_module():
    banner()
    print(f"\n  {CYAN}[ FREQUENCY ANALYSIS & INDEX OF COINCIDENCE ]{RESET}")
    print(f"  {DIM}Analyze any text — determine cipher type via IoC{RESET}\n")

    text = input(f"  {WHITE}Enter text to analyze : {RESET}").strip()
    if not text:
        print(f"\n  {RED}[!] Input cannot be empty.{RESET}")
        pause(); return

    letters = [c for c in text if c.isalpha()]
    if len(letters) < 2:
        print(f"\n  {RED}[!] Need at least 2 letters to analyze.{RESET}")
        pause(); return

    ioc  = index_of_coincidence(text)
    freq = letter_frequencies(text)
    log("FREQ ANALYSIS", f"len={len(letters)} letters, IoC={ioc:.4f}")

    # IoC interpretation
    if ioc >= 0.060:
        ioc_verdict = f"{GREEN}≈ English plaintext or Caesar cipher{RESET}"
        ioc_color   = GREEN
    elif ioc >= 0.045:
        ioc_verdict = f"{YELLOW}≈ Vigenère or short-key polyalphabetic cipher{RESET}"
        ioc_color   = YELLOW
    else:
        ioc_verdict = f"{RED}≈ Random / very long key / strong cipher{RESET}"
        ioc_color   = RED

    print(f"\n  {WHITE}{'═'*55}{RESET}")
    print(f"  {CYAN}[ INDEX OF COINCIDENCE ]{RESET}")
    print(f"  {WHITE}{'─'*55}{RESET}")
    print(f"  {CYAN}IoC Value    : {ioc_color}{BOLD}{ioc:.6f}{RESET}")
    print(f"  {CYAN}Verdict      : {ioc_verdict}")
    print(f"\n  {DIM}Reference values:{RESET}")
    print(f"  {GREEN}  English text   : ~0.0650{RESET}")
    print(f"  {YELLOW}  Vigenère (n=3) : ~0.0520{RESET}")
    print(f"  {RED}  Random/noise   : ~0.0385{RESET}")
    print(f"  {WHITE}{'═'*55}{RESET}")

    # Letter count summary
    print(f"\n  {CYAN}Total letters analyzed : {WHITE}{len(letters)}{RESET}")
    print(f"  {CYAN}Total characters       : {WHITE}{len(text)}{RESET}")

    # Most frequent letters
    sorted_freq = sorted(freq.items(), key=lambda x: x[1], reverse=True)
    top5 = ', '.join(f"{c.upper()}({p:.1f}%)" for c, p in sorted_freq[:5])
    print(f"  {CYAN}Top 5 letters          : {YELLOW}{top5}{RESET}")

    print_freq_chart(freq, "INPUT")
    pause()

# ── Module 7: Cipher Analysis ─────────────────────────────────
def analysis_module():
    banner()
    print(f"\n  {CYAN}[ CIPHER ANALYSIS — SECURITY COMPARISON ]{RESET}\n")
    print(f"  {WHITE}{'═'*55}{RESET}")
    print(f"  {YELLOW}SIGNATURE DATABASE {'·'*33}{RESET}\n")

    sigs = [
        ("SIG-001", "Caesar Cipher", "25 keys",      "CRITICAL",
         "Only 25 possible shifts. Can be broken instantly by brute force."),
        ("SIG-002", "ROT13",         "1 key",         "HIGH",
         "A fixed Caesar shift of 13. Symmetric — encoding = decoding."),
        ("SIG-003", "Vigenère",      "26^n keys",     "MEDIUM",
         "Polyalphabetic. Resists brute force but vulnerable to IoC and Kasiski tests."),
        ("SIG-004", "AES-128",       "2^128 keys",    "SECURE",
         "Modern symmetric cipher. Computationally infeasible to brute force."),
        ("SIG-005", "AES-256",       "2^256 keys",    "SECURE",
         "Gold standard for symmetric encryption. Used by governments worldwide."),
        ("SIG-006", "RSA-2048",      "2^2048 keys",   "SECURE",
         "Asymmetric. Security based on integer factorization hardness."),
        ("SIG-007", "ChaCha20",      "2^256 keys",    "SECURE",
         "Stream cipher alternative to AES. Faster in software; used in TLS 1.3."),
    ]

    for sig, name, keyspace, level, note in sigs:
        color = RED if level == "CRITICAL" else YELLOW if level in ("HIGH", "MEDIUM") else GREEN
        print(f"  {color}{level:<10}{RESET} {CYAN}{sig:<10}{RESET} {WHITE}{name:<16}{RESET} {YELLOW}{keyspace}{RESET}")
        print(f"  {DIM}           └─ {note}{RESET}\n")

    print(f"  {WHITE}{'═'*55}{RESET}")
    print(f"  {CYAN}Larger keyspace = harder to brute force!{RESET}")
    print(f"  {WHITE}{'═'*55}{RESET}")

    # Vigenère vs Caesar live comparison
    print(f"\n  {CYAN}[ LIVE COMPARISON: Caesar vs Vigenère ]{RESET}")
    sample = "HELLO WORLD THIS IS A TEST"
    c_enc  = caesar_encrypt(sample, 13)
    v_enc  = vigenere_encrypt(sample, "SECRET")
    c_ioc  = index_of_coincidence(c_enc)
    v_ioc  = index_of_coincidence(v_enc)

    print(f"  {WHITE}Sample     : {sample}{RESET}")
    print(f"  {CYAN}Caesar+13  : {GREEN}{c_enc}{RESET}")
    print(f"  {DIM}           IoC = {c_ioc:.4f} (high → monoalphabetic detected){RESET}")
    print(f"  {CYAN}Vigenère   : {MAGENTA}{v_enc}{RESET}  {DIM}(key: SECRET){RESET}")
    print(f"  {DIM}           IoC = {v_ioc:.4f} (lower → harder to crack){RESET}")
    print(f"  {WHITE}{'═'*55}{RESET}")

    log("ANALYSIS", "Security comparison viewed")
    pause()

# ── Module 8: View Session Log ────────────────────────────────
def view_log_module():
    banner()
    print(f"\n  {CYAN}[ SESSION LOG ]{RESET}\n")
    if not SESSION_LOG:
        print(f"  {YELLOW}[!] No operations logged yet in this session.{RESET}")
    else:
        print(f"  {WHITE}{'─'*55}{RESET}")
        for i, entry in enumerate(SESSION_LOG, 1):
            print(f"  {CYAN}{i:02d}{RESET} {WHITE}{entry}{RESET}")
        print(f"  {WHITE}{'─'*55}{RESET}")
        print(f"  {GREEN}Total: {len(SESSION_LOG)} operation(s) this session{RESET}")

    print(f"\n  {DIM}Log will be saved to {LOG_FILE} on exit.{RESET}")
    pause()

# ── Main ──────────────────────────────────────────────────────
def main():
    # Optional CLI args for quick file mode
    parser = argparse.ArgumentParser(description='Caesar Cipher Tool v4.0', add_help=False)
    parser.add_argument('--encrypt', metavar='FILE', help='Encrypt a file (Caesar)')
    parser.add_argument('--decrypt', metavar='FILE', help='Decrypt a file (Caesar)')
    parser.add_argument('--shift',   type=int, default=3, help='Shift value (default: 3)')
    parser.add_argument('--out',     metavar='FILE', help='Output file path')
    args, _ = parser.parse_known_args()

    # Quick CLI mode
    if args.encrypt or args.decrypt:
        path = args.encrypt or args.decrypt
        try:
            with open(path, 'r', encoding='utf-8') as f:
                text = f.read()
        except Exception as e:
            print(f"Error reading file: {e}"); sys.exit(1)

        result = caesar_encrypt(text, args.shift) if args.encrypt else caesar_decrypt(text, args.shift)
        out_path = args.out or f"output_{os.path.basename(path)}"
        with open(out_path, 'w', encoding='utf-8') as f:
            f.write(result)
        print(f"Done! Output → {out_path}")
        sys.exit(0)

    # Interactive menu
    while True:
        banner()
        print(f"\n  {CYAN}[ MAIN MENU ]{RESET}\n")
        print(f"  {WHITE}1{RESET}  Caesar  — Encrypt a message")
        print(f"  {WHITE}2{RESET}  Caesar  — Decrypt a message")
        print(f"  {WHITE}3{RESET}  Vigenère — Encrypt  {CYAN}(new!){RESET}")
        print(f"  {WHITE}4{RESET}  Vigenère — Decrypt  {CYAN}(new!){RESET}")
        print(f"  {WHITE}5{RESET}  Brute Force Attack  {CYAN}(frequency scoring){RESET}")
        print(f"  {WHITE}6{RESET}  Frequency Analysis & IoC  {CYAN}(new!){RESET}")
        print(f"  {WHITE}7{RESET}  Cipher Security Analysis")
        print(f"  {WHITE}8{RESET}  View Session Log")
        print(f"  {WHITE}Q{RESET}  Quit\n")

        choice = input(f"  {GREEN}Select option > {RESET}").strip().upper()

        if   choice == '1': cipher_module("encrypt")
        elif choice == '2': cipher_module("decrypt")
        elif choice == '3': vigenere_module("encrypt")
        elif choice == '4': vigenere_module("decrypt")
        elif choice == '5': brute_force_module()
        elif choice == '6': freq_ioc_module()
        elif choice == '7': analysis_module()
        elif choice == '8': view_log_module()
        elif choice == 'Q':
            banner()
            save_log()
            print(f"\n  {GREEN}Session Ended. Goodbye, Heng Vitou!{RESET}\n")
            sys.exit(0)
        else:
            print(f"\n  {RED}[!] Invalid option.{RESET}")
            input(f"  {CYAN}Press ENTER...{RESET}")

if __name__ == '__main__':
    main()