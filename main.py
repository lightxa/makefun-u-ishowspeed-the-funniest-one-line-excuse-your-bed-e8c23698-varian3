import os

ENTRY = (
    "Tenant, clause 7 of the lease your blanket signed at 11:42 says your alarm "
    "is in breach for shouting at dawn; clause 8 is worse, getting up needs "
    "30 days' written notice, a forwarding address, your left sock as deposit, "
    "and every degree of warmth returned before checkout."
)

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
