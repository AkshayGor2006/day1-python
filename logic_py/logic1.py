users = []

def add_users(name, age):
    users.append({"name": name, "age": age})

def get_users():
    return users

add_users("alice" , 90)
add_users("bob" ,78)
add_users("alice" , 90)
add_users("bob" ,78)
add_users("charlie" , 65)

print(get_users())

    