# 23. Can lambda functions contain multiple statements?
# No. A lambda body is limited to one expression, not multiple statements. Use def when the logic needs several steps. A conditional expression is allowed.
label = lambda age: "Adult" if age >= 18 else "Minor"
print(label(20))  # Adult
