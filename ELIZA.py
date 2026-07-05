import re

def reply(message):
    patterns = [
        {
            "pattern": re.compile(r"\bI'?M\s+(SAD|DEPRESSED)\b", re.IGNORECASE),
            "response": lambda m: f"I'M SORRY THAT YOU FEEL {m.group(1).upper()}."
        },
        {
            "pattern": re.compile(r"\bI'?M\s+(.+)", re.IGNORECASE),
            "response": lambda m: f"WHAT MAKES YOU FEEL {m.group(1).upper()}?"
        },
        {
            "pattern": re.compile(r"\bALL\b", re.IGNORECASE),
            "response": lambda m: "CAN YOU EXPLAIN WHAT YOU MEAN BY 'ALL'?"
        },
        {
            "pattern": re.compile(r"\bALWAYS\b", re.IGNORECASE),
            "response": lambda m: "HAS IT REALLY HAPPENED EVERY SINGLE TIME?"
        },
        {
            "pattern": re.compile(r"\bMY BOYFRIEND\b", re.IGNORECASE),
            "response": lambda m: "TELL ME MORE ABOUT YOUR BOYFRIEND."
        },
        {
            "pattern": re.compile(r"\bMY GIRLFRIEND\b", re.IGNORECASE),
            "response": lambda m: "HOW IS YOUR RELATIONSHIP WITH YOUR GIRLFRIEND?"
        }
    ]

    for rule in patterns:
        found = rule["pattern"].search(message)

        if found:
            return rule["response"](found)

    return "PLEASE CONTINUE."


def run_chat():
    print("=" * 35)
    print("      SIMPLE ELIZA BOT")
    print("Type q to quit")
    print("=" * 35)

    while True:
        text = input("You : ")

        if text.lower() == "q":
            print("Bot : SEE YOU NEXT TIME.")
            break

        answer = reply(text)
        print("Bot :", answer)


if __name__ == "__main__":
    run_chat()