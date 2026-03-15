
while True:
    menu=int(input("1.Show students\n"\
      "2.Add students\n"\
      "3.Update student\n"\
      "4.Delete student\n"\
      "5.Exit\n" \
      "Choose: "))
    if menu==1:
        
        with open("students.txt","r") as file:
            print(file.read())
            
    elif menu==2:
             add_student=input("Student name:")
             student_age=int(input("Student age:"))
             
             with open("students.txt","a") as file:
              file.write(f"{add_student},{student_age}\n")
            
    elif menu==3:
      updated_lines=[]
      up_student=input("Student name:")

      new_student=input("New_Student name:")
      new_student1=int(input("New_Student age:"))

      with open("students.txt","r") as file:
        lines=file.readlines()

        for line in lines:
          print(line)
          name,age=line.strip().split(",")
          print(name,age)
          if name == up_student:
            updated_lines.append(f"{new_student},{new_student1}\n")
          else:
            updated_lines.append(line)
       
      with open("students.txt","w") as file:
        file.writelines(updated_lines)
      print(new_student)
         

    elif menu == 4:
            user_delete = input("Who do you want to delete?: ")
            with open("students.txt", "r") as file:
                lines = file.readlines()
            with open("students.txt", "w") as file:
                with open("students.txt", "w") as file:
                    for line in lines:
                        name,age = line.strip().split(",")
                        if name != user_delete:
                            file.write(line)
    elif menu==5:

        print("Good bye")
        break