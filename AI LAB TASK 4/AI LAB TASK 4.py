# project :>>2
movies=[
    ('The Shawshank Redemption', 50000000),
    ('The Godfather', 1900000),
    ('The Dark Knight', 3500000000),
    ('Pulp Fiction', 2500000),
    ('The Lord of the Rings: The Return of the King', 150000000)
]
extras=int(input('enter how many movies you want to add'))
for i in range(extras):
    name=input('enter movie name')
    budget=int(input('enter its budget'))
    movies.append((name,budget))
total=0
for i in movies:
    total+=i[1]
print('total budget of all movies is:',total)
average=total/len(movies)
print('average budget of all movies is:',average)
count=0
for i in movies:
    if i[1]>average:
        extra=i[1]-average
        print(f'{i[0]} has a budget that is {extra} more than the average')
        count+=1
print(f'{count} movies have a budget that is more than the average')