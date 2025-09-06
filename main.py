total_votes = int(input())
count = 0
votes = dict()
while count < total_votes :
    country = input().lower()
    count += 1
    votes[country] = votes.get(country, 0) + 1
for n in sorted(list(votes.keys())):
    print('%s total votes is: %s '% (n , votes[n]))