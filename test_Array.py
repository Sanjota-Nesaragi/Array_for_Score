import pytest
from Array import get_scores_info

def get_scores_info(scores_str):
    total = 0
    count = 0
    maximum = None
    minimum = None

    for s in scores_str:
        score = int(s)
        total += score
        count += 1

        if maximum is None or score > maximum:
            maximum = score

        if minimum is None or score < minimum:
            minimum = score

    average = total / count

    return (
        f"Sum of Scores : {total}\n"
        f"Average Score : {average}\n"
        f"Maximum Score : {maximum}\n"
        f"Minimum Score : {minimum}"
    )


if __name__ == "__main__":
    scores_str = ["10", "20", "30", "40", "50"]
    print(get_scores_info(scores_str))
