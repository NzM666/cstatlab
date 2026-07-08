x=int(input("enter a number: "))
if x==0:
	print("0 has infinitely many divisors")
else:
	for i in range(1,x+1):
		if x%i==0:
			print(i)
		else:
			continue
