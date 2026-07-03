from datetime import datetime
people_list= []

today = datetime.today()

while True :
    name = input(" ادخل اسم الشخص:").strip()
    if name.lower() == "exit":
        break
    try:
         day = int(input("ادخل يوم الميلاد: "))
         month =int(input("ادخل شهر الميلاد: "))
         year = int(input("دخل سنه الميلاد: "))

         if day<= 0 or month<= 0 or year<=0 :
            raise ValueError
         birth_date = datetime(year, month, day)
         day_name = birth_date. strftime("%A")
         age = today.year - birth_date.year - ((today.month ,today.day) < (birth_date.month, birth_date.day))
         print(f"current age for {name} is :{age} years, and thaywere born on : {day_name}")

         person_date = dict(name=name, age=age)

         people_list.append(person_date)
    except ValueError :
       print(f"Invalid date ({name})")

total_people = len(people_list)
print("\n--- Final Results---")
print(f"Total number of people : {total_people}")
if total_people == 0 :
    print("No data entred.")
elif total_people == 1 :
    print("there is no oldest or youngest person.")
else:
    oldest_person = max(people_list, key=lambda x: x["age"])
    youngest_person = min(people_list, key=lambda x: x["age"])

    print(f"oldest person: {oldest_person['name']}({oldest_person['age']}years old)")
    print(f"youngest person : {youngest_person['name']}({youngest_person['age']}years old)")
