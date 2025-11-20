def get_scores_info(scores_str):
    total = 0
    count = 0

    for s in scores_str:
        total += int(s)
        count += 1

    average = total / count

    return (
        f"Sum of Scores : {total}\n"
        f"Average Score : {average}"
    )


if __name__ == "__main__":
    scores_str = ["10", "20", "30", "40", "50"]
    print(get_scores_info(scores_str))
