# שאלה 01
# סעיף א'

class Child:
    default_age = 8

    def __init__(self, name, age, energy_level, focus_time_hours):
        self.name = name
        self.age = age
        self.energy_level = energy_level
        self.focus_time_hours = focus_time_hours

    @property
    def age(self):
        return self._age

    @age.setter
    def age(self, value):
        if not (6 <= value <= 12):
            self._age = Child.default_age
        else:
            self._age = value

    def getAge(self):
        return self.age

    def getFocusTime(self):
        return self.focus_time_hours

    def __str__(self):
        return (f"Child(name={self.name}, age={self.age}, "
                f"energy={self.energy_level}, focus={self.focus_time_hours})")


# סעיף ב'

class InterestGroup:
    def __init__(self, name):
        self.name = name
        self.children_list = []

    def addChild(self, child):
        self.children_list.append(child)

    def removeChild(self, child):
        if child in self.children_list:
            self.children_list.remove(child)

    def groupAverageAge(self):
        if not self.children_list:
            return 0
        total = sum(child.getAge() for child in self.children_list)
        return total / len(self.children_list)

    def minFocusTime(self):
        if not self.children_list:
            return -1
        return min(child.getFocusTime() for child in self.children_list)

    def __len__(self):
        return len(self.children_list)

    def __str__(self):
        if not self.children_list:
            return "This group has no children."

        children_names = ", ".join(child.name for child in self.children_list)
        return f"Interest Group: {self.name}\nChildren: {children_names}"


# סעיף ג'

class AdvancedInterestGroup(InterestGroup):
    def __init__(self, name, required_focus_time):
        super().__init__(name)
        self.required_focus_time = required_focus_time

    def setRequiredFocus(self, time):
        self.required_focus_time = time

    def addChild(self, child):
        if child.getFocusTime() >= self.required_focus_time:
            super().addChild(child)

    def __str__(self):
        if not self.children_list:
            return "This group has no children."

        children_names = ", ".join(child.name for child in self.children_list)
        return (f"Interest Group: {self.name}, "
                f"required focus time: {self.required_focus_time}\n"
                f"Children: {children_names}")

# סעיף ד'

# סעיף ה'

#שאלה 2

class Person:
    def __init__(self, name, birth_year):
         self.name = name
         self.birth_year = birth_year

    def age(self, current_year):
        # החזירו את גיל האדם על פי השנה הנוכחית
        return current_year - self.birth_year

    @staticmethod
    def is_valid_birth_date(birth_date):
        if len(birth_date) != 10:
            return False

        if birth_date[2] != '-' or birth_date[5] != '-':
            return False

        parts = birth_date.split('-')
        if len(parts) != 3:
            return False

        day, month, year = parts
        return (day.isdigit() and month.isdigit() and year.isdigit() and
            len(day) == 2 and len(month) == 2 and len(year) == 4)

    @classmethod
    def from_birth_date(cls, name, birth_date):
    #בדקו שתאריך הלידה תקני. אם לא, הדפיסו שגיאה וצאו מהפונקציה.
        if not cls.is_valid_birth_date(birth_date):
            print("Error: Invalid birth date.")
            return

    # אם תקני, העזרו בשורת הקוד הבאה וצרו אינסטנס חדש על סמך השם ושנת הלידה
        year = int(birth_date.split('-')[2])
        person = cls(name, year)
        return person

# שאלה 3
