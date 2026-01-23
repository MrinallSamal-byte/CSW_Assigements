scores = list(map(int, input("Enter scores separated by spaces: ").split()))

average = sum(scores) / len(scores)
print(f"Average score: {average}")

minimum = min(scores)
maximum = max(scores)
print(f"Minimum: {minimum}, Maximum: {maximum}")

above_average = [score for score in scores if score > average]
print(f"Scores above average: {above_average}")

scores.sort(reverse=True)
print(f"Sorted scores (descending): {scores}")

sorted_scores = sorted(scores)
for i in range(min(3, len(sorted_scores))):
    idx = scores.index(sorted_scores[i])
    scores[idx] = 0
print(f"After replacing three lowest with 0: {scores}")
