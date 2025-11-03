from collections import UserDict
from datetime import datetime, date, timedelta


class Field:
    def __init__(self, value):
        self.value = value

    def __str__(self):
        return str(self.value)


class Name(Field):
    pass


class Phone(Field):
    def __init__(self, value):
        v = str(value)
        if not (v.isdigit() and len(v) == 10):
            raise ValueError("Phone must have exactly 10 digits")
        super().__init__(v)


class Birthday(Field):
    def __init__(self, value):
        try:
            d = datetime.strptime(value, "%d.%m.%Y").date()
        except Exception:
            raise ValueError("Invalid date format. Use DD.MM.YYYY")
        super().__init__(d)

    def __str__(self):
        return self.value.strftime("%d.%m.%Y")


class Record:
    def __init__(self, name):
        self.name = Name(name)
        self.phones = []
        self.birthday = None

    def __str__(self):
        phones = "; ".join(p.value for p in self.phones)
        bday = str(self.birthday) if self.birthday else ""
        return f"Contact name: {self.name.value}, phones: {phones}{(', birthday: ' + bday) if bday else ''}"

    def add_phone(self, phone):
        p = phone if isinstance(phone, Phone) else Phone(phone)
        self.phones.append(p)

    def remove_phone(self, phone):
        v = phone.value if isinstance(phone, Phone) else str(phone)
        for i, p in enumerate(self.phones):
            if p.value == v:
                self.phones.pop(i)
                return True
        return False

    def edit_phone(self, old_phone, new_phone):
        old_v = old_phone.value if isinstance(old_phone, Phone) else str(old_phone)
        new_p = new_phone if isinstance(new_phone, Phone) else Phone(new_phone)
        for i, p in enumerate(self.phones):
            if p.value == old_v:
                self.phones[i] = new_p
                return True
        return False

    def find_phone(self, phone):
        v = phone.value if isinstance(phone, Phone) else str(phone)
        for p in self.phones:
            if p.value == v:
                return p.value
        return None

    def add_birthday(self, value):
        self.birthday = value if isinstance(value, Birthday) else Birthday(value)

    def show_birthday(self):
        return str(self.birthday) if self.birthday else None


class AddressBook(UserDict):
    def add_record(self, record: Record):
        self.data[record.name.value] = record

    def find(self, name: str):
        return self.data.get(name)

    def delete(self, name: str):
        if name in self.data:
            del self.data[name]
            return True
        return False

    def get_upcoming_birthdays(self, days: int = 7):
        today = date.today()
        end = today + timedelta(days=days)
        res = []
        for rec in self.data.values():
            if not rec.birthday:
                continue
            bday_this_year = rec.birthday.value.replace(year=today.year)
            if bday_this_year < today:
                bday_this_year = bday_this_year.replace(year=today.year + 1)
            if today <= bday_this_year <= end:
                congrats = bday_this_year
                if congrats.weekday() in (5, 6):
                    congrats += timedelta(days=(7 - congrats.weekday()))
                res.append(f"{rec.name.value}: {congrats.strftime('%d.%m.%Y')}")
        return res
