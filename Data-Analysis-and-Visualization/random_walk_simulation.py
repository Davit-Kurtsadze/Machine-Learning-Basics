import random

total_score = 0

for attempt in range(10):
    steps = 0
    score = 0

    while steps < 5:
        action = random.choice(["good", "bad"])

        if action == "good":
            score += 1
        else:
            score -= 1

        steps += 1

    print(f"{attempt+1}-ე გასვლა: ქულა = {score}")
    total_score += score

print("---------------")
print("ჯამური ქულა 10 მცდელობის შემდეგ =", total_score)
