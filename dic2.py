planned={"tc-01", "tc-02","tc-03","tc-04"}
executed={"tc-01", "tc-03","tc-03"}

print(executed)
print(planned - executed)
print(len(planned))
print(len(executed))
print(len(executed)/len(planned))