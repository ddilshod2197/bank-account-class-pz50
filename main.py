class Prototype:
    def __init__(self):
        self._objects = {}

    def register_object(self, name, obj):
        """Register object"""
        self._objects[name] = obj

    def unregister_object(self, name):
        """Unregister object"""
        if name in self._objects:
            del self._objects[name]

    def clone(self, name, **attr):
        """Clone registered object"""
        obj = self._objects.get(name)
        if obj:
            return obj.clone(**attr)
        return None


class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def clone(self, **attr):
        """Clone person"""
        attr.setdefault('name', self.name)
        attr.setdefault('age', self.age)
        return Person(**attr)


# Prototype pattern
if __name__ == "__main__":
    p = Prototype()

    person1 = Person("John", 30)
    p.register_object("person1", person1)

    person2 = p.clone("person1", age=31)
    print(person2.name, person2.age)  # John 31
```

Prototype patterni quyidagicha tavsiflash mumkin:

- Ushbu dizayn elementi obyektlarni yaratish uchun prototip obyektlaridan foydalanishni ta'minlaydi.
- Prototip obyekti yaratilganidan keyin, u quyidagi vazifalarni bajaradi:
  - Obyektlarni yaratish uchun prototip obyektlaridan foydalanishni ta'minlaydi.
  - Obyektlarni ro'yxatga olish va ro'yxatdan olib tashlash uchun metodlar taqdim etadi.
  - Obyektlarni klonlash uchun metodlar taqdim etadi.
