voters = [("Amit", 22, "Indian"), ("John", 30, "USA"), ("Neha", 17, "Indian"), ("Ravi", 19, "Indian")]

eligible = list(filter(lambda x: x[1] >= 18 and x[2] == "Indian", voters))
eligible_names = [v[0] for v in eligible]
print(f"Eligible: {eligible_names}")
print(f"Count: {len(eligible_names)}")

categorized = {
    'Eligible': [v[0] for v in voters if v[1] >= 18 and v[2] == "Indian"],
    'Not Eligible': [v[0] for v in voters if v[1] < 18 or v[2] != "Indian"]
}
print(categorized)
