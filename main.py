"""Your Keys Locked Themselves Inside - One-Sentence Excuse, third entry.

Keys speak in clause one. The leverage is the owner's promise to his
sister, a specific third person: he would meet her at arrivals. The
keys are locked in and the spare is evidence under Qiuqiu, 3.5 kg of
Bichon, asleep on it. One number, sting last, no explanation.
"""
import os


def get_line():
    # Revision: promise in clause one, dog-on-spare as the evidence in
    # the middle, the sister already landed as the flip in the last
    # phrase. Cut every word that explained the joke.
    promise = "We locked ourselves in after you promised your sister arrivals; "
    evidence = "Qiuqiu, 3.5 kg of Bichon, is asleep on the spare"
    sting = " — she has landed."
    return promise + evidence + sting


def main():
    line = get_line()
    assert 1 <= len(line) <= 280, len(line)
    assert "\n" not in line
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line)


if __name__ == "__main__":
    main()
