df = {'num':[]}
number = [1, 2]
df['num'] = [num for num in number for _ in range(10) ]
print(df)