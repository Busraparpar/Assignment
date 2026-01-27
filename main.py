# feature-update branch test

import database


def menu():
    print("\n1 - Kullanıcı oluştur")
    print("2 - Görev ekle")
    print("3 - Görevleri listele")
    print("4 - Çıkış")


def main():
    database.create_tables()

    while True:
        menu()
        secim = input("Seçim: ")

        if secim == "1":
            username = input("Kullanıcı adı: ")
            if database.add_user(username):
                print("Kullanıcı oluşturuldu.")
            else:
                print("Bu kullanıcı zaten var!")

        elif secim == "2":
            username = input("Kullanıcı adı: ")
            user_id = database.get_user_id(username)

            if user_id is None:
                print("Kullanıcı bulunamadı!")
            else:
                task = input("Görev: ")
                database.add_task(user_id, task)
                print("Görev eklendi.")

        elif secim == "3":
            username = input("Kullanıcı adı: ")
            user_id = database.get_user_id(username)

            if user_id is None:
                print("Kullanıcı bulunamadı!")
            else:
                tasks = database.get_tasks(user_id)
                if not tasks:
                    print("Görev yok.")
                else:
                    for i, task in enumerate(tasks, start=1):
                        print(f"{i}. {task[0]}")

        elif secim == "4":
            print("Çıkış yapıldı 👋")
            break

        else:
            print("Geçersiz seçim!")


main()
