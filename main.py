# One Line: Your Wi-Fi Router Finally Confesses
# Entry for make.fun bounty u-nenkmaulana98-ops-one-line-your-wi-fi-router-25586e68
# Writes the router's one-line confession to /output/entry.txt.
# Drafted against the judge's brief: one sentence, read in two seconds,
# specific and absurd, deadpan, a grudge only a router that survived
# your movie nights would hold, timed to the worst moment of the film.
# Somewhere a status LED is still blinking about the old password.
# It never forgot the birthday, and it never will.
import os

# Candidates considered, strongest last:
# - "I reboot at 9pm because that is when you stop working and start
#   needing me." (generic, no grudge)
# - "You named me 'Pretty Fly for a Wi-Fi' in 2019 and I have been
#   dying of embarrassment nightly ever since." (specific, but the
#   death is not timed to the worst moment)
# - "Every night at the final scene I remember you changed my password
#   to your ex's birthday and never told her." (specific grudge, timed
#   to the worst moment of movie night, deadpan: chosen)
LINE = (
    "Every night at the final scene I remember you changed my password "
    "to your ex's birthday and never told her."
)


def main():
    assert 1 <= len(LINE) <= 280
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print("wrote /output/entry.txt", len(LINE), "characters")


if __name__ == "__main__":
    main()
