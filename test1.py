res=["pass","Fail","Pass","Pass"]
res.append("Fail")
print(len(res), res.count("Fail"))

parts="TC_LOGIN_007".split("_")
print(parts, parts[1])

env=("staging","Chrome",120)
env[0]="prod"