
class Horoscope:
    def __init__(self):
        self.signs = {
            "Aries": {
                "element": "Fire",
                "traits": ["Confident", "Brave", "Energetic"],
                "lucky_number": 9
            },
            "Taurus": {
                "element": "Earth",
                "traits": ["Patient", "Reliable", "Practical"],
                "lucky_number": 6
            },
            "Gemini": {
                "element": "Air",
                "traits": ["Curious", "Friendly", "Adaptable"],
                "lucky_number": 5
            },
            "Cancer": {
                "element": "Water",
                "traits": ["Caring", "Loyal", "Emotional"],
                "lucky_number": 2
            },
            "Leo": {
                "element": "Fire",
                "traits": ["Confident", "Generous", "Loyal"],
                "lucky_number": 1
            },
            "Virgo": {
                "element": "Earth",
                "traits": ["Kind", "Hardworking", "Analytical"],
                "lucky_number": 5
            },
            "Libra": {
                "element": "Air",
                "traits": ["Balanced", "Social", "Fair"],
                "lucky_number": 6
            },
            "Scorpio": {
                "element": "Water",
                "traits": ["Brave", "Passionate", "Determined"],
                "lucky_number": 8
            },
            "Sagittarius": {
                "element": "Fire",
                "traits": ["Honest", "Optimistic", "Adventurous"],
                "lucky_number": 3
            },
            "Capricorn": {
                "element": "Earth",
                "traits": ["Disciplined", "Patient", "Responsible"],
                "lucky_number": 8
            },
            "Aquarius": {
                "element": "Air",
                "traits": ["Creative", "Helpful", "Independent"],
                "lucky_number": 4
            },
            "Pisces": {
                "element": "Water",
                "traits": ["Kind", "Sensitive", "Imaginative"],
                "lucky_number": 7
            }
        }
    def find_sign(self, day, month):

        if (month == 3 and day >= 21) or (month == 4 and day <= 19):
            return "Aries"
        elif (month == 4 and day >= 20) or (month == 5 and day <= 20):
            return "Taurus"
        elif (month == 5 and day >= 21) or (month == 6 and day <= 20):
            return "Gemini"
        elif (month == 6 and day >= 21) or (month == 7 and day <= 22):
            return "Cancer"
        elif (month == 7 and day >= 23) or (month == 8 and day <= 22):
             return "Leo"
        elif (month == 8 and day >= 23) or (month == 9 and day <= 22):
             return "Virgo"
        elif (month == 9 and day >= 23) or (month == 10 and day <= 22):
             return "Libra"
        elif (month == 10 and day >= 23) or (month == 11 and day <= 21):
             return "Scorpio"
        elif (month == 11 and day >= 22) or (month == 12 and day <= 21):
             return "Sagittarius"
        elif (month == 12 and day >= 22) or (month == 1 and day <= 19):
             return "Capricorn"
        elif (month == 1 and day >= 20) or (month == 2 and day <= 18):
             return "Aquarius"
        else:
            return "Pisces"

