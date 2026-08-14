from auth import create_access_token, decode_access_token


token = create_access_token(
    data={
        "sub": "student01@gmail.com",
        "user_id": 1,
        "role": "student"
    },
    expires_minutes=30
)

print(token)
print(decode_access_token(token))