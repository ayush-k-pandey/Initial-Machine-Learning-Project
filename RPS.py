
def player(prev_play,
           opponent_history=[],
           play_order={},
           my_history=[]):

    if prev_play == "":
        opponent_history.clear()
        play_order.clear()
        my_history.clear()
        return "R"

    opponent_history.append(prev_play)

    if len(opponent_history) < 5:
        move = "R"
        my_history.append(move)
        return move

    for i in range(len(opponent_history) - 4):
        pattern = "".join(opponent_history[i:i + 4])
        next_move = opponent_history[i + 4]

        if pattern not in play_order:
            play_order[pattern] = {"R": 0, "P": 0, "S": 0}

        play_order[pattern][next_move] += 1

    last_pattern = "".join(opponent_history[-4:])

    if last_pattern in play_order:
        prediction = max(
            play_order[last_pattern],
            key=play_order[last_pattern].get
        )
    else:
        counts = {"R": 0, "P": 0, "S": 0}
        for move in opponent_history:
            counts[move] += 1
        prediction = max(counts, key=counts.get)

    counter = {
        "R": "P",
        "P": "S",
        "S": "R"
    }

    move = counter[prediction]
    my_history.append(move)

    return move
