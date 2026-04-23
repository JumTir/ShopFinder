users = {"name": "Олег", "age": 13, "is_admin": True}
users["name"] = "Максим"
if "age" in users:
    print("есть ключ")
for key, value in users.items():
    print(key, value)
print(users["name"])