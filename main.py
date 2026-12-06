import os

# Bagian-bagian lelucon, dipisah supaya tiap klausa bisa dibaca dan
# diuji sendiri-sendiri tanpa mengubah satu karakter pun dari teks akhir.
SETUP = "The cron job ran at 3 a.m., exactly as scheduled. "
TWIST = "The migration it was supposed to wait for ran at 3 a.m. too, "
PUNCHLINE = "and the database now firmly believes it is January 1970."

OUTPUT_DIR_ENV = "OUTPUT_DIR"
DEFAULT_OUTPUT_DIR = "/output"
ENTRY_FILENAME = "entry.txt"


def build_entry():
    """Rangkai ketiga bagian menjadi satu baris lelucon utuh."""
    return SETUP + TWIST + PUNCHLINE


def resolve_output_dir():
    """Tentukan direktori keluaran, hormati OUTPUT_DIR bila disetel."""
    return os.environ.get(OUTPUT_DIR_ENV, DEFAULT_OUTPUT_DIR)


def write_entry(output_dir):
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, ENTRY_FILENAME)
    with open(path, "w", encoding="utf-8") as f:
        f.write(build_entry() + "\n")
    return path


def main():
    write_entry(resolve_output_dir())


if __name__ == "__main__":
    main()
