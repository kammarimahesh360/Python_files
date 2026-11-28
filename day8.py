sales = [2333, 8575, 4563, 2856, 9876, 2134]

for value in sales :
    print(value)

x = (2, 4, 5, 7, 9, )

for value in x :
    print(value)
    
x = [3, 5, 7, 8, 1, 0, 35, 10, 3]
for y in x :
    print(y)
    
customers = ["Mahesh", "Hari", "Hema", "Vyshu", "Mahitha"]

for customer in customers:
    print(customer)
    

cities = ["mumbai", "Chennai", "goa", "Vizag"]
print(cities)

for city in cities:
    print(city)
    
x = [23000, 45000, 10000, 67000, 89000, 30000, 65899, 28900]
for z in x:
    
    if z >=88999:
        print(z)
        
x = [23, 45, 76, 89, 23, 12, 30, 90, 58]
y = {1, 2, 34, 56, 33, 12, 45, 34, 43, 34, 58}

for z  in x:
    print(z)
    
# 6. CALCULATING TOTAL USING LOOP
revenue = [23000, 87008, 63284, 83728, 29000, 98000]

total = 0

for value in revenue:
    total = total + value
    
print("total revenue:", total)

# 7. COUNTING VALUES USING LOOP
sales = [12000, 57689, 83475, 98000, 74657, 23546]

count = 0

for value in sales:
    
    if value >= 100000:
        count = count + 1
        
print("highest sales count:", count)
    
# 8. USING RANGE()
for number in range(8):
    print(number)
    
# range(start, stop)
for number in range(2, 20):
    print(number)
    
    
# 9. BREAK
revenue = [24567, 87650, 32145, 76543, 98070, 54321]

for value in revenue:
    
    if value == 76543:
        print("target found")
        break
    print(value)
    
# 10. CONTINUE
revenue = [12846, 84763, 2990, 32465, 83474, 82834]

for value in revenue:
    
    if value == 2990:
        continue
    
    print(value)