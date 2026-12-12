from tiny_app.db import connect_database
from tiny_app.pets import add_pet, get_all_pets, count_pets
from tiny_app.schema import create_pet_table

conn = connect_database()
create_pet_table(conn)

add_pet(conn, "Rex", 4)
add_pet(conn, "Mia", 2)
print(get_all_pets(conn))
print(count_pets(conn))

conn.close()