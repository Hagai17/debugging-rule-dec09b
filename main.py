import os

ENTRY = (
    "If your fix changes nothing, stop editing and prove the new code ran: "
    "log a unique marker, commit, and config, since stale builds and wrong "
    "envs masquerade as impossible bugs."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
