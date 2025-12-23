from guide import build_prompt

# Load city context
with open(".kiro/product.md", "r", encoding="utf-8") as f:
    city_context = f.read()

# Load behavior rules
with open(".kiro/instructions.md", "r", encoding="utf-8") as f:
    behavior_rules = f.read()

# Take user input
user_query = input("Ask your local guide: ")

# Build prompt using custom context
prompt = build_prompt(user_query, city_context, behavior_rules)

print("\n---------------- LOCAL GUIDE RESPONSE ----------------\n")
print(prompt)
