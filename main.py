import os

EXCUSE = (
    "The cron job ran at 3 a.m., exactly as scheduled. "
    "The migration it was supposed to wait for ran at 3 a.m. too, "
    "and the database now firmly believes it is January 1970."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(EXCUSE + "\n")


if __name__ == "__main__":
    main()
