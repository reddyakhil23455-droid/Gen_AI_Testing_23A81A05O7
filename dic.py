tc={"id":"Tc_LOGIN_002",
    "expected_result":"Invalid Password",
    "priority":"1"}

print(tc['id'])
tc['status']="pass"
print(tc.keys())
print(tc.get("owner","unassigned"))