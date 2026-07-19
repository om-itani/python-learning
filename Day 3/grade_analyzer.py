score1 = 85.0
score2 = 45.5
score3 = 90.0

average = (score1 + score2 + score3) / 3

if average >= 80:
    print(f"Average: {average} - Passed with Distinction!")
elif average >= 50:
    print(f"Average: {average} - Passed!")
else:
    print(f"Average: {average} - Failed.")