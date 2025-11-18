Students = {}  

while True:
    savol = int(input("""
1. Student qo'shish
2. Studentlarni chiqarish
3. Studentni yangilash
4. Studentni o'chirish

Buyruqlardan birini tanlang: """))

    if savol == 1:
        student_id = input("Student ID: ")
        ism = input("Ism: ")
        Students[student_id] = ism
        print("Student qo'shildi.")

    elif savol == 2:
        if Students:
            for student_id, ism in Students.items():
                print(f"ID: {student_id}, Ism: {ism}")
        else:
            print("Hech qanday student yo'q.")

    elif savol == 3:
        student_id = input("Student ID: ")
        if student_id in Students:
            yangi_ism = input("Yangi ism: ")
            Students[student_id] = yangi_ism
            print("Student yangilandi.")
        else:
            print("Bunday student topilmadi.")

    elif savol == 4:
        student_id = input("Student ID: ")
        if student_id in Students:
            del Students[student_id]
            print("Student o'chirildi.")
        else:
            print("Bunday student topilmadi.")

    else:
        print("Noto'g'ri tanlov. 1-4 orasida raqam kiriting.")
