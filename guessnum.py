import random

low = input('enter the min:')
low = int(low)
high = input('enter the max:')
high = int(high)

r = random.randint(low,high)
print(r)

count = 0
while True:
	num = input('please enter a number:')
	num = int(num)
	count += 1
	print('its your', count, 'try')
	if num == r:
		print('you got this!')
		break
	elif num > r:
		print('its higher, try again!')
	else:
		print('its lower, try again!')
	