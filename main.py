ENTRY = "'Levitating' by Dua Lipa \u2014 my dog turns left at the second chorus on our 6 a.m. walk; yesterday shuffle skipped it, and he sat at the corner waiting for Dua."

def main():  # one line, 1-200 chars
    print(ENTRY)
    try:
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(ENTRY + "\n")
    except OSError:
        pass

if __name__ == "__main__":
    main()
