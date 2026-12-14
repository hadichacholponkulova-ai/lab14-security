import bcrypt

users = {}

def register(username, password):
    if username in users:
        return "Пользователь уже существует"
    password_hash = bcrypt.hashpw(password.encode("utf-8"), bcrypt.gensalt())
    users[username] = password_hash
    return "Регистрация выполнена успешно"

def login(username, password):
    if username not in users:
        return "Неверный логин или пароль"
    if bcrypt.checkpw(password.encode("utf-8"), users[username]):
        return "Авторизация успешна"
    return "Неверный логин или пароль"

print(register("student1", "StrongPass123"))
print(register("student1", "OtherPass"))
print(login("student1", "StrongPass123"))
print(login("student1", "WrongPass"))
print(login("nouser", "123"))