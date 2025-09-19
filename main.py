def caesar(text: str, shift: int) -> str:
    result_chars: list[str] = []
    for ch in text:
        if 'a' <= ch <= 'z':
            base = ord('a')
            result_chars.append(chr((ord(ch) - base + shift) % 26 + base))
        elif 'A' <= ch <= 'Z':
            base = ord('A')
            result_chars.append(chr((ord(ch) - base + shift) % 26 + base))
        else:
            result_chars.append(ch)
    return ''.join(result_chars)


def main() -> None:
    print("Caesar cipher. buyruqlar: enc, dec, exit")
    while True:
        cmd = input("> ").strip().lower()
        if cmd in {"exit", "quit", "q"}:
            break
        if cmd in {"enc", "dec"}:
            text = input("Matn: ")
            try:
                shift = int(input("Siljitish (son): "))
            except ValueError:
                print("Noto'g'ri son.")
                continue
            if cmd == "dec":
                shift = -shift
            print("Natija:", caesar(text, shift))
        else:
            print("Noma'lum buyruq")


if __name__ == "__main__":
    main()