class HoroscopeFinder:
    def __init__(self):
        self.horoscope = Horoscope()
        self.name = ""
        self.day = 0
        self.month = 0
        self.year = 0
        self.today_day = 0
        self.today_month = 0
        self.today_year = 0

    def get_details(self):
        self.name = input("Enter your name: ")
        self.day = int(input("Enter birth day: "))
        self.month = int(input("Enter birth month: "))
        self.year = int(input("Enter birth year: "))

    
    def date_validation(self):

        if self.month < 1 or self.month > 12:
            return False

        if self.day < 1:
            return False

        if self.month == 2:

            if self.year % 400 == 0 or (self.year % 4 == 0 and self.year % 100 != 0):

                if self.day > 29:
                    return False

            else:

                if self.day > 28:
                    return False

        elif self.month in [4, 6, 9, 11]:

            if self.day > 30:
                return False

        else:

            if self.day > 31:
                return False

        return True
    
    def get_today(self):
        self.today_day = int(input("Enter today's day: "))
        self.today_month = int(input("Enter today's month: "))
        self.today_year = int(input("Enter today's year: "))

    def caluculate_age(self):
        age = self.today_year - self.year

        if self.today_month < self.month:
            age = age -1

        if self.today_month == self.month:
            if self.today_day < self.day:
                age = age -1
        return age
    
    def days_in_month(self,month,year):
        if month == 2:
            if year % 400 == 0 or (year % 4 == 0 and year % 100 != 0):
                return 29 
            else:
                return 28
        if month in [1,3,5,7,9,11]:
            return 31
        else:
            return 30

    
    def days_until_birthday(self):

        next_year = self.today_year

        if (self.today_month > self.month or
            (self.today_month == self.month and self.today_day >= self.day)):

            next_year = next_year + 1

        remaining = 0

        for m in range(self.today_month + 1, 13):
            remaining = remaining + self.days_in_month(m, self.today_year)

        remaining = remaining + (self.days_in_month(self.today_month, self.today_year) - self.today_day)

        if next_year > self.today_year:

            for m in range(1, self.month):
                remaining = remaining + self.days_in_month(m, next_year)

            remaining = remaining + self.day

        return remaining

    def display_results(self):
        
        age = self.caluculate_age()
        sign = self.horoscope.find_sign(self.day,self.month)
        details = self.horoscope.signs[sign]
        remaining =  self.days_until_birthday()
        print("Name: ",self.name)
        print("Date of birth: ",self.day,self.month,self.year)
        print("Zodiac sign: ",sign)
        print("Zodiac Element: ",details["element"])
        print("Traits: ",details["traits"])
        print("Lucky Number: ", details["lucky_number"])
        print("age: ",age)
        print("No of days untill next birthday: ",remaining)

    def save_record(self):
        sign = self.horoscope.find_sign(self.day,self.month)
        age = self.caluculate_age()
        with open("data.txt","a") as f:
            f.write(f"{self.name},{self.day}-{self.month}-{self.year},{sign},{age}\n")        


    def view_records(self):
        with open("data.txt","r") as f:
            records= f.readlines()
        if len(records)==0:
            print("NO RECORD FOUND")
        else :
            for line in records:
                print(line.strip())

    def search_person(self):
        search_name = input("Enter a name to search: ").lower()
        with open("data.txt","r") as f:
            records = f.readlines()
        found = False
        for line in records:
            details = line.strip().split(",")
            if details[0]==search_name:
                print("Name:", details[0])
                print("Date of Birth:", details[1])
                print("Zodiac Sign:", details[2])
                print("Age:", details[3])
                found = True
        if found == False:
            print("NAME NOT FOUND")

    def display_statistics(self):

        file = open("data.txt", "r")
        records = file.readlines()
        file.close()

        sign_count = {}
        element_count = {}

        for record in records:
            details = record.strip().split(",")

            sign = details[2]
            element = self.horoscope.signs[sign]["element"]

            if sign in sign_count:
                sign_count[sign] = sign_count[sign] + 1
            else:
                sign_count[sign] = 1

            if element in element_count:
                element_count[element] = element_count[element] + 1
            else:
                element_count[element] = 1

        print("HOROSCOPE STATISTICS")
        print("Total records:", len(records))

        print("Zodiac Sign Count:")
        for sign in sign_count:
            print(sign, ":", sign_count[sign])
        print()
        print("Element Count:")
        for element in element_count:
            print(element, ":", element_count[element])

    def menu(self):
        while True:
            print("\n========== HOROSCOPE FINDER ==========")
            print("1. Find Horoscope")
            print("2. View Saved Records")
            print("3. Search Person")
            print("4. Display Statistics")
            print("5. Exit")

            choice = input("Enter your choice: ")

            if choice == "1":
                self.get_details()

                if self.date_validation():
                    self.get_today()
                    self.display_results()
                else:
                    print("Invalid date of birth!")
                self.save_record()

            elif choice == "2":
                self.view_records()

            elif choice == "3":
                self.search_person()

            elif choice == "4":
                self.display_statistics()

            elif choice == "5":
                print("Thank you for using Horoscope Finder!")
                break

            else:
                print("Invalid choice! Please select 1 to 5.")

            
h = Horoscope()
# print(h.signs["Leo"]["traits"][1])
# print(h.signs["Pisces"]["traits"][0])

# sign = h.find_sign(5,3)

# print(sign)

app = HoroscopeFinder()

# app.get_details()

# sign = app.horoscope.find_sign(app.day, app.month)

# print("Name:", app.name)
# print("Zodiac Sign:", sign)

# if app.date_validation():
#     print("valid input")
# else:
#     print("Invalid input")


# app.get_today()
# age = app.caluculate_age()
# print(app.name)
# print(age)
# sign=app.horoscope.find_sign(app.day,app.month)
# print(sign)
# print(app.horoscope.signs[sign]["lucky_number"])

# print(app.days_in_month(2,2028))
app = HoroscopeFinder()

# app.name = "Arun"
# app.day = 14
# app.month = 8
# app.year = 2006

# app.today_day = 17
# app.today_month = 12
# app.today_year = 2026



# app.get_details()
# app.get_today()
# app.display_results()
# app.save_record()

# app.view_records()

app.menu()
