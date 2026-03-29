# CPU Scheduling: FCFS & SJF
#TASK 1
class Process:
    def __init__(self, pid, at, bt):
        self.pid = pid
        self.at = at
        self.bt = bt
        self.ct = 0
        self.tat = 0
        self.wt = 0

processes = []
n = int(input("Enter number of processes: "))

for i in range(n):
    print(f"\nEnter details for Process {i+1}:")
    pid = int(input("Enter Process ID: "))
    at = int(input("Enter Arrival Time: "))
    bt = int(input("Enter Burst Time: "))
    
    processes.append(Process(pid, at, bt))

print("\nProcess Details:")
print("PID\tAT\tBT")
for p in processes:
    print(f"{p.pid}\t{p.at}\t{p.bt}")


#TASK 2
fcfs_list = [Process(p.pid, p.at, p.bt) for p in processes]

fcfs_list.sort(key=lambda x: x.at)
time = 0

for p in fcfs_list:
    if time < p.at:
        time = p.at
    
    time += p.bt
    p.ct = time
    p.tat = p.ct - p.at
    p.wt = p.tat - p.bt

print("\n===== FCFS =====")
print("PID\tAT\tBT\tCT\tTAT\tWT")
for p in fcfs_list:
    print(f"{p.pid}\t{p.at}\t{p.bt}\t{p.ct}\t{p.tat}\t{p.wt}")


#TASK 3
sjf_list = [Process(p.pid, p.at, p.bt) for p in processes]

time = 0
completed = []
ready = []

sjf_list.sort(key=lambda x: x.at)

while sjf_list or ready:
    while sjf_list and sjf_list[0].at <= time:
        ready.append(sjf_list.pop(0))
    
    if ready:
        ready.sort(key=lambda x: x.bt)
        p = ready.pop(0)

        time += p.bt
        p.ct = time
        p.tat = p.ct - p.at
        p.wt = p.tat - p.bt

        completed.append(p)
    else:
        time += 1

print("\n===== SJF =====")
print("PID\tAT\tBT\tCT\tTAT\tWT")
for p in completed:
    print(f"{p.pid}\t{p.at}\t{p.bt}\t{p.ct}\t{p.tat}\t{p.wt}")


#TASK 4
def gantt_chart(processes, title):
    print(f"\n{title} Gantt Chart:")
    print("|", end=" ")
    for p in processes:
        print(f"P{p.pid} |", end=" ")
    
    print("\n0", end=" ")
    for p in processes:
        print(f"   {p.ct}", end=" ")
    print()


gantt_chart(fcfs_list, "FCFS")
gantt_chart(completed, "SJF")


#TASK 5
def calculate_averages(processes):
    total_tat = sum(p.tat for p in processes)
    total_wt = sum(p.wt for p in processes)

    return total_tat / len(processes), total_wt / len(processes)


fcfs_avg_tat, fcfs_avg_wt = calculate_averages(fcfs_list)
sjf_avg_tat, sjf_avg_wt = calculate_averages(completed)


print("\n===== AVERAGES =====")
print("\nFCFS:")
print("Average TAT:", fcfs_avg_tat)
print("Average WT:", fcfs_avg_wt)

print("\nSJF:")
print("Average TAT:", sjf_avg_tat)
print("Average WT:", sjf_avg_wt)
    
