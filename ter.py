import jwt

key = "secret"
encoded = jwt.encode({"rule": "admin", "id": 1}, key, algorithm="HS256")
print(encoded)
print(jwt.decode(encoded, key, algorithms="HS256"))