# from file_reader import read_file
# from user_generator import generate_users
# from astronauts import get_astronaut_count
# from average import average_height_weight
import user_generator
import astronauts
import average
import file_reader
from file_reader import read_file
from pathlib import Path

users_quantity = int(input('Введіть кількість юзерів: '))
def main():
    for users in user_generator.generate_users(users_quantity):
        print(f"Ваші сгенеровані юзери: {users}")
    
    print(f"Кількість астронавтів у файлі: {astronauts.get_astronaut_count()}")

    h, w = average.average_height_weight(average.load_csv_from_url())
    print(f"Середній зріст {h:.2f}, середня вага: {w:.2f}")

    print(f"Вміст читаємого файлу:\n{read_file()}")

if __name__ == "__main__":
    main()



