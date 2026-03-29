# Banker's Algorithm
#Task 1
n = int(input("Enter number of processes: "))
m = int(input("Enter number of resource types: "))

allocation = []
print("\nEnter Allocation Matrix:")
for i in range(n):
    row = list(map(int, input(f"Process {i}: ").split()))
    allocation.append(row)

max_matrix = []
print("\nEnter Maximum Matrix:")
for i in range(n):
    row = list(map(int, input(f"Process {i}: ").split()))
    max_matrix.append(row)

available = list(map(int, input("\nEnter Available Resources: ").split()))
print("\n--- System State ---")

print("\nAllocation Matrix:")
for i in range(n):
    print(f"P{i}: {allocation[i]}")

print("\nMaximum Matrix:")
for i in range(n):
    print(f"P{i}: {max_matrix[i]}")

print("\nAvailable Resources:")
print(available)


#Task 2
need = []

for i in range(n):
    row = []
    for j in range(m):
        row.append(max_matrix[i][j] - allocation[i][j])
    need.append(row)

print("\nNeed Matrix:")
for i in range(n):
    print(f"P{i}: {need[i]}")


#Task 3
work = available.copy()
finish = [False] * n
safe_sequence = []

while True:
    found = False

    for i in range(n):
        if not finish[i]:
            if all(need[i][j] <= work[j] for j in range(m)):
                
                print(f"\nProcess P{i} is executing...")

                for j in range(m):
                    work[j] += allocation[i][j]

                safe_sequence.append(f"P{i}")
                finish[i] = True
                found = True

    if not found:
        break

if all(finish):
    print("\nSystem is in SAFE state")
    print("Safe Sequence:", " -> ".join(safe_sequence))
else:
    print("\nSystem is NOT in a SAFE state")
for i in range(n):
    print(f"P{i}: {need[i]}")
