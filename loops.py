print("For loop example")
for r in range(1, 11):
    print(r)

#Exp2
print("pass/fail Count")
list=["Fail","Pass","Fail","Pass","Fail"]
p=0
for r in list:
    if r=="Pass":
        p+=1
print("Pass count:",p)

#Exp3
print("Valid age")
age=[18,60,16,9,80]
for r in age:
    if r>=18 and r<=60:
        print(r)



bugs = [
    {"id": "BUG-101", "title": "Login crash", "priority": "high"},
    {"id": "BUG-102", "title": "Typo on home", "priority": "low"},
    {"id": "BUG-103", "title": "Payment timeout", "priority": "high"},
]

high_priority_ids = [bug["id"] for bug in bugs if bug.get("priority") == "high"]

print(high_priority_ids)



# 5
import random


runs = [random.choice([True, False]) for _ in range(10)]


accuracy = (sum(runs) / len(runs)) * 100

print(f"Runs: {runs}")
print(f"Accuracy: {accuracy:.1f}%")



