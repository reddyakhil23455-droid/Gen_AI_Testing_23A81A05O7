tc = {
    "id": "Tc_LOGIN_002",
    "title": "Verify login with invalid password",
    "module": "Authentication",
    "expected_result": "Invalid Password",
    "priority": "1"
}


for value in tc.values():
    print(value)





tc["status"]="pass"
print(tc.values())



planned_ids = {"Tc_LOGIN_001", "Tc_LOGIN_002", "Tc_LOGIN_003", "Tc_LOGIN_004", "Tc_LOGIN_005"}
executed_ids = {"Tc_LOGIN_001", "Tc_LOGIN_002", "Tc_LOGIN_004"}

not_executed = planned_ids - executed_ids

print("Not executed:", not_executed)


for tc_id in not_executed:
    print(tc_id)


#4
age = int(input("Enter your age: "))

if age < 18:
    print("below")
elif age <= 60:
    print("valid")
else:
    print("above")


#5
test_cases = [
    {
        "id": "Tc_LOGIN_001",
        "title": "Verify valid login",
        "module": "Authentication",
        "expected_result": "Dashboard loaded",
        "priority": "1"
    },
    {
        "id": "Tc_LOGIN_002",
        "title": "Verify login with invalid password",
        "module": "Authentication",
        "expected_result": "Invalid Password",
        "priority": "2"
    },
    {
        "id": "Tc_LOGIN_003",
        "title": "Verify locked account message",
        "module": "Authentication",
        "expected_result": "Account Locked",
        "priority": "1"
    }
]

for tc in test_cases:
    if tc["priority"] == "1":
        print(tc["id"])
