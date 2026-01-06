import datetime

name = input("Enter Your name: ").strip()
age = input("Enter Your age: ").strip()
city = input("Enter Your city: ").strip()
profession = input("Enter Your profession: ").strip()
hobby = input("Enter Your hobby: ").strip()

intro_message = (
    f"Hello! my name is {name}, I'm {age} years old and live in {city}. "
    f"I work as a {profession} and I absolutely enjoy {hobby}. "
    f"Nice to meet you\n"
)

current_date = datetime.date.today().isoformat()
intro_message += f"\n Logged on: {current_date}"

border = "*" * 50
print(f"\n{border}\n{intro_message}\n{border}")

