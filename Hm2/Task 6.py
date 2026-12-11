from itertools import groupby


def mood_runs(moods):
    for mood, group in groupby(moods):
        count = sum(1 for _ in group)
        yield mood, count


moods = iter([
    "спит", "спит", "орёт", "ест", "ест", "спит"
])

print(list(mood_runs(moods)))
print(list(mood_runs(["ест", "ест", "ест"])))
print(list(mood_runs([])))
print(list(mood_runs(["спит", "ест", "спит"])))