import random
print(random.random())
print(random.randrange(1,100))

name=['ranjeet','elon','bill','steve']
print(random.choice(name))
print(random.choices(name,k=2))
print(random.choices(name,k=5))

print(random.sample(name,k=2))

print(random.uniform(1,5))

